#!/usr/bin/env python3
"""Build a portrait review set from the original PMD files and current library.

    python3 tools/rematte.py /path/to/SpriteCollab /path/to/review
    python3 tools/rematte.py /path/to/SpriteCollab /path/to/sample --only gen1/0025-pikachu

The output directory must be new and outside the repository. Originals are
never modified. Smeargle applies the changes to independent working copies.
"""
import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import shutil
import subprocess

import numpy as np

if __package__:
    from . import portrait_matte as matte, portrait_edit, portrait_inputs, provenance
else:
    import portrait_matte as matte
    import portrait_edit, portrait_inputs, provenance

ROOT = Path(__file__).resolve().parents[1]


def checksum(path):
    return sha256(path.read_bytes()).hexdigest()


def build(row, faces, checkout, output, revision, model, method):
    source = ROOT / row["file"]
    data = source.read_bytes()
    provenance.validate_file(row["file"], data)
    sprite = portrait_inputs.Sprite.parse(data)
    imported = json.loads(sprite.extra("import/pmd-collab.json") or "{}")
    if imported.get("commit") != revision:
        raise ValueError(f"{row['id']}: source revision mismatch")
    previous = json.loads(sprite.extra(portrait_edit.RECEIPT) or "{}")
    if previous and (not previous.get("selection") or any(f["drawing"] == "portrait" for f in faces)):
        raise ValueError(f"{row['id']}: this portrait has already been processed")
    palettes = [np.asarray(p["colors"], np.uint8) for p in sprite.palettes]
    edits, extra, records = {}, [], []
    for face, indices, alpha, flags in matte.process(faces, model):
        key = face["drawing"]
        old = face["normal"][..., 3]
        if not np.isin(old, [0, 255]).all() or not np.array_equal(old, face["shiny"][..., 3]):
            raise ValueError(f"{row['id']} {key}: already has a custom matte")
        partial = int(((alpha > 0) & (alpha < 255)).sum())
        removed = int(((alpha == 0) & (old > 0)).sum())
        repainted = int(((indices != face["indices"]) & (alpha > 0)).sum())
        restored = int(((alpha > 0) & (old == 0)).sum())
        if removed >= 120 and old.min() == 0:
            flags.append("extensive removal")
        if "check shiny silhouette" in flags:
            separate = matte.separate_shiny(face, model, indices, alpha, palettes, extra)
            if separate:
                indices, alpha, warnings = separate
                flags.extend("shiny " + s for s in warnings)
            else:
                # Never use a new silhouette on an incompatible shiny variant.
                flags.append("held for shiny review")
                indices, alpha = face["indices"], old
                partial = removed = repainted = restored = 0
        changed = not (np.array_equal(indices, face["indices"]) and np.array_equal(alpha, old))
        if changed:
            edits[key] = (indices, alpha)
        files = {face[k]: checksum(checkout / face[k]) for k in ("path", "shiny_path") if face[k]}
        records.append(dict(drawing=key, inputs=files, removed=removed, partial=partial,
                            recolored=repainted, restored=restored, changed=changed, review=flags))
    binding = sha256(data).hexdigest()
    result = {"id": row["id"], "name": row["name"], "input": row["file"], "input_sha256": binding,
              "drawings": records}
    if not edits:
        return result
    attribution = {"source": f"{imported['repository']}@{revision} and SPU sha256:{binding}",
                   "contributor": "tools/portrait_matte.py",
                   "note": "Restore verified ink from original art, remove background remnants and recover edge color and opacity."}
    receipt = dict(method, attribution=attribution, **result)
    if previous:
        receipt["previous_matte"] = previous
    target = output / "candidates" / (row["id"] + ".spu")
    target.parent.mkdir(parents=True, exist_ok=True)
    # Preserve the exact input. Only Smeargle edits the working copy.
    shutil.copyfile(source, target)
    if checksum(target) != binding:
        raise ValueError(f"{source}: changed during the run")
    portrait_edit.edit(target, edits, receipt, colors=extra)
    result.update(candidate=target.relative_to(output).as_posix(), sha256=checksum(target))
    return result


def run(checkout, output, only):
    if output == ROOT or ROOT in output.parents or checkout == output or checkout in output.parents:
        raise ValueError("Choose an output directory outside the source repositories")
    revision = portrait_inputs.pmd.revision(checkout, None)
    output.mkdir(parents=True, exist_ok=False)
    model = matte.fit(checkout)
    model_path = output / "backgrounds.json"
    model_path.write_text(json.dumps(model, sort_keys=True))
    method = dict(version=matte.VERSION, upstream=revision, model_sha256=checksum(model_path),
                  code={p.name: checksum(p) for p in map(Path, (matte.__file__, portrait_inputs.__file__,
                                                               portrait_edit.__file__, __file__))})
    (output / "method.json").write_text(json.dumps(method, indent=2))
    summary = Counter()
    with (output / "results.jsonl").open("x") as journal:
        for row, faces in portrait_inputs.load_faces(checkout, ROOT, only=only):
            if not faces:
                continue
            result = build(row, faces, checkout, output, revision, model, method)
            journal.write(json.dumps(result, ensure_ascii=False) + "\n")
            journal.flush()
            summary.update(files=1, candidates=int("candidate" in result), drawings=len(faces),
                           changed=sum(d["changed"] for d in result["drawings"]))
            if summary["files"] % 100 == 0:
                print(dict(summary), flush=True)
    print(dict(summary))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("checkout", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--only", nargs="+", help="limit to these library IDs")
    args = parser.parse_args()
    run(args.checkout.expanduser().resolve(), args.output.expanduser().resolve(), set(args.only) if args.only else None)
