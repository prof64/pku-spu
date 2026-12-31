#!/usr/bin/env python3
"""Stage verified Smeargle portrait edits for local review.

    SPU_JOBS=2 python3 tools/portrait_batch.py manifest.json --spu /path/to/spu

The manifest lists {id, name, file, batch, note} objects with absolute file
paths. Include only candidates that passed the portrait and artwork checks.
When supplied, the sha256 field must match the reviewed file exactly.
Repeat --batch NAME to select a subset. Nothing is sent or approved here.
"""
import argparse
from hashlib import sha256
import json
from pathlib import Path

if __package__:
    from . import batch, provenance
else:
    import batch, provenance


def stage(rows, spu=None, *, batches=(), by=None):
    spu = batch.spu_command(spu)
    if not spu:
        raise ValueError("Checking portraits requires the spu command (--spu)")
    if not isinstance(rows, list) or not rows:
        raise ValueError("Expected a nonempty list of portrait candidates")
    selected, seen = [], set()
    known = batch.known_names()
    fields = ("id", "name", "file", "batch", "note")
    for n, row in enumerate(rows, 1):
        if not isinstance(row, dict) or any(not isinstance(row.get(k), str) or not row[k].strip() for k in fields):
            raise ValueError(f"Row {n} needs id, name, file, batch and a review note")
        if batches and row["batch"] not in batches:
            continue
        target = row["batch"], row["id"]
        if not batch.PLAIN.fullmatch(row["batch"]) or row["id"] not in known or target in seen:
            raise ValueError(f"Row {n} has an invalid or duplicate destination: {target}")
        seen.add(target)
        path = Path(row["file"])
        if not path.is_absolute() or not path.is_file():
            raise ValueError(f"Row {n} needs an existing absolute file path: {path}")
        if "sha256" in row and sha256(path.read_bytes()).hexdigest() != row["sha256"]:
            raise ValueError(f"Row {n} differs from the reviewed candidate: {row['id']}")
        selected.append(argparse.Namespace(**{k: row[k] for k in fields}, spu=spu, by=by,
                                           origin=None, review=None, title=None, about=None, as_is=False))
    missing = set(batches) - {r.batch for r in selected}
    if missing:
        raise ValueError("Unknown batches: " + ", ".join(sorted(missing)))

    # Preserve every per-file check in add. Rebuild the shared index once,
    # including after a partial run if a later candidate failed validation.
    added = 0
    try:
        for args in selected:
            batch.add(args, refresh=False)
            added += 1
    finally:
        if added:
            batch.waiting(spu)
            provenance.check()
    return added


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("manifest", type=Path)
    parser.add_argument("--spu", help="path to the spu command")
    parser.add_argument("--batch", action="append", default=[], help="batch to include, repeatable")
    parser.add_argument("--by", help="public contributor if omitted from the Smeargle event")
    args = parser.parse_args()
    try:
        count = stage(json.loads(args.manifest.read_text()), args.spu, batches=args.batch, by=args.by)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(f"Staged {count} candidates for local review.")


if __name__ == "__main__":
    main()
