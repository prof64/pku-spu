#!/usr/bin/env python3
"""Count sprite features by generation, reading each actual sprite once.

    python3 tools/coverage.py                   # species, counting any form
    python3 tools/coverage.py --entries         # forms, fan games, props and eggs
    python3 tools/coverage.py --json            # both tables, including every map action

A feature counts once per species if a single form has the whole feature. An
approved file supersedes its source. Pending revisions never add coverage.
Only layout and full completion come from the indexes' last schema check.
"""
import argparse
import json
from collections import Counter, defaultdict
from pathlib import Path

if __package__:
    from .batch import GROUPS, told
    from .spufile import Sprite
else:
    from batch import GROUPS, told
    from spufile import Sprite

ROOT = Path(__file__).resolve().parent.parent
GENERATIONS = tuple(k for k, g in GROUPS.items() if "numbers" in g)
BATTLE = {"battle-front", "battle-back"}
MOVES = ("idle", "attack", "hit", "faint", "special", "sleep")
# PKU v1 permits the three left-facing views to mirror their counterparts.
MAP = {"map-down", "map-down-right", "map-right", "map-up-right", "map-up"}
EMOTIONS = ("happy", "pain", "angry", "worried", "sad", "crying", "shouting", "teary-eyed",
            "determined", "joyous", "inspired", "surprised", "dizzy", "sigh", "stunned")
SPECIALS = tuple(f"special-{n}" for n in range(4))
NOTES = (
    "Approved versions take precedence over sources. Pending revisions are excluded.",
    "Battle motions require both views. Walk and the six standard map actions require all directions, "
    "allowing mirrors, except map Sleep which requires down. Other map actions count in any direction.",
    "Extra expressions include the four special slots. The 15 standard expressions exclude neutral and specials.",
    "Only layout and full completion use the last indexed schema check. Counts indicate presence, not quality.",
)


def portrait_emotions(sprite, index, shown):
    """Only count replacements of a displayed portrait with another placed drawing."""
    return {look["id"] for look in sprite.looks if look["id"] in EMOTIONS + SPECIALS
            if any(v == index and a in shown and b != a and sprite.drawings[b]["places"][v]
                   for v, a, b in look["replace"])}


def features(sprite, gaps):
    """A shared motion name can refer to a map action, battle action or both."""
    views = {v["id"]: i for i, v in enumerate(sprite.views) if v["color"]}
    lit = {v["id"] for v in sprite.views if v["color"] and v["light"]}
    animations = {a["id"]: a["motions"] for a in sprite.animations}
    directions = {v for v in views if v.startswith("map-")}
    looks = {look["id"] for look in sprite.looks}
    has_map = MAP <= directions
    present = set()
    for action, motions in animations.items():
        active = {name for name, i in views.items() if motions[i] is not None}
        if BATTLE <= active and action in MOVES:
            present.add(action)
        if action == "sleep":
            on_map = "map-down" in active
        elif action == "walk" or action in MOVES:
            on_map = has_map and directions <= active
        else:
            on_map = bool(directions & active)
        if on_map:
            present.add("walk" if action == "walk" else "map_" + action)
    portrait = views.get("portrait")
    faces = set()
    if portrait is not None and "idle" in animations and animations["idle"][portrait]:
        shown = {d for track in animations["idle"][portrait]["tracks"] for _, d in track["image"]
                 if d is not None and sprite.drawings[d]["places"][portrait]}
        if shown:
            present.add("portrait")
            faces = portrait_emotions(sprite, portrait, shown)
            present.update("emotion_" + face for face in faces)
    flags = {
        "emotion": bool(faces), "all_emotions": set(EMOTIONS) <= faces,
        "map": has_map, "maplit": has_map and directions <= lit,
        "front": "battle-front" in views, "back": "battle-back" in views,
        "battle": BATTLE <= views.keys(), "lit": BATTLE <= lit,
        "all6": set(MOVES) <= present,
        "shiny": "shiny" in looks, "eyes": "eyes-closed" in looks, "female": "female" in looks,
        "layout": BATTLE <= views.keys() and gaps is not None and not any(g.startswith("layout:") for g in gaps),
        "complete": gaps == [],
    }
    return present | {key for key, value in flags.items() if value}


def group_of(group, number):
    if group == "gen5" and number > GROUPS["gen5"]["numbers"][1]:
        return "eggs" if number in (683, 684) else "props"
    return group


def inventory(root):
    waiting = {r["id"] for r in json.loads((root / "batches/index.json").read_text())["sprites"]}
    selected = {}
    for path, approved in (("sources/index.json", False), ("index.json", True)):
        idx = json.loads((root / path).read_text())
        gaps = told(idx)
        for row in idx["sprites"]:
            selected[row["id"]] = row, approved, gaps.get(row["id"])
    for key, (row, approved, gaps) in selected.items():
        group = group_of(key.split("/")[0], row["number"])
        found = features(Sprite.read(root / row["file"]), gaps)
        if approved:
            found.add("approved")
        if key in waiting:
            found.add("review")
        yield group, row["number"], found


def labels(actions):
    names = {
        "total": "Total", "portrait": "Portrait", "emotion": "Any extra expression",
        "all_emotions": "All 15 standard expressions", "map": "Map views", "walk": "Walk",
        "maplit": "Map lighting", "front": "Battle front", "back": "Battle back",
        "battle": "Both battle views", "layout": "Battle layout", "lit": "Battle lighting",
        "all6": "All six battle animations", "shiny": "Shiny", "eyes": "Eyes closed",
        "female": "Female variant", "approved": "Approved", "review": "Revision in review",
        "complete": "All requirements met",
    }
    names.update({a: a.capitalize() for a in MOVES})
    names.update({"emotion_" + e: e.replace("special-", "special ").capitalize() for e in EMOTIONS + SPECIALS})
    names.update({a: "Map " + a[4:].replace("-", " ") for a in sorted(actions | {"map_" + m for m in MOVES})})
    return names


def report(records):
    species = defaultdict(set)
    entries = {g: Counter() for g in (*GROUPS, "props", "eggs")}
    for group, number, present in records:
        entries[group].update(present)
        entries[group]["total"] += 1
        if group in GENERATIONS:
            species[group, number].update(present)
    # The denominator includes missing species, even if no source exists yet.
    dex = {g: Counter() for g in GENERATIONS}
    for group in GENERATIONS:
        lo, hi = GROUPS[group]["numbers"]
        for number in range(lo, hi + 1):
            dex[group]["total"] += 1
            dex[group].update(species.get((group, number), ()))
    names = labels({k for row in entries.values() for k in row if k.startswith("map_")})

    def table(groups):
        groups["total"] = sum(groups.values(), Counter())
        return {group: {key: counts[key] for key in names} for group, counts in groups.items()}

    return {"species": table(dex), "entries": table(entries), "labels": names, "notes": NOTES}


def markdown(data, entries):
    table = data["entries" if entries else "species"]
    print("Forms count separately. Props have placeholder backs." if entries
          else "A species counts once if any single form has the feature.")
    print(*NOTES, sep="\n")
    for title, fields in (
        ("Overview", ["portrait", "emotion", "all_emotions", "walk", "battle", "lit", "all6", "approved", "complete"]),
        ("Battle", ["front", "back", "layout", *MOVES]),
        ("Map", ["map", "walk", "maplit", *("map_" + m for m in MOVES)]),
        ("Looks and review", ["shiny", "eyes", "female", "review"]),
        ("Expressions", ["emotion_" + e for e in EMOTIONS[:8]]),
        ("More expressions", ["emotion_" + e for e in EMOTIONS[8:] + SPECIALS]),
    ):
        cols = ["total", *fields]
        print(f"\n### {title}\n")
        print("| Group | " + " | ".join(data["labels"][key] for key in cols) + " |")
        print("| --- |" + " ---: |" * len(cols))
        for group, row in table.items():
            print(f"| {group} | " + " | ".join(str(row[key]) for key in cols) + " |")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--entries", action="store_true", help="include all forms and fan games separately")
    mode.add_argument("--json", action="store_true", help="both tables, including additional map animations")
    args = parser.parse_args()
    data = report(inventory(ROOT))
    if args.json:
        print(json.dumps(data, indent=2))
    else:
        markdown(data, args.entries)
