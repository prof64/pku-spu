"""Build and replay reviewed PMD portrait masks through Smeargle.

    python3 tools/portrait_review.py propose ../SpriteCollab ../proposals
    python3 tools/portrait_review.py build ../SpriteCollab ../candidates \
        --decisions ../proposals/decisions.jsonl --reviewer "name"
    python3 tools/portrait_review.py verify ../SpriteCollab

A proposal is a numerical mask, not an approval or a sprite. Review both
palettes first. An edited mask is bound to the drawing, the two source
rasters and the precise SPU input. Verification can replay the rendered
pixels directly from the receipt without the training environment.
"""
import argparse
import base64
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import shutil
import zlib

import numpy as np

if __package__:
    from . import portrait_consistency as consistency, portrait_edges as edges
    from . import portrait_cutout as cutout, portrait_edit as editor, portrait_inputs as inputs
    from . import portrait_matte as matte, portrait_model as model, provenance
else:
    import portrait_consistency as consistency, portrait_edges as edges
    import portrait_cutout as cutout, portrait_edit as editor, portrait_inputs as inputs
    import portrait_matte as matte, portrait_model as model, provenance

ROOT = Path(__file__).resolve().parents[1]
LOOKS = ("normal", "shiny")
VERSION = 7


def digest(data):
    return sha256(data).hexdigest()


def pack(a):
    """Pack two bit planes in normal, shiny order, left to right, top to bottom."""
    if a.dtype != bool or a.shape != (2, 40, 40):
        raise ValueError("Expected two 40 by 40 bit planes")
    return base64.b64encode(zlib.compress(np.packbits(a).tobytes(), 9)).decode("ascii")


def unpack(text):
    decoder = zlib.decompressobj()
    data = decoder.decompress(base64.b64decode(text, validate=True), 401)
    if len(data) != 400 or not decoder.eof or decoder.unused_data:
        raise ValueError("Invalid portrait bit planes")
    return np.unpackbits(np.frombuffer(data, np.uint8)).reshape(2, 40, 40).astype(bool)


def original(face):
    other = face["raw_shiny"]
    return np.stack([face["raw"], other if other is not None else face["raw"]])


def rgba_hashes(art):
    return {look: digest(pixels.tobytes()) for look, pixels in zip(LOOKS, art)}


def source_files(checkout, face):
    return {face[key]: digest((checkout / face[key]).read_bytes())
            for key in ("path", "shiny_path", "guide_path") if face[key]}


def decision(face, masks, accents, *, preserve=False, notes=(), soft_edges=None):
    if (accents & ~masks).any() or not masks.any((1, 2)).all():
        raise ValueError("Each look must contain paint and cover its accents")
    item = dict(drawing=face["drawing"], source_rgba_sha256=digest(original(face).tobytes()),
                foreground=pack(masks), accents=pack(accents), preserve_selection=preserve,
                notes=list(notes))
    if soft_edges is not None and soft_edges.any():
        item["soft_edges"] = pack(soft_edges)
    return item


def reflections(pair, pixels, masks, layers):
    """Replay reviewed translucency using the same light source in both palettes.

    A glass highlight over a painted background needs separate coverage from
    a contour. Its reference is an actual pixel in this *same* source drawing.
    """
    assigned = np.zeros_like(masks)
    for layer in layers:
        coverage = unpack(layer["region"])
        opacity, index = layer["opacity"], layer["source_index"]
        if (type(index) is not int or not 0 <= index < 1600
                or type(opacity) is not int or not 0 < opacity < 255
                or not coverage.any() or (coverage & (~masks | assigned)).any()):
            raise ValueError("Invalid or overlapping reflection")
        y, x = divmod(index, 40)
        for k in (0, 1):
            if not coverage[k].any():
                continue
            if not masks[k, y, x]:
                raise ValueError("Reflection must reference foreground paint")
            pixels[k, coverage[k], :3] = pair[k, y, x, :3]
            pixels[k, coverage[k], 3] = opacity
        assigned |= coverage


def render(face, item, *, locked=False, previous=None):
    if item["drawing"] != face["drawing"] or item["source_rgba_sha256"] != digest(original(face).tobytes()):
        raise ValueError(f"{face['drawing']}: decision belongs to different art")
    masks, accents = unpack(item["foreground"]), unpack(item["accents"])
    if (accents & ~masks).any():
        raise ValueError("A protected accent falls outside the foreground")
    soft = unpack(item["soft_edges"]) if "soft_edges" in item else None
    if soft is not None:
        if (locked or item["preserve_selection"] or item.get("reflections")
                or face["expression"].startswith("Special") or model.separate(original(face))
                or not np.array_equal(masks[0], masks[1]) or not np.array_equal(soft[0], soft[1])
                or (soft & (~masks | accents)).any()):
            raise ValueError("Incompatible soft edge")
        core = masks & ~soft
        pixels = cutout.render(face["paint"], core, accents)
        source, opacity = edges.coverage(face["paint"], core[0], pixels)
        edges.apply(face["paint"], pixels, source, opacity, soft[0])
    else:
        pixels = cutout.render(face["paint"], masks, accents, locked=locked)
    if item.get("reflections"):
        if locked or item["preserve_selection"]:
            raise ValueError("Cannot change reflections on a locked drawing")
        reflections(face["paint"], pixels, masks, item["reflections"])
    if item["preserve_selection"]:
        selection = (previous or {}).get("selection", {})
        if (face["drawing"] != "portrait"
                or selection.get("rgba_sha256") != digest(face["normal"].tobytes())):
            raise ValueError("Cannot preserve an unverified portrait selection")
        pixels[0] = face["normal"]
    if not np.array_equal(pixels[..., 3] > 0, masks):
        raise ValueError("Output silhouette differs from review")
    return pixels


def enclosed(air):
    """Return enclosed pixels, including one-pixel holes behind a diagonal line."""
    outside = air & model.FRAME
    while True:
        larger = outside | (air & matte.around(outside))
        if np.array_equal(larger, outside):
            return air & ~outside
        outside = larger


def inspection(pair, masks, probability, pixels=None):
    """Flag ambiguous regions in both palettes for a second look.

    A trapping stroke may enclose the backdrop between two limbs or the
    highlight in an eye. A single flood fill cannot decide which it is.
    The flags locate both possibilities without changing the artwork.
    """
    codes = model.colors(pair)
    independent = model.separate(pair)
    joint = (codes[0].astype(np.int64) << 24) | codes[1]
    holes = np.zeros_like(masks)
    shared = np.zeros_like(masks)
    dither = np.zeros_like(masks)
    patches = np.zeros_like(masks)
    stable = (codes[0] == codes[1]) | independent
    for k, mask in enumerate(masks):
        code = codes[k] if independent else joint
        holes[k] = enclosed(~mask)
        dither[k] = consistency.checkerboard(code, mask)
        patches[k] = consistency.backdrop_patches(code, mask, pair[k, ..., :3], stable)
        outside, n = np.unique(code[~mask], return_counts=True)
        mixed = mask & np.isin(code, outside[n >= 2])
        shared[k] = mixed & enclosed(~mask | mixed)
    if pixels is None:
        pixels = cutout.render(pair, masks)
    tips = consistency.colored_tips(pair, masks, pixels)
    checks = {"openings": holes, "shared_paint": shared, "dither": dither, "colored_tips": tips,
              "backdrop_patches": patches, "glints": consistency.glints(pair, masks),
              "uncertain": (probability > .12) & (probability < .88)}
    return {key: pack(bits) for key, bits in checks.items() if bits.any()}


def propose(face, predictor, previous, *, locked=False):
    pair = original(face)
    probability = predictor.predict(pair, face["expression"])
    masks = model.classify(pair, probability)
    preserve = bool(face["drawing"] == "portrait" and previous.get("selection"))
    if preserve:
        masks[0] = face["normal"][..., 3] > 0
    notes = []
    if face["expression"].startswith("Special"):
        notes.append("bespoke scene")
    if model.separate(pair):
        notes.append("independent shiny outlines")
    if masks.all((1, 2)).any():
        notes.append("fills the frame")
    if not masks.any((1, 2)).all():
        raise ValueError(f"{face['drawing']}: no foreground found, supply a reviewed mask")
    pixels = cutout.render(face["paint"], masks, locked=locked)
    soft = None
    if not (preserve or locked or model.separate(pair) or face["expression"].startswith("Special")):
        source, opacity = edges.coverage(face["paint"], masks[0], pixels)
        if opacity.any():
            soft = opacity > 0
            edges.apply(face["paint"], pixels, source, opacity, soft[0])
            masks |= soft
    old = np.stack([face[look][..., 3] > 0 for look in LOOKS])
    if (old != masks).sum((1, 2)).max() >= 20:
        notes.append("large change")
    result = decision(face, masks, np.zeros_like(masks), preserve=preserve, notes=notes, soft_edges=soft)
    result["inspection"] = inspection(pair, masks, probability, pixels)
    result["uncertain_pixels"] = ((probability > .12) & (probability < .88)).sum((1, 2)).tolist()
    return result


def source(row, revision):
    path = ROOT / row["file"]
    data = path.read_bytes()
    provenance.validate_file(row["file"], data)
    sprite = inputs.Sprite.parse(data)
    imported = json.loads(sprite.extra("import/pmd-collab.json") or "{}")
    previous = json.loads(sprite.extra(editor.RECEIPT) or "{}")
    if imported.get("commit") != revision:
        raise ValueError(f"{row['id']}: source revision mismatch")
    return path, digest(data), sprite, imported, previous


def plan(row, binding, records, weights):
    return dict(id=row["id"], input=row["file"], input_sha256=binding,
                model_sha256=weights, drawings=records)


def checkpoint():
    """Check the portable weights against their training recipe before use."""
    config = model.WEIGHTS.with_suffix(".json").read_bytes()
    weights = digest(model.WEIGHTS.read_bytes())
    if json.loads(config)["weights_sha256"] != weights:
        raise ValueError("Portrait weights differ from the training recipe")
    return dict(model_sha256=weights, recipe_sha256=digest(config))


def method(revision, reviewer):
    modules = (consistency, cutout, edges, matte, model, inputs, inputs.pmd, editor)
    paths = [Path(module.__file__) for module in modules]
    paths.extend((Path(__file__), Path(__file__).with_name("portrait_train.py")))
    return dict(version=VERSION, upstream=revision, **checkpoint(),
                code={path.name: digest(path.read_bytes()) for path in paths},
                reviewer=reviewer)


def validate_plan(row, faces, binding, choices, weights):
    if any(choices[key] != value for key, value in (
            ("id", row["id"]), ("input", row["file"]), ("input_sha256", binding),
            ("model_sha256", weights))):
        raise ValueError(f"{row['id']}: stale or mismatched portrait decisions")
    named = {d["drawing"]: d for d in choices["drawings"]}
    if len(named) != len(choices["drawings"]) or set(named) != {f["drawing"] for f in faces}:
        raise ValueError(f"{row['id']}: missing or duplicate portrait decisions")
    for key, decision in named.items():
        if not isinstance(decision["notes"], list) or not all(
                isinstance(n, str) and n.strip() for n in decision["notes"]):
            raise ValueError(f"{row['id']} {key}: invalid review notes")
        if "training_foreground" in decision:
            unpack(decision["training_foreground"])
        if "inspection" in decision:
            for packed in decision["inspection"].values():
                unpack(packed)
    return named


def apply(row, faces, checkout, output, source_info, choices, metadata):
    """Apply one file to a disposable copy. No writes to the source tree."""
    path, binding, sprite, imported, previous = source_info
    if previous and not previous.get("selection"):
        raise ValueError(f"{row['id']}: already processed")
    by_name = validate_plan(row, faces, binding, choices, metadata["model_sha256"])
    palette = cutout.Palette(sprite.palettes)
    records, edits = [], {}
    for face in faces:
        key = face["drawing"]
        item = by_name[key]
        if key == "portrait" and previous and not item["preserve_selection"] and not item["notes"]:
            raise ValueError(f"{row['id']}: describe the change to the selected portrait")
        pixels = render(face, item, locked=palette.locked, previous=previous)
        before = np.stack([face[look] for look in LOOKS])
        delta = (pixels != before).any(3)
        if delta.any():
            edits[key] = palette.encode(face["indices"], pixels)
        old, new = before[..., 3], pixels[..., 3]
        record = dict(item, inputs=source_files(checkout, face), rgba_sha256=rgba_hashes(pixels),
                      changed=bool(delta.any()), difference=delta.sum((1, 2)).tolist(),
                      removed=((old > 0) & (new == 0)).sum((1, 2)).tolist(),
                      restored=((old == 0) & (new > 0)).sum((1, 2)).tolist(),
                      partial=((new > 0) & (new < 255)).sum((1, 2)).tolist(),
                      shiny_source="distinct" if face["shiny_path"] else "regular")
        if face["guide_path"]:
            record["guide_path"] = face["guide_path"]
        records.append(record)
    attribution = dict(source=f"{imported['repository']}@{metadata['upstream']} and SPU sha256:{binding}",
                       contributor="tools/portrait_review.py",
                       note="Recover portrait ink and transparency from original PMD art with reviewed masks.")
    receipt = dict(metadata, id=row["id"], name=row["name"], input=row["file"], input_sha256=binding,
                   attribution=attribution, drawings=records)
    if previous:
        receipt["previous_matte"] = previous
    if not edits:
        # Record verified unchanged artwork too. The editor checks the exact original index data.
        key, indices = faces[0]["drawing"], faces[0]["indices"]
        sheet = np.frombuffer(editor._portraits(sprite)[key], ">u2").reshape(40, 40, 2)
        if (sheet[..., 1] % 257).any():
            raise ValueError(f"{row['id']}: cannot round-trip existing opacity")
        edits[key] = indices, (sheet[..., 1] // 257).astype("u1")
    target = output / "candidates" / (row["id"] + ".spu")
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(path, target)
    if digest(target.read_bytes()) != binding:
        raise ValueError(f"{row['id']}: changed during the run")
    editor.edit(target, edits, receipt, colors=palette.extra)
    saved = inputs._placed(inputs.Sprite.read(target))
    for item in records:
        placed = saved[item["drawing"]]
        if item["rgba_sha256"] != rgba_hashes(placed[k] for k in LOOKS):
            raise ValueError(f"{row['id']} {item['drawing']}: unexpected pixels after Smeargle")
    return dict(id=row["id"], name=row["name"], file=str(target), sha256=digest(target.read_bytes()),
                batch=f"portrait-v7-{row['id'].split('/')[0]}",
                note=f"{len(faces)} portrait{'s' if len(faces) != 1 else ''} in both palettes. "
                     "Check the outline, narrow gaps and highlights on dark and light backgrounds.")


def verify(row, faces, previous, sprite, revision, checkout, *, expected=None, strict_code=False):
    """Recompute every alpha and color from the bound upstream rasters."""
    expected = expected or method(revision, "")
    keys = ["version", "upstream", "model_sha256", "recipe_sha256"]
    if strict_code:
        keys.append("code")
    if (any(previous.get(k) != expected[k] for k in keys)
            or previous["upstream"] != revision or not previous.get("reviewer", "").strip()):
        raise ValueError(f"{row['id']}: missing or stale receipt")
    events = json.loads(sprite.extra(editor.LOG) or "{}").get("events", [])
    if not any(e.get("tool") == "batch" and e.get("input_sha256") == previous["input_sha256"]
               and e.get("attribution") == previous["attribution"] for e in events):
        raise ValueError(f"{row['id']}: no matching Smeargle edit")
    # A source may later be promoted to the library. Validate the input
    # against its recorded location, still requiring the very same sprite.
    source_path = previous["input"]
    if source_path != row["file"] and not (
            row["file"] == row["id"] + ".spu" and source_path == "sources/" + row["file"]):
        raise ValueError(f"{row['id']}: unexpected reviewed input")
    by_name = validate_plan(dict(row, file=source_path), faces, previous["input_sha256"],
                            previous, expected["model_sha256"])
    for face in faces:
        item = by_name[face["drawing"]]
        if item["inputs"] != source_files(checkout, face):
            raise ValueError(f"{row['id']}: upstream file has changed")
        replayed = render(face, item, locked=len(sprite.palettes) > 2, previous=previous.get("previous_matte"))
        if (item["rgba_sha256"] != rgba_hashes(replayed)
                or not all(np.array_equal(replayed[i], face[k]) for i, k in enumerate(LOOKS))):
            raise ValueError(f"{row['id']}: cannot reproduce {face['drawing']}")


def run(args):
    checkout = args.checkout.resolve()
    revision = inputs.pmd.revision(checkout, None)
    only = set(args.only) if args.only else None
    output = args.output.resolve() if args.output else None
    if output:
        if output.is_relative_to(ROOT) or output.is_relative_to(checkout):
            raise ValueError("Choose a new output directory outside the repositories")
        output.mkdir(parents=True, exist_ok=False)
    manifest, total = [], Counter()
    if args.command == "build":
        if not args.reviewer.strip() or not args.reviewer.isprintable():
            raise ValueError("Name the reviewer")
        rows = [json.loads(line) for line in args.decisions.read_text().splitlines()]
        decisions = {x["id"]: x for x in rows}
        if not decisions or len(rows) != len(decisions):
            raise ValueError("Expected one decision list per ID")
        metadata = method(revision, args.reviewer)
        if only and not only <= decisions.keys():
            raise ValueError("Missing review decisions for one or more selected IDs")
        only = only or set(decisions)
    elif args.command == "propose":
        predictor = model.Model()
        weights = checkpoint()["model_sha256"]
    else:
        metadata = method(revision, "")
    visited = set()
    for row, faces in inputs.load_faces(checkout, ROOT, only=only, include_reviewed=True):
        if not faces:
            continue
        visited.add(row["id"])
        info = source(row, revision)
        _, binding, sprite, imported, previous = info
        if args.command == "verify":
            verify(row, faces, previous, sprite, revision, checkout,
                   expected=metadata, strict_code=args.strict_code)
        elif args.command == "propose":
            if previous.get("version") == VERSION:
                raise ValueError(f"{row['id']}: already reviewed")
            proposed = [propose(f, predictor, previous, locked=len(sprite.palettes) > 2) for f in faces]
            flags = consistency.conflicts(np.stack([original(f) for f in faces]),
                                          np.stack([unpack(p["foreground"]) for p in proposed]))
            for proposal, conflict in zip(proposed, flags):
                if conflict.any():
                    proposal["inspection"]["expression_conflicts"] = pack(conflict)
            manifest.append(plan(row, binding, proposed, weights))
        else:
            manifest.append(apply(row, faces, checkout, output, info, decisions[row["id"]], metadata))
        total.update(entries=1, drawings=len(faces))
        if total["entries"] % 100 == 0:
            print(dict(total), flush=True)
    if not visited or (only and visited != only):
        raise ValueError("No portraits for one or more selected IDs")
    if args.command == "propose":
        with (output / "decisions.jsonl").open("x") as fp:
            for entry in manifest:
                fp.write(json.dumps(entry, ensure_ascii=False) + "\n")
    if args.command == "build":
        (output / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")
    print(dict(total))


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True)
    for task in ("propose", "build", "verify"):
        sub = commands.add_parser(task)
        sub.add_argument("checkout", type=Path)
        sub.add_argument("--only", nargs="+")
        sub.set_defaults(output=None)
        if task != "verify":
            sub.add_argument("output", type=Path)
        if task == "verify":
            sub.add_argument("--strict-code", action="store_true", help="also require exact tool source hashes")
        if task == "build":
            sub.add_argument("--decisions", type=Path, required=True)
            sub.add_argument("--reviewer", required=True)
    run(parser.parse_args())


if __name__ == "__main__":
    main()
