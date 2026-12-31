"""Audit the four borders of reviewed portraits. Never edit a library file in place."""
import argparse
from collections import defaultdict
import json
from pathlib import Path
import shutil

import numpy as np

if __package__:
    from . import portrait_review as review
else:
    import portrait_review as review

TONE = np.array([.25, .60, .15])


def recover(paint, pixels, protected):
    """Continue a softened contour across a gap on any side of the canvas.

    Require one or two flat swatches paired across both looks, continuous
    dark backing and a blend on each end. The two palettes may
    have been quantized differently. Only correct the look that needs it.
    """
    result = pixels.copy()
    for axis, sign in ((1, 1), (1, -1), (2, 1), (2, -1)):
        def edge(a):
            return np.swapaxes(a, axis, 1)[:, ::sign]

        src, saved, out = edge(paint), edge(pixels), edge(result)
        guard = edge(protected)
        for k in (0, 1):
            line = saved[k, 0]
            alpha = line[:, 3]
            if not (alpha == 255).any():
                continue
            ends = np.flatnonzero((alpha > 0) & (alpha < 250))
            for lo, hi in zip(ends, ends[1:]):
                if not 2 <= hi - lo <= 12:
                    continue
                gap = slice(lo + 1, hi)
                if not (alpha[gap] == 255).all() or guard[k, 0, gap].any():
                    continue
                changes = (src[:, 0, lo+2:hi] != src[:, 0, lo+1:hi-1]).any((0, 2))
                if changes.sum() > 1:
                    continue
                # Stop at interior paint or a cut running off a corner.
                left = np.flatnonzero(alpha[:lo] == 0)
                right = np.flatnonzero(alpha[hi+1:] == 0)
                if not (len(left) and len(right) and lo - left[-1] <= 3 and right[0] <= 2):
                    continue
                sides = np.array([lo, hi])
                anchors = line[sides, :3]
                backing = saved[k, 1, gap]
                if (backing[:, 3] != 255).any() or (anchors @ TONE).max() > 115:
                    continue
                sky = src[k, 0, [left[-1], hi + 1 + right[0]], :3] @ TONE
                # A real highlight can also be wedged between softened
                # ends. Never extend ink over a color brighter than sky.
                tones = src[k, 0, gap, :3] @ TONE
                if sky.max() < tones.max() or tones.min() - (anchors @ TONE).max() < 17:
                    continue
                same = (src[:, 0, gap, None] == src[:, 0, sides][:, None]).all((0, 3))
                backed = (backing[:, None, :3] == anchors).all(2)
                if hi - lo == 2 and not same.all() and not (saved[k, 1, sides, :3] == anchors).all():
                    continue
                if not backed.any(1).all():
                    # A shaded outline may be lighter in the middle. Only
                    # accept a continuous matching swatch with dark support.
                    if not (same.all() and hi - lo >= 3 and (anchors[0] == anchors[1]).all()
                            and (backing[:, :3] @ TONE < min(105, tones.min() - 12)).all()):
                        continue
                elif (anchors[0] != anchors[1]).any():
                    same &= backed
                    if not same.any(1).all():
                        continue
                # Use the nearer matching end. For a darker middle shade
                # between two lighter shades, estimate coverage from sky.
                idx = np.arange(lo + 1, hi)
                nearest = np.where(same, abs(idx[:, None] - sides), 40).argmin(1)
                patch = line[sides[nearest]].copy()
                missing = ~same.any(1)
                if missing.any():
                    mid = tones[missing]
                    if len(mid) < 2 or (src[k, 0, sides, :3] @ TONE).min() < mid.max() + 8:
                        continue
                    if sky.min() < mid.max() + 10:
                        continue
                    fraction = (sky.mean() - mid) / (sky.mean() - anchors[0] @ TONE)
                    patch[missing, 3] = np.rint(255 * np.clip(fraction, .14, .94))
                out[k, 0, gap] = patch
    return result


def corrections(face, item, pixels):
    """A previously selected neutral, independent shiny or effect remains locked."""
    if item.get("preserve_selection") or item.get("reflections"):
        return pixels
    if review.model.separate(review.original(face)):
        return pixels
    protected = review.unpack(item["accents"]) if "accents" in item else np.zeros(pixels.shape[:3], bool)
    return recover(face["paint"], pixels, protected)


def translucency(paint, mask, base, target):
    """Encode the reviewed result in the existing v7 source-index/opacity format.

    The format has two mutually exclusive types of transparency layer. When
    converting a soft edge to explicit coverage, also record any nearby
    semitransparent pixels whose ink depended on the old layer. Replaying
    this must leave every pixel outside the reviewed patch byte-identical.
    """
    diff = (base != target).any(3)
    if (diff & ((target[..., 3] == 255) | ~mask)).any():
        raise ValueError("Cannot reproduce a solid or transparent pixel with a translucent layer")
    layers = defaultdict(lambda: np.zeros_like(mask))
    for k, y, x in zip(*np.where(diff)):
        color = target[k, y, x, :3]
        sources = np.flatnonzero(mask[k] & (paint[k, ..., :3] == color).all(2))
        if not len(sources):
            raise ValueError("Missing source ink for a border pixel")
        layers[int(sources[0]), int(target[k, y, x, 3])][k, y, x] = True
    return [dict(source_index=index, opacity=alpha, region=review.pack(region))
            for (index, alpha), region in layers.items()]


def revised(face, item, target):
    """Keep the masks and upstream evidence. Require an exact replay before editing."""
    before = np.stack([face[k] for k in review.LOOKS])
    diff = (before != target).any(3)
    record = dict(item, changed=bool(diff.any()), difference=diff.sum((1, 2)).tolist(),
                  removed=[0, 0], restored=[0, 0])
    if not diff.any():
        return record
    if diff[:, 1:-1, 1:-1].any() or (before[..., 3][diff] != 255).any():
        raise ValueError("Only solid pixels at the frame can be softened")
    record.pop("soft_edges", None)
    base = review.render(face, record)
    record["reflections"] = translucency(face["paint"], review.unpack(item["foreground"]), base, target)
    if not np.array_equal(review.render(face, record), target):
        raise ValueError("Border repair failed replay")
    alpha = target[..., 3]
    return dict(record, rgba_sha256=review.rgba_hashes(target),
                partial=((alpha > 0) & (alpha < 255)).sum((1, 2)).tolist(),
                frame_ink=review.pack(diff),
                notes=item["notes"] + ["Continue softened outline along the clipped frame."])


def build(row, faces, checkout, output, revision, reviewer, targets):
    path, binding, sprite, _, previous = review.source(row, revision)
    review.verify(row, faces, previous, sprite, revision, checkout, strict_code=True)
    palette = review.cutout.Palette(sprite.palettes)
    if palette.locked:
        raise ValueError("Linked palettes require separate review")
    items = {d["drawing"]: d for d in previous["drawings"]}
    records, edits, labels = [], {}, []
    for face in faces:
        key = face["drawing"]
        target = targets[key]
        item = revised(face, items[key], target)
        records.append(item)
        if item["changed"]:
            edits[key] = palette.encode(face["indices"], target)
            labels.append(face["expression"])
    if not edits:
        raise ValueError("No frame repairs")
    attribution = dict(contributor="tools/portrait_frame.py", source=f"SPU sha256:{binding}",
                       note="Recover clipped outline shading from the original PMD colors.")
    receipt = dict(previous, input=row["file"], input_sha256=binding, reviewer=reviewer,
                   drawings=records, attribution=attribution, previous_review=previous,
                   frame_tool_sha256=review.digest(Path(__file__).read_bytes()))
    dest = output / "candidates" / (row["id"] + ".spu")
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(path, dest)
    if review.digest(dest.read_bytes()) != binding:
        raise ValueError("Input changed during review")
    review.editor.edit(dest, edits, receipt, colors=palette.extra)
    saved = review.inputs.Sprite.read(dest)
    placed = review.inputs._placed(saved)
    reviewed = [dict(f, **placed[f["drawing"]]) for f in faces]
    review.verify(row, reviewed, receipt, saved, revision, checkout, strict_code=True)
    return dict(id=row["id"], name=row["name"], file=str(dest),
                sha256=review.digest(dest.read_bytes()), batch="portrait-frame",
                note="Smoothed the outline at the picture edge in " + ", ".join(labels) + ".")


def run(checkout, only, output, reviewer):
    checkout = checkout.resolve()
    revision = review.inputs.pmd.revision(checkout, None)
    if output:
        if not reviewer or not reviewer.strip() or not reviewer.isprintable():
            raise ValueError("Name the reviewer to build candidates")
        output = output.resolve()
        if output.is_relative_to(review.ROOT) or output.is_relative_to(checkout):
            raise ValueError("Choose a fresh output directory outside the repositories")
        output.mkdir(parents=True, exist_ok=False)
    manifest = []
    scanned = changed = 0
    for row, faces in review.inputs.load_faces(checkout, review.ROOT, only=only, include_reviewed=True):
        if not faces:
            continue
        sprite = review.inputs.Sprite.read(review.ROOT / row["file"])
        receipt = json.loads(sprite.extra(review.editor.RECEIPT) or "{}")
        if receipt.get("version") != review.VERSION or len(sprite.palettes) != 2:
            continue
        items = {d["drawing"]: d for d in receipt["drawings"]}
        targets, found = {}, []
        for face in faces:
            key = face["drawing"]
            pixels = np.stack([face[k] for k in review.LOOKS])
            targets[key] = corrections(face, items[key], pixels)
            if not np.array_equal(pixels, targets[key]):
                found.append(key)
        scanned += len(faces)
        if found:
            changed += len(found)
            print(row["id"], *found, flush=True)
            if output:
                manifest.append(build(row, faces, checkout, output, revision, reviewer, targets))
    if output:
        (output / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
    print(f"{scanned} reviewed drawings checked, {changed} proposed corrections.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("checkout", type=Path)
    parser.add_argument("--only", nargs="+")
    parser.add_argument("--output", type=Path, help="build Smeargle candidates in a fresh directory")
    parser.add_argument("--reviewer")
    args = parser.parse_args()
    run(args.checkout, args.only, args.output, args.reviewer)
