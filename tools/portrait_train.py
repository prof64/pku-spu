"""Train the portable portrait predictor on source-bound reviewed masks.

Only the trainer needs PyTorch. Supply the exact upstream checkout, a .npz
destination and a JSON array of species numbers to hold out (all forms,
palettes and expressions). For example

    python3 tools/portrait_train.py ../SpriteCollab new.npz --holdout holdout.json --device mps
"""
import argparse
from collections import defaultdict
from dataclasses import dataclass
from hashlib import sha256
import json
from pathlib import Path
import tempfile
import numpy as np
import torch
from torch import nn
from torch.nn import functional as F

if __package__:
    from . import portrait_model as model
    from .portrait_model import DILATIONS
else:
    import portrait_model as model
    from portrait_model import DILATIONS


class Block(nn.Module):
    def __init__(self, width, dilation):
        super().__init__()
        self.layers = nn.Sequential(
            nn.Conv2d(width, width, 3, padding=dilation, dilation=dilation, bias=False),
            nn.BatchNorm2d(width), nn.SiLU(),
            nn.Conv2d(width, width, 3, padding=1, bias=False), nn.BatchNorm2d(width))

    def forward(self, x):
        return F.silu(x + self.layers(x))


def train(features, targets, selection, *, device="cpu", seed=20261231, epochs=14, width=32, batch=48):
    """Yield evaluation snapshots without exposing validation samples to batch norm."""
    torch.manual_seed(seed)
    rng = np.random.default_rng(seed)
    idx = np.flatnonzero(selection)
    if not len(idx):
        raise ValueError("No training data")
    net = nn.Sequential(
        nn.Conv2d(features.shape[-1], width, 1), nn.SiLU(),
        *(Block(width, d) for d in DILATIONS), nn.Conv2d(width, 1, 1)
    ).to(device, memory_format=torch.channels_last)
    x = torch.from_numpy(features[idx]).permute(0, 3, 1, 2).to(device)
    y = torch.from_numpy(targets[idx].astype("f")).to(device)
    opt = torch.optim.AdamW(net.parameters(), lr=.002)
    steps = (len(idx) + batch - 1) // batch
    schedule = torch.optim.lr_scheduler.OneCycleLR(opt, max_lr=.004, epochs=epochs,
                                                   steps_per_epoch=steps, pct_start=.12)
    for epoch in range(epochs):
        net.train()
        running = 0.
        for take in torch.from_numpy(rng.permutation(len(idx))).split(batch):
            take = take.to(device)
            a, b = x[take].float() / 127.5 - 1., y[take]
            if rng.random() < .5:
                a, b = a.flip(-1), b.flip(-1)
            opt.zero_grad(set_to_none=True)
            loss = F.binary_cross_entropy_with_logits(net(a)[:, 0], b)
            loss.backward()
            opt.step()
            schedule.step()
            running += loss.detach()
        yield epoch + 1, float(running) / steps, net.eval()


@torch.inference_mode()
def export(net, priors, path):
    """Fold each batch normalization into the convolution used for inference."""
    params = dict(priors, format=1)

    def add(name, layer):
        w = layer.weight.cpu().permute(2, 3, 1, 0).contiguous().view(-1, layer.out_channels)
        params[name + "_w"] = w.numpy()
        params[name + "_b"] = layer.bias.cpu().numpy()

    net = net.eval()
    add("in", net[0])
    add("out", net[-1])
    for i, block in enumerate(net[2:-1]):
        first, norm1, _, second, norm2 = block.layers
        add(f"block{i}_a", nn.utils.fuse_conv_bn_eval(first, norm1))
        add(f"block{i}_b", nn.utils.fuse_conv_bn_eval(second, norm2))
    np.savez_compressed(path, **params)


@dataclass
class Example:
    dex: int
    expression: str
    art: np.ndarray
    masks: np.ndarray


def reviewed(checkout, root, *, frozen=False):
    """Read the reviewed solid masks or the earlier labels used to fit this model.

    Later review can change a label without rewriting the training history.
    Only the differences need a separate pair of stored bit planes.
    """
    if __package__:
        from . import portrait_edit as editor, portrait_inputs as inputs, portrait_review as review
    else:
        import portrait_edit as editor, portrait_inputs as inputs, portrait_review as review
    for row, faces in inputs.load_faces(checkout, root, include_reviewed=True):
        if not faces:
            continue
        sprite = inputs.Sprite.read(root / row["file"])
        receipt = json.loads(sprite.extra(editor.RECEIPT) or "{}")
        if receipt.get("version") != review.VERSION:
            raise ValueError(f"{row['id']} is not a reviewed example")
        entries = {d["drawing"]: d for d in receipt["drawings"]}
        for face in faces:
            second = face["raw_shiny"]
            art = np.stack((face["raw"], face["raw"] if second is None else second))
            masks = np.stack([face[look][..., 3] > 0 for look in ("normal", "shiny")])
            record = entries[face["drawing"]]
            if record["source_rgba_sha256"] != sha256(art.tobytes()).hexdigest():
                raise ValueError(f"{row['id']} has a different upstream drawing")
            if not np.array_equal(masks, review.unpack(record["foreground"])):
                raise ValueError(f"{row['id']} has a different released silhouette")
            if frozen and "training_foreground" in record:
                masks = review.unpack(record["training_foreground"])
            elif not frozen and "soft_edges" in record:
                # Predict the solid mask. Only the edge fitter can restore
                # these faint strokes without changing any interior paint.
                masks &= ~review.unpack(record["soft_edges"])
            yield Example(row["number"], face["expression"], art, masks)


def priors(samples, selected):
    """Use only the first form of each species when counting sky colors."""
    unique = defaultdict(dict)
    for s, use in zip(samples, selected):
        if use:
            unique[s.expression].setdefault(s.dex, s)
    result = {}
    for expression, species in unique.items():
        if len(species) < 5:
            continue
        pics = np.stack([s.art[0] for s in species.values()])
        masks = np.stack([s.masks[0] for s in species.values()])
        result[expression] = model.fit_prior(pics, masks)
    return result


def bands(samples, selected):
    """Reconstruct fully exposed dither rows from other training portraits."""
    pool = []
    for s, use in zip(samples, selected):
        if not use or s.expression not in ("Normal", "Happy", "Inspired", "Sad", "Crying",
                                            "Pain", "Worried", "Stunned", "Sigh", "Teary-Eyed"):
            continue
        visible = ~s.masks[0]
        if visible.sum() < 175:
            continue
        code = model.colors(s.art[0])
        stripe = np.zeros((40, 2), np.int32)
        for parity in range(2):
            sky = visible[:, parity::2]
            values = code[:, parity::2]
            single = (values * sky).max(1)
            valid = (sky.sum(1) >= 2) & ~((values != single[:, None]) & sky).any(1)
            if valid.sum() < 24:
                break
            nearest = abs(np.arange(40)[:, None] - np.flatnonzero(valid)).argmin(1)
            stripe[:, parity] = single[valid][nearest]
        else:
            if 2 <= np.unique(stripe).size <= 6 and (stripe[1:] != stripe[:-1]).any(1).sum() < 20:
                pool.append((s.expression, np.tile(stripe, (1, 20))))
    return pool


def augment(sample, pool, rng):
    """Simulate palette collisions while retaining exact native-pixel labels.

    Either keep this drawing's sky or expose the same cutout over a different
    two-parity gradient. Quantize flat areas of paint onto a nearby exposed
    swatch. Change one or both palettes independently of the true silhouette.
    """
    pair, mask = sample.art.copy(), sample.masks[0]
    expression = sample.expression
    if pool and rng.random() < .6:
        expression, plate = pool[rng.integers(len(pool))]
        rgb = (plate[..., None] >> model.SHIFTS) & 255
        shift = rng.normal(0., 5., (1, 1, 3)).astype(int)
        pair[:, ~mask, :3] = np.clip(rgb + shift, 0, 255)[~mask]
        if rng.random() < .45:
            other = rng.normal(0., 10., (1, 1, 3)).astype(int)
            pair[1, ~mask, :3] = np.clip(rgb + shift + other, 0, 255)[~mask]
    codes = model.colors(pair)
    both = (codes[0].astype(np.int64) << 24) | codes[1]
    shades, first, size = np.unique(both[mask], return_index=True, return_counts=True)
    _, outside, count = np.unique(both[~mask], return_index=True, return_counts=True)
    inside = pair[0, mask, :3][first].astype("f")
    sky = pair[:, ~mask][:, outside]
    distance = np.linalg.norm(inside[:, None] - sky[0, None, :, :3], axis=2)
    weights = np.exp(-distance / 44.) * (count >= 5)
    weights *= ((inside.mean(1) > 96) & (size < 395))[:, None]
    for _ in range(rng.choice([1, 1, 2, 2, 3])):
        if not weights.any():
            break
        index = rng.choice(weights.size, p=(weights / weights.sum()).ravel())
        fg, bg = np.unravel_index(index, weights.shape)
        region = both == shades[fg]
        pair[0, region] = sky[0, bg]
        if rng.random() < .76:
            pair[1, region] = sky[1, bg]
        weights[fg] = 0
    return pair, expression


def dataset(samples, held_out, directory, *, synthetic=12000, seed=20261231):
    """Return disk-backed features, targets and metadata in stable input order."""
    use = [s.dex not in held_out and not s.expression.startswith("Special") for s in samples]
    bank = priors(samples, use)
    rng = np.random.default_rng(seed)
    gradients = bands(samples, use)
    records, available = [], []
    training_hash = sha256()
    for i, (s, selected) in enumerate(zip(samples, use)):
        if selected:
            training_hash.update(json.dumps([s.dex, s.expression]).encode())
            training_hash.update(s.art.tobytes())
            training_hash.update(np.packbits(s.masks).tobytes())
        if model.separate(s.art) or not np.array_equal(*s.masks):
            records.extend(((i, 0), (i, 1)))
        else:
            records.append((i, -1))
            if selected and 160 < s.masks[0].sum() < 1550:
                available.append(i)
    n = len(records) + synthetic
    x = np.lib.format.open_memmap(directory / "x.npy", mode="w+", shape=(n, 40, 40, 36), dtype="u1")
    y = np.zeros((n, 40, 40), bool)
    selected = np.ones(n, bool)
    for number, (i, k) in enumerate(records):
        s = samples[i]
        selected[number] = use[i]
        x[number] = model.features(s.art if k < 0 else s.art[[k, k]], bank.get(s.expression))
        y[number] = s.masks[max(k, 0)]
    for number, i in enumerate(rng.choice(available, synthetic), len(records)):
        pair, expression = augment(samples[i], gradients, rng)
        x[number] = model.features(pair, bank.get(expression))
        y[number] = samples[i].masks[0]
    tables = {prefix + e: a for e, v in bank.items() for prefix, a in zip(["colors_", "map_"], v)}
    details = dict(training_sha256=training_hash.hexdigest(), training_drawings=sum(map(int, use)),
                   training_samples=int(selected.sum()), synthetic=synthetic, seed=seed,
                   held_out=sorted(map(int, held_out)), skipped="Special*")
    return x, y, selected, records, tables, details


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("checkout", type=Path)
    parser.add_argument("output", type=Path)
    split = parser.add_mutually_exclusive_group(required=True)
    split.add_argument("--holdout", type=Path, help="JSON list of species to exclude, using current labels")
    split.add_argument("--recipe", type=Path, help="rebuild from the saved pre-review labels and split")
    parser.add_argument("--device", default="cpu")
    parser.add_argument("--epochs", type=int)
    parser.add_argument("--synthetic", type=int)
    args = parser.parse_args()
    if args.output.suffix != ".npz":
        parser.error("Choose a .npz output")
    if args.recipe and (args.epochs is not None or args.synthetic is not None):
        parser.error("The recipe already specifies epochs and synthetic examples")
    recipe = json.loads(args.recipe.read_text()) if args.recipe else {}
    held = set(recipe["held_out"] if args.recipe else json.loads(args.holdout.read_text()))
    epochs = recipe.get("epochs", 16 if args.epochs is None else args.epochs)
    synthetic = recipe.get("synthetic", 12000 if args.synthetic is None else args.synthetic)
    seed = recipe.get("seed", 20261231)
    if epochs < 1 or synthetic < 0 or not all(type(n) is int and n > 0 for n in held):
        parser.error("Expected positive epochs, nonnegative augmentation count and valid species numbers")
    root = Path(__file__).resolve().parents[1]
    torch.set_num_threads(2)
    with tempfile.TemporaryDirectory() as tmp:
        samples = list(reviewed(args.checkout, root, frozen=bool(args.recipe)))
        fields = dataset(samples, held, Path(tmp), synthetic=synthetic, seed=seed)
        x, y, selected, _, tables, info = fields
        if args.recipe and any(recipe.get(key) != value for key, value in info.items()):
            raise ValueError("Recipe mismatch. Check the upstream revision, order and training masks.")
        for epoch, loss, net in train(x, y, selected, device=args.device, epochs=epochs, seed=seed):
            print(epoch, loss, flush=True)
        export(net, tables, args.output)
        info.update(epochs=epoch, torch=str(torch.__version__), device=args.device,
                    weights_sha256=sha256(args.output.read_bytes()).hexdigest())
        args.output.with_suffix(".json").write_text(json.dumps(info, indent=2) + "\n")


if __name__ == "__main__":
    main()
