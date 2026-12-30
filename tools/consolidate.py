#!/usr/bin/env python3
"""Bring another source of sprites into the library: its parts go into the Pokémon the library
already has, and a Pokémon it does not have yet gets a stub.

    tools/consolidate.py pmd-collab <checkout of PMDCollab/SpriteCollab> [--dex 1-151] [--parts portrait] [--named-only] [--force]
    tools/consolidate.py credits        give every sprite already here the credits for what it holds

A source gives parts of a Pokémon: its portrait, its map views, later perhaps a battle view.
For every Pokémon of the source:

- **The library has it** (in the library, in `sources/`, waiting in a batch): the parts are put
  into every one of those files, beside what is there. Nothing else in the file changes.
- **The library does not**: it gets a stub, `sources/<group>/<number>-<name>.spu`, holding only
  what this source gives, and a line in `sources/index.json`. A source never skips a Pokémon.
  The group is the library's (README, "Groups"): the species' generation for an official one.

Every part says where it came from and who made it, in the file's `credits.json` extra:

    {"credits": [{"part": "portrait", "role": "author", "name": "...", "contact": "...",
                  "source": "PMD Sprite Collab", "url": "...", "licence": "CC BY-NC 4.0", "note": "..."}]}

`part` is one of battle, map, portrait, lighting, animation, looks, all. `role` is author (a
person who made that part), source (a game or collection it is taken from as it is) or influence
(a work it was redrawn from). One row per part and name; the library's owner is "Prof64".
Smeargle shows these. What a source brought is also noted in an extra of its own
(`import/<source>.json`: the commit it was read at, and what it could not bring), which is how
running it again replaces its own parts and nobody else's: a portrait or map view that did not
come from the source is left alone.

An unchanged source revision is skipped unless --force is given. Refresh every part
of an earlier import together (the parts share a palette). A sprite edited since its
import, or imported before replacement checks existed, needs --review with the reason
for replacing the old parts. Earlier credits stay until separately reviewed.
Afterwards run `tools/batch.py gaps`, which checks every sprite and rewrites the indexes.

Needs Pillow and numpy, and the `spu` command for the stubs' thumbnails (--spu, or $SPU).

Adding a source: write a reader that yields `Found` (below) for each Pokémon, and a command for
it in `main`. `merge` and `consolidate` do the rest, the stub rule included.

## PMD Sprite Collab (sprites.pmdcollab.org)

Portraits (40 × 40, one per emotion) and the walking sprites of Pokémon Mystery Dungeon, which
is what the library's schema asks of `portrait` and the `map-` views. As they are brought in:

- **Portrait**: the Pokémon alone, on nothing: the backdrop the collab draws behind it is taken
  out, so a game puts its own behind. A pixel goes only when it is exactly what the collab's shared
  backdrops have at that place, is so in the shiny portrait too, is not what the Pokémon has there
  in its other emotions, and is joined to the frame's edge through such pixels (`pmd_backdrop`,
  `pmd_portraits`): nothing inside the Pokémon's outline is ever taken out, and when in doubt a
  pixel stays. Where the backdrop is one of a kind (a pattern of its own) it is kept whole, and
  the import extra says so; where only part of it is shared, the rest of it stays.
  `Normal` is the portrait; every other emotion is a look of the schema's emotion
  dial (`happy`, `teary-eyed`; `special-0` and the like are the sprite's own). The collab's
  flipped drawings (`Normal^`) are left out.
- **Map views**: each animation sheet has a row per direction, in the schema's order from
  `map-down` round to `map-down-left`. The floor (y = 0) and x = 0 are the middle of the shadow the
  collab marks under every frame, so a hop leaves the ground. A left-facing view that is its
  right-facing one mirrored is left out, as the schema lets it be.
- **Recolored**: where the collab's sprite is not in the colors of the library's battle sprite, it
  is recolored as it is brought (`PMD_RECOLORED`: Bulbasaur's map views and portrait, teal with a green bulb
  as in Black 2 & White 2), and the owner is credited as an author of that part beside the collab's.
  A rerun brings it the same.
- **Animations**: a frame's duration is in sixtieths of a second, which is a tick here.
  Idle, Walk, Attack, SpAttack (the schema's Special), Hurt (Hit), Faint, Sleep, Eat, Hop and Nod
  take the schema's ids. Attack gets the `strike` cue, and Special and Shoot the `release` cue,
  from the sheet's hit frame. Every other action a Pokémon has in the collab is brought too
  (some 25: Rotate, Pose, Tumble), under the collab's name in the schema's spelling (`rotate`,
  `multi-scratch`, `special-0`), unless `--named-only` is given. One that repeats another
  (`CopyOf`) is an animation of its own showing the same drawings.
- **As the collab drew them**: its moves cut straight into the action, where the schema asks every
  animation to start and end in Idle's first pose, and its Sleep is the breathing alone, with no
  falling asleep or waking. Nothing is redrawn to hide that: `spu check` lists it on each sprite
  (`start:hit`, `loop:sleep`) as still to do.
- **Shiny and female**: the shiny sheets become the shiny palette (a color is a pair: what a
  pixel shows plain, and shiny), so one drawing serves both. Female drawings replace the plain
  ones under the `female` look; an emotion and `female` together show the plain emotion, since a
  look's replacements do not chain.
- **Forms**: megas, regional forms and the like are Pokémon of their own, beside their species.
  The collab's `Altcolor`, `Alternate`, `Cutscene` and `Beta` slots, and anything it marks as not
  canon, are left out.
- **Not brought**: lighting (the map views stay unlit), the eyes-closed look, and the hand and
  head points the collab marks on each frame.
"""
import argparse, concurrent.futures, json, os, re, shutil, subprocess, sys, xml.etree.ElementTree
from hashlib import sha256
from io import BytesIO
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
import batch
from spufile import Sprite, png_write

ROOT = Path(__file__).resolve().parent.parent
SCHEMA = batch.SCHEMA
PROF = "Prof64"
PARTS = ("battle", "map", "portrait", "lighting", "animation", "looks", "all")
MAP_VIEWS = [("map-down", "Map, facing down"), ("map-down-right", "Map, facing down and right"), ("map-right", "Map, facing right"),
             ("map-up-right", "Map, facing up and right"), ("map-up", "Map, facing up"), ("map-up-left", "Map, facing up and left"),
             ("map-left", "Map, facing left"), ("map-down-left", "Map, facing down and left")]
MIRRORS = {"map-up-left": "map-up-right", "map-left": "map-right", "map-down-left": "map-down-right"}


# ---------------------------------------------------------------------------------------------
# What a source found for one Pokémon, in no source's own terms.

class Found:
    """One Pokémon of a source.

    key       what the source calls it (for messages)
    number    its species' number; `form`: None, or the form's name as the source has it
    name      what a stub would be called ("Venusaur (Mega)")
    portrait  None, or {"plain": picture, "looks": {look id: (look name, picture)}, "female": picture or None}
    map       None, or [animation]: {"id", "name", "loop": "whole" | "hold" | None, "cues": [(tick, name)],
              "ticks": [ticks each frame lasts], "frames": [{view id: picture}], "female": the same list or None}
    credits   rows for credits.json
    inputs    per part, the source files and their hashes, variant credits and source names
    note      what the source has that could not be brought (kept in the import extra)

    A picture is (plain, shiny or None, x, y): RGBA arrays of the same size, and where the sprite's
    origin (x = 0, the floor) is in them.
    """

    def __init__(self, key, number, form, name):
        self.key, self.number, self.form, self.name = key, number, form, name
        self.portrait, self.map, self.credits, self.note = None, None, [], []
        self.inputs = {}


# ---------------------------------------------------------------------------------------------
# Credits.

def credits_of(sprite):
    data = sprite.extra("credits.json")
    return json.loads(data)["credits"] if data else []


def set_credits(sprite, rows):
    """One row per part and name, in the order of PARTS, then as given."""
    seen, kept = set(), []
    for row in rows:
        if (row["part"], row["name"]) not in seen:
            seen.add((row["part"], row["name"]))
            kept.append({k: v for k, v in row.items() if v})
    kept.sort(key=lambda r: PARTS.index(r["part"]))
    sprite.set_extra("credits.json", (json.dumps({"credits": kept}, indent=1, ensure_ascii=False) + "\n").encode() if kept else None)


GAMES = {"tandor": "Pokémon Uranium", "torren": "Pokémon Insurgence"}
GEN5 = "Pokémon Black 2 & White 2"


def own_credits(sprite, group, finished, source=None):
    """The credits for what a sprite of the library held before any source was consolidated into it:
    the game its battle views are from, and the owner's lighting and animations. Rows it already
    has for a part are kept as they are."""
    rows = credits_of(sprite)
    has = {r["part"] for r in rows}
    views = {v["id"] for v in sprite.views}
    if "battle" not in has and views & {"battle-front", "battle-back"}:
        game = GAMES.get(group, GEN5)
        if not finished:
            rows.append({"part": "battle", "role": "source", "name": game})
        elif group == "tandor":
            rows.append({"part": "battle", "role": "influence", "name": game, "note": "Redrawn in the Gen 5 layout."})
        elif group == "torren":
            rows.append({"part": "battle", "role": "influence", "name": game})
            rows.append({"part": "battle", "role": "influence", "name": GEN5, "note": "Built on the Gen 5 sprite's parts."})
        else:
            rows.append({"part": "battle", "role": "source", "name": game})
    if finished:
        if "lighting" not in has and any(v["light"] for v in sprite.views):
            rows.append({"part": "lighting", "role": "author", "name": PROF})
        battle = [n for n, v in enumerate(sprite.views) if v["id"].startswith("battle-")]
        moves = {a["id"] for a in sprite.animations if any(a["motions"][n] for n in battle)}
        before = {a["id"] for a in source.animations if any(a["motions"])} if source else {"idle"}
        if "animation" not in has and moves - before:
            rows.append({"part": "animation", "role": "author", "name": PROF})
    set_credits(sprite, rows)


# ---------------------------------------------------------------------------------------------
# Putting found parts into a sprite.

def colored(picture):
    """A picture as the format holds one: a color key and an opacity per pixel. A key is the pair
    (plain color, shiny color), so the shiny look is a palette and the drawing is drawn once."""
    plain, shiny = picture[0].astype(np.uint64), (picture[1] if picture[1] is not None else picture[0]).astype(np.uint64)
    a, b = plain[..., 3], shiny[..., 3]
    same = a == b
    # Where the two are as solid as each other the pixel carries the opacity; where they are not (a
    # mark only the shiny has), the pixel is whole and each palette's color carries its own.
    opacity = np.where(same, a, 255).astype(np.uint8)
    pa, pb = np.where(same, 255, a), np.where(same, 255, b)
    rgb = lambda c, there: np.where(there > 0, c[..., 0] | c[..., 1] << 8 | c[..., 2] << 16, 0)
    key = rgb(plain, a) | pa << 24 | rgb(shiny, b) << 32 | pb << 56
    key[opacity == 0] = 0
    return key, opacity


def cut(picture):
    """A picture cut to what it draws: (offset x, offset y, keys, opacity), or None if it draws nothing."""
    key, opacity = colored(picture)
    ys, xs = np.nonzero(opacity)
    if not len(xs):
        return None
    x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
    return int(x0 - picture[2]), int(y0 - picture[3]), key[y0:y1, x0:x1], opacity[y0:y1, x0:x1]


def same_cut(a, b):
    return (a is None) == (b is None) and (a is None or (a[0] == b[0] and a[1] == b[1] and a[2].shape == b[2].shape
                                                         and np.array_equal(a[2], b[2]) and np.array_equal(a[3], b[3])))


def mirrored(a, b):
    """Whether cut picture `a` is `b` mirrored left to right about x = 0 (or about the pixel there)."""
    if a is None or b is None:
        return a is None and b is None
    return (a[1] == b[1] and a[2].shape == b[2].shape and -(b[0] + b[2].shape[1]) - a[0] in (0, -1, 1)
            and np.array_equal(a[2], b[2][:, ::-1]) and np.array_equal(a[3], b[3][:, ::-1]))


def pack(sizes):
    """Place rectangles (width, height) on a sheet in rows, a pixel apart: (sheet width, height, [(x, y)])."""
    if not sizes:
        return 1, 1, []
    area = sum((w + 1) * (h + 1) for w, h in sizes)
    limit = max(max(w for w, _ in sizes) + 1, int(area ** 0.5 * 1.15) + 1)
    places, x, y, row, width = [None] * len(sizes), 0, 0, 0, 0
    for n in sorted(range(len(sizes)), key=lambda n: (-sizes[n][1], -sizes[n][0])):
        w, h = sizes[n]
        if x and x + w > limit:
            x, y, row = 0, y + row + 1, 0
        places[n] = (x, y)
        x, row, width = x + w + 1, max(row, h), max(width, x + w)
    return width, y + row, places


def took(sprite, source):
    """What an earlier run of this source noted in the sprite; None if it never put anything in it."""
    data = sprite.extra(f"import/{source}.json")
    return json.loads(data) if data else None


def take_out(sprite, source):
    """Remove what an earlier run of this source put into the sprite."""
    noted = took(sprite, source)
    if not noted:
        return
    views = [n for n, v in enumerate(sprite.views) if v["id"] in noted["views"]]
    parts = [n for n, p in enumerate(sprite.parts) if p["id"] in noted["parts"]]
    ours = set(noted["drawings"])
    drawings = [n for n, d in enumerate(sprite.drawings) if d["id"] in ours]
    # its colors are the palettes' last ones, unless something was added after them
    colors = noted["colors"] if noted.get("colors_from", -1) + noted["colors"] == len(sprite.palettes[0]["colors"]) else 0
    sprite.remove(views, parts, drawings, colors)
    sprite.looks = [look for look in sprite.looks if not (look["id"] in noted.get("looks", []) and not look["replace"]
                                                         and not look["show"] and not look["hide"] and look["palette"] is None)]
    sprite.set_extra(f"import/{source}.json", None)


def import_digest(sprite, source):
    """Conservative check for edits, including shared palettes and tracks in other views."""
    previous = sprite.extras
    try:
        sprite.extras = [(p, data) for p, data in previous if p != f"import/{source}.json"]
        return sha256(sprite.encode()).hexdigest()
    finally:
        sprite.extras = previous


def merge(sprite, found, source, about, review=None):
    """Put what a source found into a sprite: its portrait and its map views, beside what is there.
    `about` is kept in the import extra (where it was read, at which commit). A view the sprite has
    that this source did not put there is left alone, and the found part for it is not brought."""
    before = took(sprite, source)
    if before:
        if before.get("key", found.key) != found.key:
            raise ValueError(f"{found.key}: this file belongs to another source form ({before['key']})")
        available = {k for k in ("portrait", "map") if getattr(found, k)}
        if not set(before["parts"]) <= available:
            raise ValueError(f"{found.key}: cannot replace a shared palette partially. "
                             "Include every previously imported part, including map and portrait when both exist.")
        if not (review or "").strip() and before.get("output_sha256") != import_digest(sprite, source):
            raise ValueError(f"{found.key}: existing import has changed or predates edit checks. "
                             "Inspect the prior work and give --review with the reason to replace it.")
        take_out(sprite, source)
    there = {v["id"] for v in sprite.views}
    portrait = found.portrait if "portrait" not in there else None
    animations = found.map if not any(v.startswith("map-") for v in there) else None
    noted = {**about, "views": [], "parts": [], "drawings": [], "looks": [], "colors": 0, "notes": list(found.note)}
    if found.portrait and not portrait:
        noted["notes"].append("The sprite has a portrait of its own; the source's was not brought.")
    if found.map and not animations:
        noted["notes"].append("The sprite has map views of its own; the source's were not brought.")
    if not portrait and not animations:
        return False
    if not sprite.palettes:
        sprite.palettes = [{"id": "normal", "name": "Normal", "colors": []}, {"id": "shiny", "name": "Shiny", "colors": []}]
    shiny = sprite.look("shiny", "Shiny")
    if shiny["palette"] is None:
        if len(sprite.palettes) == 1:
            sprite.palettes.append({"id": "shiny", "name": "Shiny", "colors": list(sprite.palettes[0]["colors"])})
        shiny["palette"] = sprite.find(sprite.palettes, "shiny") or 1
    sheets = {}       # view index: [(drawing index, offset x, offset y, keys, opacity)]

    def part(part_id, name):
        sprite.parts.append({"id": part_id, "name": name, "extra": False, "depth": 0.0})
        noted["parts"].append(part_id)
        return len(sprite.parts) - 1

    def view(view_id, name, canvas):
        at = sprite.add_view({"id": view_id, "name": name, "x": canvas[0], "y": canvas[1], "width": canvas[2], "height": canvas[3]})
        noted["views"].append(view_id)
        sheets[at] = []
        return at

    def drawing(drawing_id, name):
        noted["drawings"].append(drawing_id)
        return sprite.add_drawing(drawing_id, name)

    def look(look_id, name):
        if sprite.find(sprite.looks, look_id) is None:
            noted["looks"].append(look_id)
        return sprite.look(look_id, name)

    idle = sprite.animation("idle", "Idle")

    if portrait:
        size = portrait["plain"][0].shape[:2]
        body = part("portrait", "Portrait")
        at = view("portrait", "Portrait", (-(size[1] // 2), -size[0], size[1], size[0]))
        sprite.views[at]["parts"] = [(body, None)]

        def face(drawing_id, name, picture):
            n = drawing(drawing_id, name)
            key, opacity = colored(picture)
            sheets[at].append((n, -(size[1] // 2), -size[0], key, opacity))
            return n

        plain = face("portrait", "Portrait", portrait["plain"])
        idle["motions"][at] = {"length": 1, "loop": (0, 1), "tracks": [{"part": body, "image": [(0, plain)]}], "cues": []}
        for look_id, (name, picture) in portrait["looks"].items():
            look(look_id, name)["replace"].append((at, plain, face(f"portrait-{look_id}", f"Portrait, {name.lower()}", picture)))
        if portrait["female"]:
            look("female", "Female")["replace"].append((at, plain, face("portrait-female", "Portrait, female", portrait["female"])))

    if animations:
        ids = [v for v, _ in MAP_VIEWS]
        # every frame cut to what it draws, per view, plain and female
        cuts = [[({v: cut(f[v]) if v in f else None for v in ids},
                  {v: cut(g[v]) if v in g else None for v in ids} if a["female"] else None)
                 for f, g in zip(a["frames"], a["female"] or a["frames"])] for a in animations]
        every = [c for row in cuts for pair in row for c in pair if c]
        # a left-facing view that is its right-facing one mirrored is not kept
        kept = [v for v in ids if not (v in MIRRORS and all(mirrored(c[v], c[MIRRORS[v]]) for c in every))]
        kept = [v for v in kept if any(c[v] for c in every)]
        boxes = [(c[v][0], c[v][1], c[v][0] + c[v][2].shape[1], c[v][1] + c[v][2].shape[0]) for c in every for v in ids if c[v]]
        x0, y0 = min(b[0] for b in boxes), min(b[1] for b in boxes)
        canvas = (x0, y0, max(b[2] for b in boxes) - x0, max(b[3] for b in boxes) - y0)
        body = part("map", "Map sprite")
        at = {}
        for v, name in MAP_VIEWS:
            if v in kept:
                at[v] = view(v, name, canvas)
                sprite.views[at[v]]["parts"] = [(body, None)]
        # one drawing per different frame: the same in every view, plain and female
        known, female = {}, look("female", "Female") if any(a["female"] for a in animations) else None
        told = lambda c: None if c is None else (c[0], c[1], c[2].shape, c[2].tobytes(), c[3].tobytes())

        def drawn(pair, name):
            same = tuple(told(side[v]) if side else None for side in pair for v in kept)
            if same in known:
                return known[same]
            if not any(pair[0][v] for v in kept):
                return None
            n = drawing(f"map-{name}", f"Map, {name.replace('-', ' ')}")
            for v in kept:
                if pair[0][v]:
                    sheets[at[v]].append((n, *pair[0][v]))
            if pair[1] and not all(same_cut(pair[0][v], pair[1][v]) for v in kept):
                other = drawing(f"map-{name}-female", f"Map, {name.replace('-', ' ')}, female")
                for v in kept:
                    if pair[1][v]:
                        sheets[at[v]].append((other, *pair[1][v]))
                        female["replace"].append((at[v], n, other))
            known[same] = n
            return n

        for a, row in zip(animations, cuts):
            shown = [drawn(pair, f'{a["id"]}-{n}') for n, pair in enumerate(row)]
            length = sum(a["ticks"])
            loop = {"whole": (0, length), "hold": (length - 1, length)}.get(a["loop"])
            target = sprite.animation(a["id"], a["name"])
            for v in kept:
                if not any(pair[0][v] for pair in row):
                    continue      # a sheet without this direction (Sleep is drawn facing down only)
                keys, tick = [], 0
                for n, ticks in zip(shown, a["ticks"]):
                    if not keys or keys[-1][1] != n:
                        keys.append((tick, n))
                    tick += ticks
                target["motions"][at[v]] = {"length": length, "loop": loop, "tracks": [{"part": body, "image": keys}],
                                            "cues": sorted(c for c in a["cues"] if c[0] < length)}

    # colors: the keys in use, added after the sprite's own
    keys = np.unique(np.concatenate([k[o > 0] for placed in sheets.values() for _, _, _, k, o in placed] or [np.zeros(0, np.uint64)]))
    start = len(sprite.palettes[0]["colors"])
    noted["colors"], noted["colors_from"] = len(keys), start
    color = lambda k, shift: (int(k >> shift) & 255, int(k >> shift + 8) & 255, int(k >> shift + 16) & 255, int(k >> shift + 24) & 255)
    for n, palette in enumerate(sprite.palettes):
        palette["colors"] += [color(int(k), 32 if n == shiny["palette"] else 0) for k in keys]
    for at, placed in sheets.items():
        width, height, places = pack([(k.shape[1], k.shape[0]) for _, _, _, k, _ in placed])
        numbers, opacities = np.zeros((height, width), np.uint16), np.zeros((height, width), np.uint8)
        for (n, ox, oy, k, o), (x, y) in zip(placed, places):
            h, w = k.shape
            numbers[y:y + h, x:x + w] = np.where(o > 0, start + np.searchsorted(keys, k), 0)
            opacities[y:y + h, x:x + w] = o
            sprite.drawings[n]["places"][at] = (x, y, w, h, float(ox), float(oy))
        raw = np.zeros((height, width, 4), np.uint8)
        raw[..., 0], raw[..., 1], raw[..., 2], raw[..., 3] = numbers >> 8, numbers & 255, opacities, opacities
        sprite.views[at]["color"] = png_write(width, height, 4, 16, raw.tobytes())
    # a track shows a drawing only in the views that have a picture of it
    for a in sprite.animations:
        for at in sheets:
            m = a["motions"][at]
            for t in (m["tracks"] if m else []):
                t["image"] = [(tick, d if d is not None and sprite.drawings[d]["places"][at] else None) for tick, d in t["image"]]
    sprite.looks = [l for l in sprite.looks if l["replace"] or l["show"] or l["hide"] or l["palette"] is not None]
    # An upstream change alone does not establish that an earlier contribution is gone.
    rows = credits_of(sprite)
    wanted = {part for part, brought in (("portrait", portrait), ("map", animations)) if brought}
    noted["key"] = found.key
    noted["inputs"] = {part: details for part, details in found.inputs.items() if part in wanted}
    noted["credits"] = [r for r in found.credits if r["part"] in wanted]
    set_credits(sprite, rows + noted["credits"])
    noted["output_sha256"] = import_digest(sprite, source)
    sprite.set_extra(f"import/{source}.json", (json.dumps(noted, indent=1, ensure_ascii=False) + "\n").encode())
    return True


# ---------------------------------------------------------------------------------------------
# The library's side: which files a Pokémon has, and stubs.

def slug(name):
    return re.sub(r"[^a-z0-9]+", "-", name.lower().replace("é", "e").replace("♀", "-f").replace("♂", "-m").replace("'", "")).strip("-")


def plain(text):
    return re.sub(r"[^a-z0-9!?]", "", text.lower())


class Library:
    def __init__(self):
        self.sources = json.loads((ROOT / "sources" / "index.json").read_text())
        self.finished = json.loads((ROOT / "index.json").read_text())
        self.listed, self.added = {}, []      # added: the stubs' lines, for the sources' index
        for index in (self.sources, self.finished):
            for s in index["sprites"]:
                self.listed.setdefault(s["id"], s)
        self.by_number = {}
        for s in self.listed.values():
            if s["id"].startswith("gen") and s.get("group") not in ("Pokéstar Studios", "Eggs") and "number" in s:
                self.by_number.setdefault(s["number"], []).append(s)

    def entry(self, found):
        """The library's id for what a source found, if the library has that Pokémon."""
        named = [(s, re.match(r"(.+?)(?: \((.+)\))?$", s["name"]).group(2)) for s in self.by_number.get(found.number, [])]
        if found.form is None:
            base = sorted((s["id"] for s, form in named if form is None))
            return base[0] if base else None
        want = plain({"exclamation": "!", "question": "?"}.get(found.form.lower(), found.form))
        # the same name first ("Galar" is not "Galar Zen"), then one that starts as the other does ("Sand", "Sandy Cloak")
        forms = sorted((s["id"], plain(form)) for s, form in named if form)
        same = [i for i, have in forms if have == want]
        near = [i for i, have in forms if len(want) > 1 and len(have) > 1 and (have.startswith(want) or want.startswith(have))]
        return (same or near or [None])[0]

    def files(self, sprite_id):
        """Every file of a Pokémon: finished, as its game stores it, and waiting in batches. (path, finished)."""
        out = [(ROOT / f"{sprite_id}.spu", True), (ROOT / "sources" / f"{sprite_id}.spu", False)]
        out += [(p, True) for p in sorted((ROOT / "batches").glob(f"*/{sprite_id}.spu"))]
        return [(p, finished) for p, finished in out if p.is_file()]

    def stub(self, found):
        """The id a Pokémon the library does not have is filed under, and its line in the sources' index."""
        group = batch.generation(found.number)
        sprite_id = f"{group}/{found.number:04d}-{slug(found.name)}"
        if sprite_id not in self.listed:
            # a file name is one Pokémon's in the whole library, whatever its group: Smeargle finds old addresses by it
            if any(i.split("/")[1] == sprite_id.split("/")[1] for i in self.listed):
                raise SystemExit(f"{sprite_id}: another group already has a sprite with this file name")
            line = {"id": sprite_id, "name": found.name, "file": f"sources/{sprite_id}.spu", "number": found.number}
            self.added.append(line)
            self.listed[sprite_id] = line
        return sprite_id

    def save(self):
        """Add the stubs' lines to the sources' index, as it is now: several runs may be at work on
        different species at once."""
        import fcntl
        file = ROOT / "sources" / "index.json"
        with open(ROOT / "sources" / ".index.lock", "w") as lock:
            fcntl.flock(lock, fcntl.LOCK_EX)
            index = json.loads(file.read_text())
            mine = {line["id"]: line for line in self.added}
            index["sprites"] = [mine.pop(s["id"], s) for s in index["sprites"]] + list(mine.values())
            order = list(batch.GROUPS)
            index["sprites"].sort(key=lambda s: (order.index(s["id"].split("/")[0]), s.get("number", 10 ** 6), "(" in s["name"], s["id"]))
            file.write_text(json.dumps(index, indent=1, ensure_ascii=False) + "\n")
        (ROOT / "sources" / ".index.lock").unlink(missing_ok=True)


def store(sprite, path, operation, origin, review=None):
    """Bind the receipt to the actual bytes before replacing a library file."""
    import provenance
    provenance.record(path, sprite.encode(), operation=operation, origin=origin, by="tools/consolidate.py", review=review)
    sprite.write(path)


def consolidate(found, library, source, about, force=False, spu=None, review=None):
    """Put what a source found for one Pokémon into the library: into every file it has, or a stub.
    Says what it did: (id, "merged" | "stub" | "same" | "nothing", notes)."""
    if not found.portrait and not found.map:
        return None, "nothing", []
    sprite_id = library.entry(found)
    stub = sprite_id is None or not library.files(sprite_id)
    if stub:
        sprite_id = sprite_id or library.stub(found)
        target = ROOT / "sources" / f"{sprite_id}.spu"
        files = [(target, False)]
    else:
        files = library.files(sprite_id)
    did = "same"
    for path, _ in files:
        if path.is_file():
            sprite = Sprite.read(path)
        else:
            sprite = Sprite()
            sprite.name, sprite.schema = found.name, SCHEMA
        before = took(sprite, source)
        if (before and before.get("commit") == about.get("commit") and before.get("tool") == about.get("tool")
                and before.get("key", found.key) == found.key and not force):
            continue
        if merge(sprite, found, source, about, review):
            store(sprite, path, "import", f"{about['repository']}@{about['commit']}:{found.key}", review)
            did = "stub" if stub else "merged"
            if stub:
                thumb = ROOT / "sources" / "thumbs" / f"{sprite_id}.png"
                thumb.parent.mkdir(parents=True, exist_ok=True)
                if spu:
                    subprocess.run([spu, "render", str(path), str(thumb)], check=True, capture_output=True)
                    library.listed[sprite_id]["thumb"] = str(thumb.relative_to(ROOT))
    return sprite_id, did, found.note


# ---------------------------------------------------------------------------------------------
# PMD Sprite Collab.

PMD = "PMD Sprite Collab"
PMD_SITE = "https://sprites.pmdcollab.org/"
PMD_LICENCE = "CC BY-NC 4.0"
PMD_GAME = "Pokémon Mystery Dungeon"
PMD_TOOL = 3       # raised when what this tool brings from the same commit changes, so that a rerun redoes it
# The collab's animations the schema knows by another name; the rest keep their own, in the schema's spelling.
PMD_ANIMATIONS = {"Idle": "idle", "Walk": "walk", "Attack": "attack", "SpAttack": "special", "Hurt": "hit", "Faint": "faint",
                  "Sleep": "sleep", "Eat": "eat", "Hop": "hop", "Nod": "nod"}
PMD_NAMES = {"idle": "Idle", "walk": "Walk", "attack": "Attack", "special": "Special", "hit": "Hit", "faint": "Faint",
             "sleep": "Sleep", "eat": "Eat", "hop": "Hop", "nod": "Nod"}
PMD_LOOPS = {"idle": "whole", "walk": "whole", "sleep": "whole", "faint": "hold"}
PMD_LEFT_OUT = re.compile(r"altcolor|alternate|cutscene|beta|temp|starter", re.I)
PMD_SPELLED = {"Type_Null": "Type: Null", "Jangmo_o": "Jangmo-o", "Hakamo_o": "Hakamo-o", "Kommo_o": "Kommo-o", "Mr_Rime": "Mr. Rime",
               "Mr_Mime": "Mr. Mime", "Mime_Jr_": "Mime Jr.", "Sirfetch_d": "Sirfetch'd", "Farfetch_d": "Farfetch'd", "Ho_Oh": "Ho-Oh",
               "Porygon_Z": "Porygon-Z", "Wo_Chien": "Wo-Chien", "Chien_Pao": "Chien-Pao", "Ting_Lu": "Ting-Lu", "Chi_Yu": "Chi-Yu",
               "Nidoran_F": "Nidoran♀", "Nidoran_M": "Nidoran♂", "Flabebe": "Flabébé"}


def source_bytes(path, inputs=None):
    """Hash exactly what the decoder receives. Only relative paths travel with the sprite."""
    data = path.read_bytes()
    if inputs is not None:
        checkout, hashes = inputs
        hashes[path.relative_to(checkout).as_posix()] = sha256(data).hexdigest()
    return data


def rgba(path, inputs=None):
    return np.array(Image.open(BytesIO(source_bytes(path, inputs))).convert("RGBA"))


def coded(art):
    """A picture's colors as one number a pixel."""
    return art[..., 0].astype(np.int32) << 16 | art[..., 1].astype(np.int32) << 8 | art[..., 2]


def frame(shape):
    edge = np.zeros(shape, bool)
    edge[0] = edge[-1] = edge[:, 0] = edge[:, -1] = True
    return edge


def reached(can, seeds):
    """The pixels of `can` joined side to side, through `can`, to one of `seeds`."""
    out = can & seeds
    todo = list(zip(*np.nonzero(out)))
    while todo:
        a, b = todo.pop()
        for c, d in ((a + 1, b), (a - 1, b), (a, b + 1), (a, b - 1)):
            if 0 <= c < can.shape[0] and 0 <= d < can.shape[1] and can[c, d] and not out[c, d]:
                out[c, d] = True
                todo.append((c, d))
    return out


def pieces(there):
    """The pixels of a mask in pieces that touch, corners included: (piece number per pixel, from 1; the size of each)."""
    number, sizes = np.zeros(there.shape, int), []
    for y, x in zip(*np.nonzero(there)):
        if number[y, x]:
            continue
        sizes.append(0)
        number[y, x], todo = len(sizes), [(y, x)]
        while todo:
            a, b = todo.pop()
            sizes[-1] += 1
            for c in range(max(0, a - 1), min(there.shape[0], a + 2)):
                for d in range(max(0, b - 1), min(there.shape[1], b + 2)):
                    if there[c, d] and not number[c, d]:
                        number[c, d] = len(sizes)
                        todo.append((c, d))
    return number, sizes


def commonest(stack):
    """Per pixel of a stack of coded pictures: the commonest color, and how many have it."""
    flat = stack.reshape(len(stack), -1)
    color, count = np.empty(flat.shape[1], np.int32), np.empty(flat.shape[1], np.int32)
    for i in range(flat.shape[1]):
        values, counts = np.unique(flat[:, i], return_counts=True)
        color[i], count[i] = values[counts.argmax()], counts.max()
    return color.reshape(stack.shape[1:]), count.reshape(stack.shape[1:])


PMD_FACE = 40       # the side of a collab portrait


def pmd_backdrops(checkout):
    """The backdrops the collab's portraits are drawn on, learned from the portraits themselves. Two kinds:

    - pictures: an emotion has a backdrop of its own (and a few variants of it), the same picture
      behind every species, rays and marks included. Per emotion, the commonest color of each pixel
      over all its portraits is that picture; the portraits that agree with it are set aside, and
      the rest looked at again for the next variant. A pixel of a picture is known only where
      several portraits show it. (n, side, side), coded, -2 where not known.
    - columns: many backdrops are bands of color from top to bottom, the same in every column but
      for a two-pixel dither, with the bands' heights differing from portrait to portrait; a whole
      column of pixels that several species share is a column of such a backdrop. Per column
      parity, every such column as RGB: (n, side, 3)."""
    faces, emotions, species, seen = [], [], [], ({}, {})
    for file in sorted((checkout / "portrait").rglob("*.png")):
        if "^" in file.stem:
            continue
        art = rgba(file)
        if art.shape[:2] != (PMD_FACE, PMD_FACE) or art[..., 3].min() < 255:
            continue
        who = file.relative_to(checkout / "portrait").parts[0]
        faces.append(coded(art)), emotions.append(file.stem), species.append(who)
        columns = np.ascontiguousarray(art[..., :3].transpose(1, 0, 2))
        for x in range(len(columns)):
            seen[x % 2].setdefault(columns[x].tobytes(), set()).add(who)
    columns = [np.array([np.frombuffer(c, np.uint8).reshape(-1, 3) for c, who in found.items() if len(who) >= 2], np.int16)
               .reshape(-1, PMD_FACE, 3) for found in seen]
    faces, emotions, species, pictures = np.array(faces), np.array(emotions), np.array(species), []
    for emotion in sorted(set(emotions)):
        left = np.nonzero(emotions == emotion)[0]
        for _ in range(12):
            if len(left) < 3:
                break
            color, _ = commonest(faces[left])
            good = left[(faces[left] == color).sum((1, 2)) >= 150]
            if len(set(species[good])) < 3:
                break
            color, count = commonest(faces[good])
            agree = ((faces[left] == color) & (count >= 3)).sum((1, 2)) >= 150
            if len(set(species[left[agree]])) < 3:
                break
            color, count = commonest(faces[left[agree]])
            pictures.append(np.where(count >= max(3, agree.sum() // 200), color, -2))
            left = left[~agree]
    return {"pictures": np.array(pictures, np.int32).reshape(-1, PMD_FACE, PMD_FACE), "columns": columns}


def pmd_backdrop(art, backdrops, near=12):
    """Which pixels of a collab portrait could be its backdrop, going by their color and place
    alone: a mask (pmd_portraits decides which of them are). All False when the backdrop is not one
    the collab's portraits share. A pixel could be backdrop when it is exactly

    - what the backdrop picture that fits the portrait best has at that very place, or
    - a color the portrait's own backdrop has in that row. For this the known column of bands that
      fits best is found, allowing for a shade's difference (many portraits carry the same bands a
      few levels off); what of it the frame's edge reaches is backdrop for sure, and its two
      commonest colors in a row (a band, or two bands dithered) are that row's.

    Never a color near those: a pale face a shade off the backdrop stays."""
    code, edge, can = coded(art), frame(art.shape[:2]), np.zeros(art.shape[:2], bool)
    if art.shape[:2] != (PMD_FACE, PMD_FACE):
        return can
    pictures = backdrops["pictures"]
    if len(pictures):
        same = pictures == code[None]
        picture = same[same.sum((1, 2)).argmax()]
        if reached(picture, edge).sum() >= 16:
            can |= picture
    rgb, fit = art[..., :3].astype(np.int16), np.zeros_like(can)
    for parity in (0, 1):
        known = backdrops["columns"][parity]
        if not len(known):
            return can
        columns = rgb[:, parity::2]
        first = (np.abs(known[:, :, None, :] - columns[None][:, :, [0, 1, -2, -1]]).max(-1) <= near).sum((1, 2))
        fits = np.abs(known[np.argsort(first)[-24:]][:, :, None, :] - columns[None]).max(-1) <= near
        best = fits[fits.sum((1, 2)).argmax()]
        if best.sum() < PMD_FACE:
            return can
        fit[:, parity::2] = best
    sure = reached(fit, edge)
    for y in range(PMD_FACE):
        values, counts = np.unique(code[y][sure[y]], return_counts=True)
        colors = [values[k] for k in np.argsort(-counts)[:2] if counts[k] >= 2]
        if colors:
            can[y] |= np.isin(code[y], colors)
    return can


def pmd_portraits(plain, shiny, backdrops, inputs=None):
    """({emotion: picture}, the same of the shiny folder, the emotions whose backdrop was kept, as
    (emotion, "plain" or "shiny")) of a collab portrait folder and its shiny one (their own files,
    not their forms'): the Pokémon alone, the backdrop it is drawn on taken out. A pixel is
    backdrop only when all of these hold; when in doubt it stays:

    - it could be, by its color and place (pmd_backdrop), and the shiny portrait does not say
      otherwise: the shiny is the same drawing in other colors on the same backdrop, so where its
      pixel could not be backdrop and is of quite another color than the plain one, it is the Pokémon;
    - the Pokémon does not have that very color at that very place in the folder's other emotions
      (in two of them, where it is not their backdrop): each emotion has a backdrop of its own, the
      Pokémon is the same in all;
    - it is not well inside where the Pokémon is in most of the folder's other emotions;
    - it is joined, side to side through such pixels, to the frame's edge: never an island inside
      the Pokémon, never across its outline.

    Then what such a backdrop leaves beside it is taken too (see below), by stricter leave of the Pokémon's colors."""
    def read(folder):
        return {file.stem: rgba(file, inputs) for file in sorted(folder.glob("*.png")) if "^" not in file.stem}

    arts = {"plain": read(plain), "shiny": read(shiny)}
    could = {which: {e: pmd_backdrop(art, backdrops) for e, art in of.items()} for which, of in arts.items()}
    codes = {which: {e: coded(art) for e, art in of.items()} for which, of in arts.items()}
    masks, same, never, cans, firm, usual, kept = {}, {}, {}, {}, {}, {}, []
    for which, other in (("plain", "shiny"), ("shiny", "plain")):
        for e, art in arts[which].items():
            if (e, other) in masks and masks[e, other].shape == art.shape[:2]:
                same[e, which] = (e, other)
                continue
            can, no = could[which][e], np.zeros(art.shape[:2], bool)
            twin = could[other].get(e)
            if twin is not None and twin.shape == can.shape and twin.any():
                # a shade's difference is the same backdrop a few levels off; more, where the twin's is not backdrop, is the Pokémon
                no |= (np.abs(art[..., :3].astype(np.int16) - arts[other][e][..., :3]).max(-1) > 40) & ~twin
                if not can.any():
                    can = twin
            for side in (which, other):
                if e not in codes[side] or codes[side][e].shape != can.shape:
                    continue
                others = [o for o in codes[side] if o != e and codes[side][o].shape == can.shape]
                if others:
                    worn = sum(((codes[side][o] == codes[side][e]) & ~could[side][o]).astype(int) for o in others)
                    no |= worn >= min(2, len(others))
            masks[e, which], never[e, which], cans[e, which] = reached(can & ~no, frame(can.shape)), no, can
    # Where the Pokémon is in most of the other emotions, well inside its edge, it is in this one
    # too, whatever its colors here (an emotion may draw it paler all over, in the backdrop's colors).
    for (e, which), mask in list(masks.items()):
        others = [m for (o, w), m in masks.items() if w == which and o != e and m.shape == mask.shape and m.any()]
        if len(others) < 3:
            continue
        deep = usual[e, which] = sum((~m).astype(int) for m in others) * 4 >= len(others) * 3
        for _ in range(3):
            inner = deep.copy()
            inner[1:] &= deep[:-1]
            inner[:-1] &= deep[1:]
            inner[:, 1:] &= deep[:, :-1]
            inner[:, :-1] &= deep[:, 1:]
            deep = inner
        if (mask & deep).any():
            never[e, which] = never[e, which] | deep
            firm[e, which] = reached(cans[e, which] & ~never[e, which], frame(mask.shape))
    masks.update(firm)
    # What is left of the backdrop beside what went: the dither where two bands meet, a speck, a
    # band a shade off. A pixel of a color that went within two rows of it goes too, unless it is
    # where the Pokémon usually is and the Pokémon wears that color: it is among what stayed in half
    # of the folder's other emotions, whose backdrops are other ones. A folder with too few
    # emotions to tell is left as it is.
    stayed = {key: set(np.unique(codes[key[1]][key[0]][~mask]).tolist()) for key, mask in masks.items()}
    for (e, which), mask in list(masks.items()):
        others = [stayed[o, w] for o, w in masks if w == which and o != e]
        if len(others) < 3 or (e, which) not in usual:
            continue
        first = mask
        code = codes[which][e]
        worn = [c for c in stayed[e, which] if sum(c in o for o in others) * 2 >= len(others)]
        no = never[e, which] | np.isin(code, worn) & usual.get((e, which), True)
        # a band of a shade no known backdrop has: a run of six or more from the frame's side, of one
        # color or two dithered, none of them the Pokémon's, outside where the Pokémon usually is
        free = ~np.isin(code, worn) & ~usual[e, which] & ~never[e, which]
        # ... or of a color the Pokémon has too, when the band lies against backdrop that went (a
        # limb reaching the frame's side is closed off from the backdrop by its outline)
        open_ = ~usual[e, which] & ~never[e, which]
        while True:
            near, band = np.zeros_like(mask), np.zeros_like(mask)
            for y in range(len(mask)):
                rows = slice(max(0, y - 2), y + 3)
                near[y] = np.isin(code[y], np.unique(code[rows][mask[rows]])) & ~no[y]
                for xs in (list(range(len(mask))), list(range(len(mask) - 1, -1, -1))):
                    while xs and mask[y, xs[0]]:
                        xs.pop(0)
                    for where, into in ((free, band), (open_, near)):
                        run = 0
                        while run < len(xs) and where[y, xs[run]] and not mask[y, xs[run]] and (run < 2 or code[y, xs[run]] == code[y, xs[run - 2]]):
                            run += 1
                        if run >= 6:
                            into[y, xs[:run]] = True
            more = reached(near | band | mask, mask | band & frame(mask.shape))
            if more.sum() == mask.sum():
                break
            mask = more
        # a backdrop no other portrait has is taken only whole: if bands were all that told it, and
        # much that is neither the Pokémon's place nor its colors still reaches the frame, it stays
        if not first.any() and mask.any():
            rest = reached(free & ~mask, frame(mask.shape))
            if rest.sum() * 2 > mask.sum():
                mask = first
        masks[e, which] = mask
    # A cut that leaves the Pokémon in pieces took some of it (a pale Pokémon with no dark outline,
    # in the backdrop's own colors): what stayed is in a dozen pieces or more, and a third of it is
    # of colors that went. Such a portrait stays whole, and so does the whole folder when half of it is so.
    # Otherwise the specks that stayed apart, of colors that went, go too.
    broken = set()
    for key, mask in masks.items():
        if not mask.any():
            continue
        apart, sizes = pieces(~mask)
        gone = np.unique(codes[key[1]][key[0]][mask])
        if len(sizes) >= 12 and np.isin(codes[key[1]][key[0]][~mask], gone).mean() > 0.3:
            broken.add(key)
            continue
        for n, size in enumerate(sizes, 1):
            if size <= 4 and n != int(np.argmax(sizes)) + 1 and np.isin(codes[key[1]][key[0]][apart == n], gone).all():
                mask = mask | (apart == n)
        masks[key] = mask
    for which in ("plain", "shiny"):
        cut = [key for key, mask in masks.items() if key[1] == which and mask.any()]
        if sum(key in broken for key in cut) * 2 >= max(len(cut), 1):
            broken.update(cut)
    for key in broken:
        masks[key] = np.zeros_like(masks[key])
    for key, twin in same.items():
        masks[key] = masks[twin]
    for (e, which), mask in masks.items():
        if mask.any():
            arts[which][e][mask] = 0
        else:
            kept.append((e, which))
    return arts["plain"], arts["shiny"], kept


def shade(text):
    return np.array([int(text[i:i + 2], 16) for i in (0, 2, 4)], np.uint8)


def pmd_bulbasaur(plain, shiny):
    """Bulbasaur's map frame in the colors of its battle sprite (Black 2 & White 2: a teal body, a
    green bulb), plain and shiny. The collab's is one pale green all over, body and bulb sharing
    their colors, so the bulb is told from the body by where it is: around its dark green, which
    only the bulb has (a pixel with dark green close by on three sides, and the mid green touching that)."""
    solid = plain[..., 3] > 0
    of = lambda color: (plain[..., :3] == shade(color)).all(-1) & solid
    dark, sides = of("278700"), np.zeros(plain.shape[:2], int)
    for dy, dx in ((0, 1), (0, -1), (1, 0), (-1, 0)):
        near = np.zeros_like(dark)
        for k in range(1, 8):
            moved = np.zeros_like(dark)
            moved[max(0, -dy * k):dark.shape[0] + min(0, -dy * k), max(0, -dx * k):dark.shape[1] + min(0, -dx * k)] = \
                dark[max(0, dy * k):dark.shape[0] + min(0, dy * k), max(0, dx * k):dark.shape[1] + min(0, dx * k)]
            near |= moved
        sides += near
    bulb = dark | (sides >= 3)
    for _ in range(2):
        beside = np.zeros_like(bulb)
        beside[1:] |= bulb[:-1]
        beside[:-1] |= bulb[1:]
        beside[:, 1:] |= bulb[:, :-1]
        beside[:, :-1] |= bulb[:, 1:]
        bulb |= beside & of("5fb727")
    bulb &= ~of("000000")
    body = {"d7efa7": ("63d6b5", "9cd64a"), "9fcf6f": ("3a9494", "73a531"), "5fb727": ("317373", "528429"), "278700": ("194a4a", "316321")}
    leaf = {"d7efa7": ("bdff73", "63de3a"), "9fcf6f": ("bdff73", "63de3a"), "5fb727": ("a5d642", "29ad10"), "278700": ("73ad31", "008421")}
    both = {"000000": ("101010", "101010"), "9f0000": ("ad0031", "bd2921"), "ff875f": ("ff6b63", "ff6b63"), "d73f00": ("ef213a", "de4a42")}
    out, other = plain.copy(), shiny.copy() if shiny is not None else None
    for where, colors in ((bulb, leaf), (~bulb, body), (solid, both)):
        for color, (a, b) in colors.items():
            there = of(color) & where
            out[there, :3] = shade(a)
            if other is not None:
                other[there & (other[..., 3] > 0), :3] = shade(b)
    return out, other


def pmd_bulbasaur_portrait(plain, shiny, guide):
    """Bulbasaur's portrait in the colors of its battle sprite (Black 2 & White 2: a teal body, a
    lime bulb), plain and shiny. The collab's portraits are one green all over, plain and shiny; its
    Altcolor form is the same drawing with a teal body and a green bulb (`guide`), so the guide's
    pixel says which a pixel is. Each
    green keeps its place from light to dark, set on the battle sprite's shades for its region;
    the outline, eyes, mouth and highlights stay as they are."""
    if guide is None or guide.shape != plain.shape:
        return plain, shiny
    rgb, twin = plain[..., :3].astype(float) / 255, guide[..., :3].astype(float) / 255
    solid = plain[..., 3] > 0

    def hue_sat(c):
        mx, mn = c.max(-1), c.min(-1)
        d = np.where(mx > mn, mx - mn, 1)
        r, g, b = c[..., 0], c[..., 1], c[..., 2]
        h = np.where(mx == r, (g - b) / d % 6, np.where(mx == g, (b - r) / d + 2, (r - g) / d + 4)) * 60
        return np.where(mx > mn, h, -1), np.where(mx > 0, (mx - mn) / np.maximum(mx, 1e-9), 0)

    h, s = hue_sat(rgb)
    th, _ = hue_sat(twin)
    green = solid & (h >= 75) & (h <= 135) & (s > 0.12)
    bulb = green & (th >= 75) & (th <= 140)
    body = green & ~bulb
    light = rgb @ np.array([0.299, 0.587, 0.114])
    ramps = {  # dark to light: (plain, shiny), the battle sprite's shades
        "body": (["194a4a", "317373", "3a9494", "63d6b5", "84efc5"], ["316321", "528429", "73a531", "9cd64a", "bde77b"]),
        "bulb": (["526329", "73ad31", "a5d642", "bdff73", "deffad"], ["005a10", "008421", "29ad10", "63de3a", "9cef7b"]),
    }
    out, other = plain.copy(), shiny.copy() if shiny is not None else None
    for name, where in (("body", body), ("bulb", bulb)):
        if not where.any():
            continue
        # the same range for every emotion, so that no face comes out lighter or darker than the rest
        lo, hi = shade("4f674f") @ np.array([0.299, 0.587, 0.114]) / 255, shade("d7ffbf") @ np.array([0.299, 0.587, 0.114]) / 255
        for stops, target in zip(ramps[name], (out, other)):
            if target is None:
                continue
            stops = np.array([shade(c) for c in stops], float)
            at = np.clip(light[where] - lo, 0, None) / (hi - lo) * (len(stops) - 1)
            at = np.clip(at, 0, len(stops) - 1)
            i = np.clip(np.floor(at).astype(int), 0, len(stops) - 2)
            f = (at - i)[:, None]
            # whole steps only, so the shades stay a few clean colors as pixel art has
            f = np.round(f * 2) / 2
            target[where, :3] = np.round(stops[i] * (1 - f) + stops[i + 1] * f).astype(np.uint8)
    return out, other


# The collab's sprites that are recolored as they are brought, so that a rerun brings them the same:
# "species/form": {part: how a picture (plain, shiny) is recolored}, and the note of the credit
# (a portrait's is also given the same emotion of the form named here, as its guide)
PMD_RECOLORED = {"0001/0000": ({"map": pmd_bulbasaur, "portrait": pmd_bulbasaur_portrait, "guide": "0001"}, "recolored to match the battle sprite")}


def pmd_sheets(folder, inputs=None):
    """A collab sprite folder's animations, by name: {"ticks", "hit", "rush", "back", "rows": [[(frame, x, y)]]}:
    a row per direction, a frame as its cell of the sheet and where the middle of its shadow is in it."""
    file = folder / "AnimData.xml"
    if not file.is_file():
        return {}
    listed = {}
    for a in xml.etree.ElementTree.fromstring(source_bytes(file, inputs)).iter("Anim"):
        listed[a.findtext("Name")] = a
    out = {}
    for name, a in listed.items():
        seen = set()
        while a is not None and a.findtext("CopyOf") and a.findtext("CopyOf") not in seen:
            seen.add(a.findtext("CopyOf"))
            a = listed.get(a.findtext("CopyOf"))
        if a is None or a.findtext("FrameWidth") is None:
            continue
        of = a.findtext("Name")
        if of in out and of != name:
            out[name] = {**out[of], "copy": True}
            continue
        sheet, shadow = folder / f"{of}-Anim.png", folder / f"{of}-Shadow.png"
        if not sheet.is_file():
            continue
        w, h = int(a.findtext("FrameWidth")), int(a.findtext("FrameHeight"))
        ticks = [max(1, int(d.text)) for d in a.find("Durations")]
        art = rgba(sheet, inputs)
        marks = rgba(shadow, inputs) if shadow.is_file() else None
        if art.shape[1] < w * len(ticks) or art.shape[0] < h or (marks is not None and marks.shape != art.shape):
            continue
        rows = []
        for r in range(min(8, art.shape[0] // h)):
            row = []
            for f in range(len(ticks)):
                cell = art[r * h:(r + 1) * h, f * w:(f + 1) * w]
                x, y = w // 2, h // 2
                if marks is not None:
                    mark = marks[r * h:(r + 1) * h, f * w:(f + 1) * w]
                    ys, xs = np.nonzero((mark[..., :3] == 255).all(-1) & (mark[..., 3] > 0))
                    if len(xs):
                        x, y = int(xs.mean().round()), int(ys.mean().round())
                row.append((cell, x, y))
            rows.append(row)
        tick_at = lambda frame: sum(ticks[:int(frame)]) if frame is not None and int(frame) < len(ticks) else None
        out[name] = {"ticks": ticks, "rows": rows, "copy": of != name, "sheet": of, "hit": tick_at(a.findtext("HitFrame")),
                     "rush": tick_at(a.findtext("RushFrame")), "back": tick_at(a.findtext("ReturnFrame"))}
    return out


def paired(plain, shiny):
    """Plain frames with their shiny ones, where the shiny sheet is cut the same way."""
    if shiny is None or shiny["ticks"] != plain["ticks"] or len(shiny["rows"]) != len(plain["rows"]):
        return [[(cell, None, x, y) for cell, x, y in row] for row in plain["rows"]], shiny is None
    return [[(cell, other if other.shape == cell.shape else None, x, y) for (cell, x, y), (other, _, _) in zip(row, shiny_row)]
            for row, shiny_row in zip(plain["rows"], shiny["rows"])], True


def pmd_found(checkout, tracker, names, dex, form_key, backdrops, parts=("portrait", "map"), every=False):
    """What the collab has for one form of one species (form "0000" is the species itself): the parts
    asked for, and of the map animations the ones the schema names, or every one."""
    species, form = tracker[dex], tracker[dex]["subgroups"][form_key]
    title = PMD_SPELLED.get(species["name"], species["name"].replace("_", " ").strip())
    label = form["name"].replace("_", " ").strip()
    found = Found(f"{dex}/{form_key}", int(dex), label or None, f"{title} ({label})" if label else title)
    found.inputs = {p: {"files_sha256": {}, "variants": [], "names": {}} for p in parts}

    def inputs(part):
        return checkout, found.inputs[part]["files_sha256"]

    def folder(kind, shiny, gender):
        path = [dex, form_key, shiny, gender]
        while path and path[-1] == "0000":
            path.pop()
        return checkout / kind / "/".join(path)

    def node(shiny, gender):
        at = form["subgroups"].get(shiny)
        return at["subgroups"].get(gender) if at and gender != "0000" else at

    genders = {g: (form["subgroups"].get("0000") or {"subgroups": {}})["subgroups"][g]["name"]
               for g in (form["subgroups"].get("0000") or {"subgroups": {}})["subgroups"]}
    female = next((g for g, name in genders.items() if name == "Female"), None)
    male = next((g for g, name in genders.items() if name == "Male"), None)

    def credit(part, kind, shiny, gender, note):
        # the species' own entry speaks for its plain form; a form's, for the form
        at = node(shiny, gender) if (shiny, gender) != ("0000", "0000") else species if form_key == "0000" else form
        given = (at or {}).get(f"{kind}_credit") or {}
        directory = folder(kind, shiny, gender)
        # The tracker lists the present authors. The credit log can also name earlier
        # contributors, their roles and the specific motions or expressions they made.
        variant = {"path": directory.relative_to(checkout).as_posix(), "shiny": shiny != "0000",
                   "gender": genders.get(gender, gender), "tracker_credit": given}
        log = directory / "credits.txt"
        if log.is_file():
            variant["credit_log"] = source_bytes(log, inputs(part)).decode("utf-8").splitlines()
        found.inputs[part]["variants"].append(variant)
        start = len(found.credits)
        for who in [given.get("primary")] + list(given.get("secondary") or []):
            if not who:
                continue
            if who == "CHUNSOFT":
                found.credits.append({"part": part, "role": "source", "name": PMD_GAME, "source": PMD,
                                      "note": "Drawn by Chunsoft for the games."})
                continue
            name, contact = names.get(who, ("", ""))
            number = re.sub(r"\D", "", who)
            found.credits.append({"part": part, "role": "author", "name": name or (f"Discord user {number}" if number else who),
                                  "contact": contact if contact and not contact.startswith("<@") else f"discord:{number}" if number else "",
                                  "source": PMD, "licence": PMD_LICENCE, "note": note})
        variant["credits"] = [row["name"] for row in found.credits[start:]]

    def remark(part, row_note):
        for row in found.credits:
            if row["part"] == part and row["role"] == "author":
                row["note"] = row_note(row.get("note", ""))

    # ---- portrait
    faces, kept = {}, {}
    for g in ({"0000", male, female} - {None} if "portrait" in parts else ()):
        *faces[g], kept[g] = pmd_portraits(folder("portrait", "0000", g), folder("portrait", "0001", g), backdrops,
                                          inputs("portrait"))
    faces.setdefault("0000", ({}, {}))
    first = "0000" if "Normal" in faces["0000"][0] else male if male and "Normal" in faces[male][0] else female if female and "Normal" in faces[female][0] else None
    if first and "portrait" in parts:
        own, shiny = faces[first]
        recolors, recolored = PMD_RECOLORED.get(f"{dex}/{form_key}", ({}, None))
        if recolors.get("portrait"):
            for emotion in own:
                guide = checkout / "portrait" / dex / recolors["guide"] / f"{emotion}.png"
                guide = rgba(guide, inputs("portrait")) if guide.is_file() else None
                own[emotion], twin = recolors["portrait"](own[emotion], shiny.get(emotion), guide)
                if twin is not None:
                    shiny[emotion] = twin
        size = own["Normal"].shape
        picture = lambda emotion, a, b: (a[emotion], b[emotion] if emotion in b and b[emotion].shape == size else None, size[1] // 2, size[0])
        looks = {}
        found.inputs["portrait"]["names"]["portrait"] = "Normal"
        for emotion in own:
            if emotion != "Normal" and own[emotion].shape == size:
                look_id = re.sub(r"(?<=[a-z])(?=\d)", "-", emotion.lower())
                found.inputs["portrait"]["names"][f"portrait-{look_id}"] = emotion
                looks[look_id] = (re.sub(r"(\d+)$", r" \1", emotion).replace("-E", "-e"), picture(emotion, own, shiny))
        other = female if female and female != first and "Normal" in faces[female][0] and faces[female][0]["Normal"].shape == size else None
        found.portrait = {"plain": picture("Normal", own, shiny), "looks": looks,
                          "female": picture("Normal", *faces[other]) if other else None}
        found.credits.append({"part": "portrait", "role": "source", "name": PMD, "url": f"{PMD_SITE}#/{dex}", "licence": PMD_LICENCE})
        credit("portrait", "portrait", "0000", first, "")
        credit("portrait", "portrait", "0001", first, "The shiny colors.")
        if recolors.get("portrait"):
            found.credits.append({"part": "portrait", "role": "author", "name": PROF, "note": recolored})
        if other:
            found.inputs["portrait"]["names"]["portrait-female"] = "Normal"
            credit("portrait", "portrait", "0000", other, "The female.")
            credit("portrait", "portrait", "0001", other, "The female's shiny colors.")
            if len(faces[other][0]) > 1:
                found.note.append("The female has emotions of her own, which were not brought: a look's replacements do not chain.")
        still = [f"{e} ({which})" if which == "shiny" else e for g in (first, other) if g for e, which in sorted(kept[g])]
        if still:
            found.note.append(f"The backdrop of these portraits is not one the collab's portraits share, and was kept: {', '.join(still)}.")
        if "Normal" not in shiny and shiny:
            found.note.append("The shiny portrait has no plain face, so the shiny portrait shows the plain colors.")

    # ---- map
    sheets = {g: (pmd_sheets(folder("sprite", "0000", g), inputs("map")),
                  pmd_sheets(folder("sprite", "0001", g), inputs("map"))) if "map" in parts else ({}, {})
              for g in {"0000", male, female} - {None}}
    first = "0000" if sheets["0000"][0] else male if male and sheets[male][0] else female if female and sheets[female][0] else None
    if first:
        own, shiny = sheets[first]
        other = female if female and female != first and sheets[female][0] else None
        animations, unpaired, unmatched = [], [], []
        recolors, recolored = PMD_RECOLORED.get(f"{dex}/{form_key}", ({}, None))
        recolor = recolors.get("map")
        repaint = lambda rows: [[(*recolor(cell, twin), x, y) for cell, twin, x, y in row] for row in rows] if recolor else rows
        for name, sheet in own.items():
            # the schema's id, or the collab's name in the schema's spelling: MultiScratch is multi-scratch, Special0 special-0
            anim_id = PMD_ANIMATIONS.get(name) or re.sub(r"(?<=[a-z])(?=[A-Z0-9])", "-", name).lower()
            if name not in PMD_ANIMATIONS and (not every or anim_id in PMD_NAMES):
                continue
            origin = {"action": name, "sheet": sheet["sheet"]}
            found.inputs["map"]["names"][anim_id] = origin
            rows, was_paired = paired(sheet, shiny.get(name))
            if name in shiny and was_paired:
                origin["shiny_sheet"] = shiny[name]["sheet"]
            rows = repaint(rows)
            if not was_paired:
                unpaired.append(name)
            views = [v for v, _ in MAP_VIEWS][:len(rows)]
            frames = [{v: rows[r][f] for r, v in enumerate(views)} for f in range(len(sheet["ticks"]))]
            hers = None
            if other:
                theirs = sheets[other][0].get(name)
                if theirs and theirs["ticks"] == sheet["ticks"] and len(theirs["rows"]) == len(rows):
                    twin = sheets[other][1].get(name)
                    her_rows, her_paired = paired(theirs, twin)
                    her_rows = repaint(her_rows)
                    origin["female_sheet"] = theirs["sheet"]
                    if twin and her_paired:
                        origin["female_shiny_sheet"] = twin["sheet"]
                    hers = [{v: her_rows[r][f] for r, v in enumerate(views)} for f in range(len(sheet["ticks"]))]
                elif theirs:
                    unmatched.append(name)
            cues = []
            if anim_id == "attack":
                cues = [(sheet["rush"], "rush"), (sheet["hit"], "strike"), (sheet["back"], "return")]
            elif anim_id in ("special", "shoot"):
                cues = [(sheet["hit"], "release")]
            animations.append({"id": anim_id, "name": PMD_NAMES.get(anim_id) or re.sub(r"(?<=[a-z])(?=[A-Z0-9])", " ", name),
                               "loop": PMD_LOOPS.get(anim_id), "cues": [c for c in cues if c[0] is not None],
                               "ticks": sheet["ticks"], "frames": frames, "female": hers})
        # the schema's first: Idle is the base
        animations.sort(key=lambda a: (list(PMD_NAMES).index(a["id"]) if a["id"] in PMD_NAMES else 99))
        if animations:
            found.map = animations
            found.credits.append({"part": "map", "role": "source", "name": PMD, "url": f"{PMD_SITE}#/{dex}", "licence": PMD_LICENCE})
            credit("map", "sprite", "0000", first, "")
            credit("map", "sprite", "0001", first, "The shiny colors.")
            if other:
                credit("map", "sprite", "0000", other, "The female.")
                credit("map", "sprite", "0001", other, "The female's shiny colors.")
            if recolor:
                found.credits.append({"part": "map", "role": "author", "name": PROF, "note": recolored})
            if shiny and unpaired:
                found.note.append("The shiny sheets of these animations are cut differently from the plain ones, "
                                  f"so they show the plain colors: {', '.join(unpaired)}.")
            if unmatched:
                found.note.append(f"The female's sheets of these animations are timed differently, and were not brought: {', '.join(unmatched)}.")
    return found


def pmd_forms(tracker, wanted):
    """The species and forms to bring: (dex, form key), the species itself first."""
    for dex in sorted(tracker):
        if not dex.isdigit() or not 1 <= int(dex) <= 1025 or (wanted and int(dex) not in wanted):
            continue
        for key, form in sorted(tracker[dex]["subgroups"].items()):
            if key != "0000" and (not form["canon"] or PMD_LEFT_OUT.search(form["name"])):
                continue
            yield dex, key


def revision(checkout, supplied):
    """The revision in the import record must name the files we are reading."""
    if (checkout / ".git").exists():
        def git(*args):
            return subprocess.check_output(["git", "-C", str(checkout), *args], text=True).strip()
        commit = git("rev-parse", "HEAD")
        if supplied and supplied != commit:
            raise SystemExit("--commit does not match the checkout's HEAD")
        if git("status", "--porcelain", "--untracked-files=normal", "--", "sprite", "portrait", "tracker.json", "credit_names.txt"):
            raise SystemExit("PMD source files differ from HEAD. Use a clean SpriteCollab checkout.")
    else:
        commit = supplied
    if not re.fullmatch(r"[0-9a-f]{40}(?:[0-9a-f]{24})?", commit or ""):
        raise SystemExit("Provide the full source revision with --commit for an archive without Git history.")
    return commit


def pmd_collab(args):
    checkout = Path(args.checkout).expanduser().resolve()
    commit = revision(checkout, args.commit)
    metadata = {}
    tracker = json.loads(source_bytes(checkout / "tracker.json", (checkout, metadata)))
    names = {}
    for line in source_bytes(checkout / "credit_names.txt", (checkout, metadata)).decode("utf-8").splitlines()[1:]:
        cells = (line.split("\t") + ["", "", ""])[:3]
        names[cells[1]] = (cells[0].strip(), cells[2].strip())
    parts = tuple(p for p in ("portrait", "map") if p in (args.parts or "portrait,map").split(","))
    about = {"source": PMD, "repository": "https://github.com/PMDCollab/SpriteCollab", "commit": commit,
             "metadata_sha256": metadata, "revision_from": "git" if (checkout / ".git").exists() else "supplied",
             "licence": PMD_LICENCE, "tool": [PMD_TOOL, *parts, "the schema's animations" if args.named_only else "every animation"]}
    wanted = set()
    for span in (args.dex or "").split(","):
        if span:
            a, _, b = span.partition("-")
            wanted |= set(range(int(a), int(b or a) + 1))
    spu = batch.spu_command(args.spu)
    library = Library()
    backdrops = None
    if "portrait" in parts:
        # learned from every portrait of the checkout, which takes minutes: kept for the next run on the same commit
        import pickle, tempfile
        learned = Path(tempfile.gettempdir()) / f"pmd-backdrops-{commit}-{PMD_TOOL}.pickle"
        if learned.is_file():
            backdrops = pickle.loads(learned.read_bytes())
        else:
            backdrops = pmd_backdrops(checkout)
            learned.write_bytes(pickle.dumps(backdrops))
    counted, notes = {}, []
    for dex, key in pmd_forms(tracker, wanted):
        found = pmd_found(checkout, tracker, names, dex, key, backdrops, parts, not args.named_only)
        sprite_id, did, said = consolidate(found, library, "pmd-collab", about, args.force, spu, args.review)
        counted[did] = counted.get(did, 0) + 1
        if did != "nothing":
            has = "+".join(p for p, there in (("portrait", found.portrait), ("map", found.map)) if there)
            print(f"{did:7} {sprite_id:44} {has}", flush=True)
            notes += [f"{sprite_id}: {n}" for n in said]
    library.save()
    print("\n".join(notes))
    print(", ".join(f"{n} {did}" for did, n in sorted(counted.items())))
    print("Now run tools/batch.py gaps: it checks every sprite again and rewrites the indexes.")


def credits(args):
    """Give every sprite of the library the credits for what it already holds."""
    library, done = Library(), 0
    for sprite_id in sorted(library.listed):
        for path, finished in library.files(sprite_id):
            sprite = Sprite.read(path)
            before = sprite.extra("credits.json")
            origin = ROOT / "sources" / f"{sprite_id}.spu"
            own_credits(sprite, sprite_id.split("/")[0], finished, Sprite.read(origin) if finished and origin.is_file() else None)
            if sprite.extra("credits.json") != before:
                store(sprite, path, "credits", "Legacy credit rules for the library's original imports")
                done += 1
    print(f"{done} files given their credits")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--spu", help="path to the spu command")
    commands = parser.add_subparsers(dest="command", required=True)
    pmd = commands.add_parser("pmd-collab", help="portraits and map sprites from the PMD Sprite Collab")
    pmd.add_argument("checkout", help="a checkout of https://github.com/PMDCollab/SpriteCollab")
    pmd.add_argument("--dex", help="only these species: 1-151, or 25,133")
    pmd.add_argument("--parts", help="only these parts: portrait, map (both when left out)")
    pmd.add_argument("--named-only", action="store_true",
                     help="leave out the animations the schema does not name (rotate, pose, tumble: some 25 a Pokémon)")
    pmd.add_argument("--commit", help="the commit the checkout is at, when it is not a git checkout")
    pmd.add_argument("--force", action="store_true", help="redo the files that already hold this commit's parts")
    pmd.add_argument("--review", help="why it is appropriate to replace earlier imported parts after inspecting them")
    pmd.set_defaults(act=pmd_collab)
    crediting = commands.add_parser("credits", help="give every sprite already here the credits for what it holds")
    crediting.set_defaults(act=credits)
    args = parser.parse_args()
    args.act(args)


if __name__ == "__main__":
    main()
