"""Compare automatic cutouts with final reviewed masks on whole held-out species.

    python3 tools/portrait_benchmark.py ../SpriteCollab --details
    python3 tools/portrait_benchmark.py ../SpriteCollab --weights ../experiment.npz

Read only. The first command uses the shipped model. The second uses a new
model and its own adjacent training recipe, without replacing any files.
"""
import argparse
import json
import re
from pathlib import Path

import numpy as np

if __package__:
    from . import portrait_review as review
else:
    import portrait_review as review


def difference(face, proposal):
    actual = np.stack([face[k][..., 3] > 0 for k in review.LOOKS])
    predicted = review.unpack(proposal["foreground"])
    missing = (actual & ~predicted).sum((1, 2))
    excess = (predicted & ~actual).sum((1, 2))
    return dict(missing=missing.tolist(), excess=excess.tolist(),
                total=int(missing.sum() + excess.sum()))


def compare(row, faces, receipt, predictor, locked):
    if receipt.get("version") != review.VERSION:
        raise ValueError(f"{row['id']} has no complete review")
    # Always predict from the original art. Copying a prior selection's
    # regular mask would give the predictor part of the answer.
    for face in faces:
        proposal = review.propose(face, predictor, {}, locked=locked)
        yield dict(id=row["id"], species=row["number"], drawing=face["drawing"],
                   expression=face["expression"], **difference(face, proposal))


def summarize(cases):
    counts = {}
    for label in ("standard", "special"):
        group = [c for c in cases if c["expression"].startswith("Special") == (label == "special")]
        if not group:
            continue
        counts[label] = dict(species=len({c["species"] for c in group}), drawings=len(group),
                             exact_both=sum(c["total"] == 0 for c in group),
                             differing_pixels_per_image=sum(c["total"] for c in group) / (2 * len(group)))
    return counts


def evaluate(checkout, weights, *, only=None, details=False):
    recipe = json.loads(weights.with_suffix(".json").read_text())
    digest = review.digest(weights.read_bytes())
    if recipe["weights_sha256"] != digest:
        raise ValueError("Weights differ from the training recipe")
    excluded = set(recipe["held_out"])
    if not excluded or any(type(n) is not int or n < 1 for n in excluded):
        raise ValueError("The model needs a nonempty set of held-out species")
    root = review.ROOT
    ids = {r["id"] for name in ("sources/index.json", "index.json")
           for r in json.loads((root / name).read_text())["sprites"]
           if r.get("number") in excluded and re.fullmatch(r"gen\d+/.+", r["id"])}
    if only is not None:
        if not only or not set(only) <= ids:
            raise ValueError("Select IDs belonging to held-out species only")
        ids = set(only)
    predictor = review.model.Model(weights)
    revision = review.inputs.pmd.revision(checkout, None)
    cases = []
    for row, faces in review.inputs.load_faces(checkout, root, only=ids, include_reviewed=True):
        if not faces and only is None:
            continue
        if row.get("number") not in excluded or not faces:
            raise ValueError(f"{row['id']} is not a held-out portrait")
        _, _, sprite, _, receipt = review.source(row, revision)
        cases.extend(compare(row, faces, receipt, predictor, len(sprite.palettes) > 2))
    expected = excluded if only is None else ids
    key = "species" if only is None else "id"
    if {r[key] for r in cases} != expected:
        raise ValueError("Missing reviewed portraits for the training recipe")
    result = dict(upstream=revision, model_sha256=digest, **summarize(cases))
    if details:
        result["differences"] = sorted((c for c in cases if c["total"]),
                                       key=lambda c: -c["total"])
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("checkout", type=Path)
    parser.add_argument("--weights", type=Path, default=review.model.WEIGHTS)
    parser.add_argument("--only", nargs="+", help="limit to these held-out sprite IDs")
    parser.add_argument("--details", action="store_true", help="list disagreements, largest first")
    args = parser.parse_args()
    print(json.dumps(evaluate(args.checkout.resolve(), args.weights, only=args.only, details=args.details), indent=2))
