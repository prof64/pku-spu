"""Build a local comparison of proposed or saved portraits on the native grid.

    python3 tools/portrait_gallery.py ../SpriteCollab ../gallery --manifest ../new/manifest.json
    python3 tools/portrait_gallery.py ../SpriteCollab ../gallery --decisions ../plan/decisions.jsonl

    python3 tools/portrait_gallery.py ../SpriteCollab ../gallery --before 529bee22

Use proposals and manifests before landing. After landing, pass the Git revision
holding the original inputs. The viewer is offline and never edits a sprite.
"""
import argparse
import base64
import json
from pathlib import Path

import numpy as np

if __package__:
    from . import portrait_review as review
    from .spufile import Sprite, png_write
else:
    import portrait_review as review
    from spufile import Sprite, png_write


def raster(rows):
    """One row per expression. Three pairs of regular and shiny source pixels."""
    data = np.asarray(rows)
    if not len(data) or data.dtype != np.uint8 or data.shape[1:] != (3, 2, 40, 40, 4):
        raise ValueError("Expected 40x40 original, previous and candidate RGBA pairs")
    joined = data.transpose(0, 3, 1, 2, 4, 5).copy()
    return png_write(240, 40 * len(data), 6, 8, joined.tobytes())


def small_regions(bits, limit=16):
    """Keep complete four-connected regions up to the given size, including single pixels."""
    result = np.zeros_like(bits)
    remaining = set(np.flatnonzero(bits).tolist())
    while remaining:
        cells = [remaining.pop()]
        for cell in cells:
            # These regions are enclosed, so none can wrap through a frame edge.
            for neighbor in (cell-40, cell-1, cell+1, cell+40):
                if neighbor in remaining:
                    cells.append(neighbor)
                    remaining.remove(neighbor)
        if len(cells) <= limit:
            result.flat[cells] = True
    return result


def details(code, mask):
    """Inspect the final cut itself. Edits can invalidate the proposal's flags.

    Motion between expressions and the shiny palette help distinguish eye
    highlights and tears from genuine openings. Never auto-fill an opening.
    """
    holes = small_regions(review.enclosed(~mask))
    diagonal = holes & review.matte.flood(~mask, review.model.FRAME) if holes.any() else holes
    # A cut through a solid color can leave half a gap painted. Require
    # a shared side. Diagonal pairs are often deliberate dither.
    split = np.zeros_like(mask)
    for dy, dx in ((1, 0), (0, 1)):
        a, b = np.s_[dy:, dx:], np.s_[:40-dy, :40-dx]
        seam = (code[a] == code[b]) & (mask[a] != mask[b])
        split[a] |= seam
        split[b] |= seam
    return {"tiny_gaps": holes & ~diagonal, "diagonal_gaps": diagonal, "flat_cuts": split}


def detail_flags(pair, masks):
    """Use paired swatches for aligned looks. Check a redrawn shiny independently."""
    code = review.model.colors(pair)
    independent = review.model.separate(pair)
    if not independent:
        joint = (code[0].astype(np.int64) << 24) | code[1]
        code = (joint, joint)
    regular = details(code[0], masks[0])
    same = not independent and np.array_equal(masks[0], masks[1])
    shiny = regular if same else details(code[1], masks[1])
    # Sparse coordinates keep the offline gallery small.
    return {key: [np.flatnonzero(plane[key]).tolist() for plane in (regular, shiny)]
            for key in regular if regular[key].any() or shiny[key].any()}


def candidate(path, record, row, faces, binding):
    """Read the actual Smeargle file and bind all six columns to its receipt."""
    data = path.read_bytes()
    if review.digest(data) != record["sha256"]:
        raise ValueError(f"{row['id']}: candidate changed")
    sprite = Sprite.parse(data)
    receipt = json.loads(sprite.extra(review.editor.RECEIPT) or "{}")
    if receipt.get("version") != review.VERSION:
        raise ValueError(f"{row['id']}: no full receipt")
    items = review.validate_plan(row, faces, binding, receipt, review.checkpoint()["model_sha256"])
    placed = review.inputs._placed(sprite)
    if set(placed) != set(items):
        raise ValueError(f"{row['id']}: missing drawings")
    pixels = {}
    for face in faces:
        key = face["drawing"]
        art = np.stack([placed[key][look] for look in review.LOOKS])
        if (items[key]["rgba_sha256"] != review.rgba_hashes(art)
                or items[key]["source_rgba_sha256"] != review.digest(review.original(face).tobytes())):
            raise ValueError(f"{row['id']} {key}: changed art")
        pixels[key] = art
    return items, pixels


def earlier(row, receipt, commit):
    """Require the original sprite used in Smeargle, even after a later promotion."""
    key = row["id"] + ".spu"
    path = receipt.get("input")
    if receipt.get("version") != review.VERSION or path not in (key, "sources/" + key):
        raise ValueError(f"{row['id']}: missing the original input path")
    data = review.provenance.git("cat-file", "blob", f"{commit}:{path}")
    if review.digest(data) != receipt["input_sha256"]:
        raise ValueError(f"{row['id']}: baseline differs from the recorded Smeargle input")
    return review.inputs._placed(Sprite.parse(data))


def entry(row, faces, plan, revision, saved, filename, *, baseline=None):
    path, binding, sprite, _, previous = review.source(row, revision)
    if baseline:
        before = earlier(row, previous, baseline)
        if set(before) != {f["drawing"] for f in faces}:
            raise ValueError(f"{row['id']}: baseline and saved drawings differ")
        source = dict(row, file=previous["input"])
        items, pixels = candidate(path, dict(sha256=binding), source, faces, previous["input_sha256"])
        faces = [dict(f, **before[f["drawing"]]) for f in faces]
        previous = previous.get("previous_matte", {})
    elif saved:
        items, pixels = candidate(Path(plan["file"]), plan, row, faces, binding)
    else:
        items = review.validate_plan(row, faces, binding, plan, review.checkpoint()["model_sha256"])
        pixels = {f["drawing"]: review.render(f, items[f["drawing"]], previous=previous,
                                            locked=len(sprite.palettes) > 2) for f in faces}
    images, drawings = [], []
    for f in faces:
        key = f["drawing"]
        before = np.stack([f[look] for look in review.LOOKS])
        new = pixels[key]
        images.append([review.original(f), before, new])
        old_mask, new_mask = (p[..., 3] > 0 for p in (before, new))
        changes = [(~old_mask & new_mask), (old_mask & ~new_mask),
                   (old_mask & new_mask & (new != before).any(-1))]
        flags = {}
        for name, bits in items[key].get("inspection", {}).items():
            flags[name] = [base64.b64encode(np.packbits(b).tobytes()).decode("ascii")
                           for b in review.unpack(bits)]
        flags.update(detail_flags(images[-1][0], new_mask))
        drawings.append(dict(key=key, expression=f["expression"], female=key == "portrait-female",
                             counts=np.stack([b.sum((1, 2)) for b in changes], -1).tolist(),
                             selected=bool(previous.get("selection") and key == "portrait"),
                             preserved=bool(items[key]["preserve_selection"]), flags=flags))
    filename.write_bytes(raster(images))
    return dict(id=row["id"], name=row["name"], dex=row["number"],
                gen=int(row["id"].split("/")[0][3:]), file=filename.name, drawings=drawings)


def build(checkout, output, records, *, saved, only=None, baseline=None):
    checkout, output = checkout.resolve(), output.resolve()
    if output.is_relative_to(review.ROOT) or output.is_relative_to(checkout):
        raise ValueError("Choose an unused output directory outside the repositories")
    choices = {r["id"]: r for r in records}
    if baseline:
        if not saved or choices:
            raise ValueError("Use a baseline only when reading the saved library")
        baseline = review.provenance.git("rev-parse", "--verify", "--end-of-options",
                                         baseline + "^{commit}").decode().strip()
        selected = set(only) if only else None
    else:
        if not choices or len(records) != len(choices):
            raise ValueError("Expected a nonempty list with one record per sprite")
        selected = set(only) if only else set(choices)
        if not selected <= choices.keys():
            raise ValueError("Unknown ID")
    revision = review.inputs.pmd.revision(checkout, None)
    output.mkdir(parents=True, exist_ok=False)
    images = output / "images"
    images.mkdir()
    entries = []
    for row, faces in review.inputs.load_faces(checkout, review.ROOT, only=selected, include_reviewed=True):
        if not faces:
            continue
        record = choices.get(row["id"])
        entries.append(entry(row, faces, record, revision, saved, images / f"{len(entries)}.png",
                             baseline=baseline))
    if not entries or (selected and len(entries) != len(selected)):
        raise ValueError("Incomplete gallery")
    data = json.dumps(dict(saved=saved, entries=entries), ensure_ascii=False, separators=(",", ":"))
    template = Path(__file__).with_suffix(".html").read_text()
    index = output / "index.html"
    index.write_text(template.replace("__PORTRAIT_DATA__", data.replace("<", "\\u003c")))
    print(index, len(entries), "sprites,", sum(len(e["drawings"]) for e in entries), "drawings")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("checkout", type=Path)
    parser.add_argument("output", type=Path)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--manifest", type=Path)
    source.add_argument("--decisions", type=Path)
    source.add_argument("--before", help="compare the saved library to its original Git revision")
    parser.add_argument("--only", nargs="+")
    args = parser.parse_args()
    rows = []
    if args.manifest:
        rows = json.loads(args.manifest.read_text())
    elif args.decisions:
        rows = [json.loads(s) for s in args.decisions.read_text().splitlines()]
    build(args.checkout, args.output, rows, saved=not args.decisions, only=args.only, baseline=args.before)


if __name__ == "__main__":
    main()
