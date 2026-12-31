"""Find reviewed openings that were filled back in using only backdrop colors.

Run without --output to inspect changes. To build disposable candidates, pass
explicitly reviewed ID:drawing pairs. Never file a change based on hue alone.
"""
import argparse
from functools import lru_cache
import json
from pathlib import Path
import shutil

import numpy as np

if __package__:
    from . import portrait_review as review
else:
    import portrait_review as review


def trapped(pair, pixels, predicted, protected):
    """Require the entire departure from the predicted shape to be explained.

    Use the same color at the same location in both looks. A blue highlight
    that turns pink in the shiny is foreground even if the regular happens
    to match the blue background. Mouths may still match in both looks.
    """
    solid = pixels[..., 3] == 255
    visible = pixels[..., 3] > 0
    extra = visible & ~predicted
    empty = np.zeros((40, 40), bool)
    if (not np.array_equal(visible[0], visible[1]) or not np.array_equal(extra[0], extra[1])
            or (predicted & ~visible).any() or (extra & (protected | ~solid)).any()):
        return empty
    patch = extra[0]
    sky = ~visible[0]
    if patch.sum() < 3 or (patch & (review.model.FRAME | review.matte.around(sky, True))).any():
        return empty
    codes = review.model.colors(pair)
    stable = codes[0] == codes[1]
    if (patch & ~stable).any():
        return empty
    for shade in np.unique(codes[0, patch]):
        same = stable & (codes[0] == shade)
        exposed = same & sky
        if exposed.sum() < 20 or (exposed & review.model.FRAME).sum() < 4:
            return empty
        if (same & solid.any(0) & ~patch).any():
            return empty
        # Only continue a band of the original background near its rows.
        distance = abs(np.where(same & patch)[0][:, None] - np.where(exposed)[0])
        if distance.min(axis=1).max() > 4:
            return empty
    return patch


@lru_cache(maxsize=1)
def _predictor():
    return review.model.Model()


def inspect(face, item, pixels):
    if (item.get("preserve_selection") or item.get("reflections")
            or min(item.get("mask_delta", [3, 3])) < 3):
        return None
    pair = review.original(face)
    if review.model.separate(pair):
        return None
    scores = _predictor().predict(pair, face["expression"])
    predicted = review.model.classify(pair, scores)
    if "soft_edges" in item:
        predicted |= review.unpack(item["soft_edges"])
    flags = trapped(pair, pixels, predicted, review.unpack(item["accents"]))
    if flags.any() and np.median(scores[:, flags]) < .45:
        return flags
    return None


def reopen(face, item, flags):
    """Recalculate edge coverage and preserve the original training label."""
    masks = review.unpack(item["foreground"])
    revised = dict(item, foreground=review.pack(masks & ~flags), opened_sky=review.pack(masks & flags))
    revised.setdefault("training_foreground", item["foreground"])
    pixels = review.render(face, revised)
    before = np.stack([face[k] for k in review.LOOKS])
    diff = (pixels != before).any(3)
    if not np.array_equal((pixels[..., 3] == 0) & masks, masks & flags):
        raise ValueError("Unexpected opening")
    rim = review.matte.around(flags, True)
    if (diff & ~(flags | rim)).any():
        raise ValueError("Changes outside the opening and its immediate rim")
    alpha = pixels[..., 3]
    soft = review.unpack(item["soft_edges"]) if "soft_edges" in item else np.zeros_like(masks)
    record = dict(revised, rgba_sha256=review.rgba_hashes(pixels), changed=True,
                  difference=diff.sum((1, 2)).tolist(), removed=[int(flags.sum())] * 2, restored=[0, 0],
                  partial=((alpha > 0) & (alpha < 255)).sum((1, 2)).tolist(),
                  mask_delta=soft.sum((1, 2)).tolist(),
                  notes=["Reopened the enclosed background shared by both looks after visual review."])
    return record, pixels


def build(row, faces, checkout, output, revision, reviewer, changes):
    """Save only named drawings on a disposable copy and replay the entire sprite."""
    path, binding, sprite, _, prior = review.source(row, revision)
    review.verify(row, faces, prior, sprite, revision, checkout, strict_code=True)
    palette = review.cutout.Palette(sprite.palettes)
    if palette.locked:
        raise ValueError("Linked palettes require separate review")
    by_key = {f["drawing"]: f for f in faces}
    edits, records, labels = {}, [], []
    for item in prior["drawings"]:
        key = item["drawing"]
        if key in changes:
            face = by_key[key]
            item, pixels = reopen(face, item, changes[key])
            edits[key] = palette.encode(face["indices"], pixels)
            labels.append(face["expression"])
        else:
            item = dict(item, changed=False, difference=[0, 0], removed=[0, 0], restored=[0, 0])
        records.append(item)
    if not edits or edits.keys() != changes.keys():
        raise ValueError("Missing drawing for background correction")
    attribution = dict(contributor="tools/portrait_openings.py", source=f"SPU sha256:{binding}",
                       note="Remove trapped background and recover the outline around the opening.")
    receipt = dict(prior, input=row["file"], input_sha256=binding, reviewer=reviewer,
                   drawings=records, attribution=attribution, previous_review=prior,
                   openings_tool_sha256=review.digest(Path(__file__).read_bytes()))
    dest = output / "candidates" / (row["id"] + ".spu")
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(path, dest)
    if review.digest(dest.read_bytes()) != binding:
        raise ValueError("Changed input during review")
    review.editor.edit(dest, edits, receipt, colors=palette.extra)
    saved = review.inputs.Sprite.read(dest)
    placed = review.inputs._placed(saved)
    checked = [dict(f, **placed[f["drawing"]]) for f in faces]
    review.verify(row, checked, receipt, saved, revision, checkout, strict_code=True)
    return dict(id=row["id"], name=row["name"], file=str(dest),
                sha256=review.digest(dest.read_bytes()), batch="portrait-openings",
                note="Cleared trapped background in both looks for " + ", ".join(labels) + ".")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("checkout", type=Path)
    parser.add_argument("--only", nargs="+", metavar="ID:DRAWING")
    parser.add_argument("--output", type=Path)
    parser.add_argument("--reviewer")
    args = parser.parse_args()
    checkout = args.checkout.resolve()
    revision = review.inputs.pmd.revision(checkout, None)
    selected = {}
    for arg in args.only or ():
        sid, _, key = arg.partition(":")
        if not key or key in selected.setdefault(sid, set()):
            parser.error("Select each drawing once using ID:DRAWING")
        selected[sid].add(key)
    if args.output:
        if not selected or not args.reviewer or not args.reviewer.strip() or not args.reviewer.isprintable():
            parser.error("Building requires --only and a reviewer")
        output = args.output.resolve()
        if output.is_relative_to(review.ROOT) or output.is_relative_to(checkout):
            parser.error("Supply a fresh directory outside the repositories")
        output.mkdir(parents=True, exist_ok=False)
    found = {}
    manifest = []
    for row, faces in review.inputs.load_faces(checkout, review.ROOT, only=selected or None, include_reviewed=True):
        if not faces:
            continue
        sprite = review.inputs.Sprite.read(review.ROOT / row["file"])
        prior = json.loads(sprite.extra(review.editor.RECEIPT) or "{}")
        if prior.get("version") != review.VERSION or len(sprite.palettes) != 2:
            continue
        items = {d["drawing"]: d for d in prior["drawings"]}
        changes = {}
        for face in faces:
            key = face["drawing"]
            if selected and key not in selected[row["id"]]:
                continue
            flags = inspect(face, items[key], np.stack([face[k] for k in review.LOOKS]))
            if flags is None:
                continue
            print(f"{row['id']}:{key}", int(flags.sum()), flush=True)
            changes[key] = flags
        if changes:
            found[row["id"]] = set(changes)
            if args.output:
                if found[row["id"]] != selected[row["id"]]:
                    parser.error("A selected drawing has no matching review alert")
                manifest.append(build(row, faces, checkout, output, revision, args.reviewer, changes))
    if selected and selected != found:
        parser.error("A selected drawing has no matching review alert")
    if args.output:
        (output / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")


if __name__ == "__main__":
    main()
