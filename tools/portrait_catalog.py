#!/usr/bin/env python3
"""Search Special portraits and count the standard drawings still needed.

    python3 tools/portrait_catalog.py --tag shadowed --tag glowing-eyes
    python3 tools/portrait_catalog.py --missing             # primary forms
    python3 tools/portrait_catalog.py --missing --forms     # all forms
    python3 tools/portrait_catalog.py --check               # compare with active sprites
"""
import argparse
import json
import re
from pathlib import Path

if __package__:
    from .coverage import EMOTIONS, GENERATIONS, SPECIALS, Sprite, features, group_of
else:
    from coverage import EMOTIONS, GENERATIONS, SPECIALS, Sprite, features, group_of

ROOT = Path(__file__).resolve().parents[1]
STANDARD = ("neutral", *EMOTIONS)
DRAWINGS = {"portrait-" + slot for slot in SPECIALS}


def unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Duplicate key: {key}")
        result[key] = value
    return result


def mapping(value, name):
    if not isinstance(value, dict):
        raise ValueError(f"Expected an object for {name}")
    return value


def catalog(text):
    data = json.loads(text, object_pairs_hook=unique)
    if not isinstance(data, dict) or type(data.get("version")) is not int or data["version"] != 1:
        raise ValueError("Expected a version 1 portrait catalog")
    labels = set()
    for group, names in mapping(data.get("labels"), "labels").items():
        for name, definition in mapping(names, group).items():
            if (not re.fullmatch("[a-z][a-z0-9]*(-[a-z0-9]+)*", name) or name in labels
                    or not isinstance(definition, str) or not definition.strip()):
                raise ValueError(f"Invalid or repeated label in {group}: {name}")
            labels.add(name)
    if not labels.issuperset(STANDARD):
        raise ValueError(f"Missing standard labels: {sorted(set(STANDARD) - labels)}")
    assignments = {}
    for sid, drawings in mapping(data.get("portraits"), "portraits").items():
        if not drawings:
            raise ValueError(f"Empty entry for {sid}")
        for key, record in mapping(drawings, sid).items():
            tags = mapping(record, f"{sid}/{key}").get("tags")
            if (key not in DRAWINGS
                    or not isinstance(tags, list) or not all(isinstance(t, str) and t in labels for t in tags)
                    or len(tags) != len(set(tags)) or not isinstance(record.get("note", ""), str)):
                raise ValueError(f"Invalid drawing or tags at {sid}/{key}: {tags}")
            assignments[sid, key] = tags
    return labels, assignments


def inventory(root, forms=False):
    """Approved entries supersede sources. Eligibility comes from visible looks alone."""
    rows = {r["id"]: r for path in ("sources/index.json", "index.json")
            for r in json.loads((root / path).read_text())["sprites"]}
    for sid, row in rows.items():
        if group_of(sid.split("/")[0], row["number"]) not in GENERATIONS:
            continue
        # As in consolidate.Library.entry, form names end with a parenthesized suffix.
        if not forms and re.search(r" \(.+\)$", row["name"]):
            continue
        sprite = Sprite.read(root / row["file"])
        yield sid, sprite, features(sprite, None)


def gaps_by_form(root, forms=False):
    gaps = {}
    for sid, _, found in inventory(root, forms):
        gaps[sid] = [] if "portrait" in found else ["neutral"]
        gaps[sid].extend(e for e in EMOTIONS if "emotion_" + e not in found)
    return gaps


def check(root, assignments):
    specials = set()
    for sid, sprite, found in inventory(root, forms=True):
        for slot in SPECIALS:
            if "emotion_" + slot not in found:
                continue
            key = "portrait-" + slot
            view = sprite.find(sprite.views, "portrait")
            look = sprite.looks[sprite.find(sprite.looks, slot)]
            if not any(v == view and sprite.drawings[a]["id"] == "portrait" and sprite.drawings[b]["id"] == key
                       for v, a, b in look["replace"]):
                raise ValueError(f"{sid}: {slot} does not select {key}")
            specials.add((sid, key))
    stale, missing = assignments.keys() - specials, specials - assignments.keys()
    if stale or missing:
        raise ValueError(f"Stale catalog entries: {sorted(stale)}. Missing entries: {sorted(missing)}")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--tag", action="append", help="list Specials with every requested label")
    mode.add_argument("--check", action="store_true", help="verify assignments against all forms")
    mode.add_argument("--missing", action="store_true", help="list absent standard portraits, shortest lists first")
    parser.add_argument("--forms", action="store_true", help="include alternate forms in --missing")
    args = parser.parse_args()
    if args.forms and not args.missing:
        parser.error("--forms requires --missing")
    if args.missing:
        gaps = gaps_by_form(ROOT, args.forms)
        for sid in sorted(gaps, key=lambda s: (len(gaps[s]), s)):
            if gaps[sid]:
                print(sid, len(gaps[sid]), *gaps[sid])
        return
    labels, assignments = catalog((ROOT / "docs/portrait-labels.json").read_text())
    if args.tag:
        wanted = set(args.tag)
        if wanted - labels:
            parser.error(f"Unknown labels: {sorted(wanted - labels)}")
        for (sid, key), tags in sorted(assignments.items()):
            if wanted.issubset(tags):
                print(sid, key, *tags)
        return
    if args.check:
        check(ROOT, assignments)
        print(f"Verified {len(assignments)} Special drawings across all forms.")
        return
    gaps = gaps_by_form(ROOT)
    print(f"Primary forms: {len(gaps)}, missing neutral: {sum('neutral' in v for v in gaps.values())}, "
          f"incomplete sets: {sum(map(bool, gaps.values()))}, missing drawings: {sum(map(len, gaps.values()))}")
    print(f"Specials across all forms: {len(assignments)}, unclassified: {sum(not v for v in assignments.values())}")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError) as exc:
        raise SystemExit(str(exc))
