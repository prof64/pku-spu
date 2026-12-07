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

Running it again is safe: a file already holding the parts of the same commit is skipped
(`--force` redoes it). Afterwards run `tools/batch.py gaps`, which checks every sprite and
rewrites the indexes (it shelves new groups too).

Needs Pillow and numpy, and the `spu` command for the stubs' thumbnails (--spu, or $SPU).

Adding a source: write a reader that yields `Found` (below) for each Pokémon, and a command for
it in `main`. `merge` and `consolidate` do the rest, the stub rule included.

## PMD Sprite Collab (sprites.pmdcollab.org)

Portraits (40 × 40, one per emotion) and the walking sprites of Pokémon Mystery Dungeon, which
is what the library's schema asks of `portrait` and the `map-` views. As they are brought in:

- **Portrait**: the Pokémon alone, on nothing: the backdrop the collab draws behind it is taken
  out (`pmd_backdrop` says how it is told from the Pokémon), so a game puts its own behind. Where
  the backdrop is one of a kind (some one portrait in twenty-five: a burst of rays, a pattern) it
  is kept, and the import extra says so. Where it is only partly one the portraits share, a corner
  or a zigzag of it may stay: nothing of the Pokémon is taken out to be rid of it. `Normal` is the portrait; every other emotion is a look of the schema's emotion
  dial (`happy`, `teary-eyed`; `special-0` and the like are the sprite's own). The collab's
  flipped drawings (`Normal^`) are left out.
- **Map views**: each animation sheet has a row per direction, in the schema's order from
  `map-down` round to `map-down-left`. The floor (y = 0) and x = 0 are the middle of the shadow the
  collab marks under every frame, so a hop leaves the ground. A left-facing view that is its
  right-facing one mirrored is left out, as the schema lets it be.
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
    note      what the source has that could not be brought (kept in the import extra)

    A picture is (plain, shiny or None, x, y): RGBA arrays of the same size, and where the sprite's
    origin (x = 0, the floor) is in them.
    """

    def __init__(self, key, number, form, name):
        self.key, self.number, self.form, self.name = key, number, form, name
        self.portrait, self.map, self.credits, self.note = None, None, [], []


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


def merge(sprite, found, source, about):
    """Put what a source found into a sprite: its portrait and its map views, beside what is there.
    `about` is kept in the import extra (where it was read, at which commit). A view the sprite has
    that this source did not put there is left alone, and the found part for it is not brought."""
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
    rows = [r for r in credits_of(sprite) if r.get("source") != about["source"] and r.get("name") != about["source"]]
    wanted = {part for part, brought in (("portrait", portrait), ("map", animations)) if brought}
    set_credits(sprite, rows + [r for r in found.credits if r["part"] in wanted])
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


def consolidate(found, library, source, about, force=False, spu=None):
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
    for path, finished in files:
        if path.is_file():
            sprite = Sprite.read(path)
        else:
            sprite = Sprite()
            sprite.name, sprite.schema = found.name, SCHEMA
        before = took(sprite, source)
        if before and before.get("commit") == about.get("commit") and before.get("tool") == about.get("tool") and not force:
            continue
        if not stub:
            group = sprite_id.split("/")[0]
            origin = ROOT / "sources" / f"{sprite_id}.spu"
            own_credits(sprite, group, finished, Sprite.read(origin) if finished and origin.is_file() else None)
        if merge(sprite, found, source, about) or not stub:
            sprite.write(path)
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
PMD_TOOL = 2       # raised when what this tool brings from the same commit changes, so that a rerun redoes it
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


def rgba(path):
    return np.array(Image.open(path).convert("RGBA"))


def pmd_portraits(folder, backdrops, kept):
    """{emotion: picture} of a collab portrait folder (its own files, not its forms'), the Pokémon
    alone: the backdrop it is drawn on is taken out. `kept` gets the emotions whose backdrop could not be."""
    out, arts = {}, {}
    for file in sorted(folder.glob("*.png")) if folder.is_dir() else []:
        if "^" not in file.stem:
            arts[file] = rgba(file)
    # the Pokémon's own colors: in more than half of its emotions, when it has enough of them to tell
    seen = {}
    for art in arts.values():
        for c in np.unique(art[..., 0].astype(np.int64) << 16 | art[..., 1].astype(np.int64) << 8 | art[..., 2]).tolist():
            seen[c] = seen.get(c, 0) + 1
    worn = [c for c, n in seen.items() if n * 2 > len(arts)] if len(arts) >= 4 else []
    for file, art in arts.items():
        if True:
            behind = pmd_backdrop(art, backdrops, worn) if art.shape[0] == art.shape[1] else None
            if behind is None or not behind.any():
                kept.append(f"{file.parent.name if file.parent != folder else ''}{file.stem}")
            else:
                art[behind] = 0
            out[file.stem] = art
    return out


def pmd_backdrops(checkout):
    """The backdrops the collab's portraits are drawn on, learned from the portraits themselves: a
    backdrop is bands of color from top to bottom, the same in every column but for a two-pixel
    dither, so a whole column of pixels that several species share is a column of backdrop. Per
    column parity, every such column as RGB: arrays (n, height, 3)."""
    seen = ({}, {})
    for file in sorted((checkout / "portrait").rglob("*.png")):
        if "^" in file.stem:
            continue
        art = rgba(file)
        if art.shape[0] != art.shape[1] or art[..., 3].min() < 255:
            continue
        species = file.relative_to(checkout / "portrait").parts[0]
        columns = np.ascontiguousarray(art[..., :3].transpose(1, 0, 2))
        for x in range(len(columns)):
            seen[x % 2].setdefault((art.shape[0], columns[x].tobytes()), set()).add(species)
    return [{size: np.array([np.frombuffer(c, np.uint8).reshape(-1, 3) for (s, c), who in found.items() if s == size and len(who) >= 2],
                            np.int16) for size in {s for s, _ in found}} for found in seen]


def joined(mask):
    """The pixels of a mask in groups that touch side to side: (group number per pixel, how many groups)."""
    groups, count = np.zeros(mask.shape, int), 0
    for y, x in zip(*np.nonzero(mask)):
        if groups[y, x]:
            continue
        count += 1
        groups[y, x], todo = count, [(y, x)]
        while todo:
            a, b = todo.pop()
            for c, d in ((a + 1, b), (a - 1, b), (a, b + 1), (a, b - 1)):
                if 0 <= c < mask.shape[0] and 0 <= d < mask.shape[1] and mask[c, d] and not groups[c, d]:
                    groups[c, d] = count
                    todo.append((c, d))
    return groups, count


def pmd_backdrop(art, backdrops, worn=(), near=12):
    """Which pixels of a collab portrait are its backdrop, not the Pokémon: a mask. All False when
    the backdrop is not one the collab's portraits share (a burst of rays, a pattern of its own).

    The known backdrop that fits best is found allowing for a shade's difference (many portraits
    carry the same backdrop a few levels off). From what it marks around the frame's edge, each
    row's own backdrop color is read, and only pixels of exactly that color are taken out: the
    frame's edge inward, and enclosed patches (between an ear and the head). A pale face a shade
    off the backdrop stays. `worn`: colors the Pokémon itself has (it wears them in most of its
    emotions, whose backdrops differ), which are never taken for backdrop."""
    size = art.shape[0]
    rgb, mask = art[..., :3].astype(np.int16), np.zeros(art.shape[:2], bool)
    edge = np.zeros_like(mask)
    edge[0] = edge[-1] = edge[:, 0] = edge[:, -1] = True
    for parity in (0, 1):
        known = backdrops[parity].get(size)
        if known is None or not len(known):
            return mask
        columns = rgb[:, parity::2]
        first = (np.abs(known[:, :, None, :] - columns[None][:, :, [0, 1, -2, -1]]).max(-1) <= near).sum((1, 2))
        best = np.argsort(first)[-24:]
        fits = np.abs(known[best][:, :, None, :] - columns[None]).max(-1) <= near
        fit = fits[fits.sum((1, 2)).argmax()]
        if fit.sum() < size:
            return np.zeros_like(mask)
        mask[:, parity::2] = fit
    groups, count = joined(mask)
    outer = np.isin(groups, [g for g in range(1, count + 1) if (edge & (groups == g)).any()])
    # each row's own backdrop color, by parity: the commonest among what the edge reaches
    code = art[..., 0].astype(np.int64) << 16 | art[..., 1].astype(np.int64) << 8 | art[..., 2]
    own = np.full((size, 2), -1, np.int64)
    for y in range(size):
        for parity in (0, 1):
            there = code[y, parity::2][outer[y, parity::2]]
            if len(there):
                values, counts = np.unique(there, return_counts=True)
                own[y, parity] = values[counts.argmax()]
    exact = np.zeros_like(mask)
    for y in range(size):
        for parity in (0, 1):
            colors = [own[r, parity] for r in range(max(0, y - 1), min(size, y + 2)) if own[r, parity] >= 0]
            exact[y, parity::2] = np.isin(code[y, parity::2], colors)
    groups, count = joined(exact)
    for g in range(1, count + 1):
        group = groups == g
        if not (group & edge).any() and group.sum() < 3:
            exact[group] = False
    guard = np.isin(code, list(worn))
    exact &= ~guard
    return pmd_backdrop_spread(art, code, exact, guard) if exact.any() else exact


def pmd_backdrop_spread(art, code, mask, guard, step=40):
    """Carry a portrait's backdrop, found in part, to the rest of it. Two ways, turn about, until neither adds:

    - a pixel beside the backdrop, of a color the backdrop has within two rows of it, is backdrop
      (the dither where two bands meet, which no one row's color covers);
    - a run of pixels from the frame's side inward, of one color (or two, alternating), lying along
      backdrop above or below it for most of its length and a band's step from that backdrop's
      color, is backdrop (bands whose shade the known backdrops did not have). An outline is no
      band's step from a backdrop, so the Pokémon is not entered where it leaves the frame."""
    size = mask.shape[0]
    rgb = art[..., :3].astype(np.int16)
    mask = mask.copy()
    while True:
        before = mask.sum()
        # 1: colors the backdrop has nearby, spread from it
        near = np.zeros_like(mask)
        for y in range(size):
            rows = slice(max(0, y - 2), y + 3)
            near[y] = np.isin(code[y], np.unique(code[rows][mask[rows]])) & ~guard[y]
        todo = list(zip(*np.nonzero(mask)))
        while todo:
            a, b = todo.pop()
            for c, d in ((a + 1, b), (a - 1, b), (a, b + 1), (a, b - 1)):
                if 0 <= c < size and 0 <= d < size and near[c, d] and not mask[c, d]:
                    mask[c, d] = True
                    todo.append((c, d))
        # 2: bands from the frame's sides
        for y in range(size):
            for xs in (range(size), range(size - 1, -1, -1)):
                xs = list(xs)
                if mask[y, xs[0]]:
                    continue
                pair = (code[y, xs[0]], code[y, xs[1]])
                run = []
                for n, x in enumerate(xs):
                    if mask[y, x] or guard[y, x] or code[y, x] != pair[n % 2]:
                        break
                    run.append(x)
                if len(run) < 2:
                    continue
                beside = [(y + dy, x) for x in run for dy in (-1, 1) if 0 <= y + dy < size and mask[y + dy, x]]
                if len({x for _, x in beside}) < 0.6 * len(run):
                    continue
                ours, theirs = rgb[y, run].reshape(-1, 3).mean(0), np.array([rgb[r, x] for r, x in beside]).mean(0)
                if np.abs(ours - theirs).max() <= step:
                    mask[y, run] = True
        if mask.sum() == before:
            return mask


def pmd_sheets(folder):
    """A collab sprite folder's animations, by name: {"ticks", "hit", "rush", "back", "rows": [[(frame, x, y)]]}:
    a row per direction, a frame as its cell of the sheet and where the middle of its shadow is in it."""
    file = folder / "AnimData.xml"
    if not file.is_file():
        return {}
    listed = {}
    for a in xml.etree.ElementTree.parse(file).getroot().iter("Anim"):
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
        art = rgba(sheet)
        marks = rgba(shadow) if shadow.is_file() else None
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
        out[name] = {"ticks": ticks, "rows": rows, "copy": of != name, "hit": tick_at(a.findtext("HitFrame")),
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
        for who in [given.get("primary")] + list(given.get("secondary") or []):
            if not who:
                continue
            if who == "CHUNSOFT":
                found.credits.append({"part": part, "role": "source", "name": PMD_GAME, "source": PMD,
                                      "note": "Drawn by Chunsoft for the games."})
                continue
            name, contact = names.get(who, ("", ""))
            number = re.sub(r"\D", "", who)
            found.credits.append({"part": part, "role": "author", "name": name or f"Discord user {number}",
                                  "contact": contact if contact and not contact.startswith("<@") else f"discord:{number}" if number else "",
                                  "source": PMD, "licence": PMD_LICENCE, "note": note})

    def remark(part, row_note):
        for row in found.credits:
            if row["part"] == part and row["role"] == "author":
                row["note"] = row_note(row.get("note", ""))

    # ---- portrait
    kept = {}
    faces = {g: (pmd_portraits(folder("portrait", "0000", g), backdrops, kept.setdefault((g, "plain"), [])),
                 pmd_portraits(folder("portrait", "0001", g), backdrops, kept.setdefault((g, "shiny"), [])))
             for g in ({"0000", male, female} - {None} if "portrait" in parts else ())}
    faces.setdefault("0000", ({}, {}))
    # the shiny is the same drawing in other colors, so what is backdrop in one is backdrop in the other
    for g, (own, shiny) in faces.items():
        for which in ("plain", "shiny"):
            kept[(g, which)] = []
        for emotion in own:
            other = shiny.get(emotion)
            if other is not None and other.shape == own[emotion].shape:
                behind = (own[emotion][..., 3] == 0) | (other[..., 3] == 0)
                own[emotion][behind] = 0
                other[behind] = 0
        for which, arts in (("plain", own), ("shiny", shiny)):
            kept[(g, which)] = [emotion for emotion, art in arts.items() if art[..., 3].min() == 255]
    first = "0000" if "Normal" in faces["0000"][0] else male if male and "Normal" in faces[male][0] else female if female and "Normal" in faces[female][0] else None
    if first and "portrait" in parts:
        own, shiny = faces[first]
        size = own["Normal"].shape
        picture = lambda emotion, a, b: (a[emotion], b[emotion] if emotion in b and b[emotion].shape == size else None, size[1] // 2, size[0])
        looks = {}
        for emotion in own:
            if emotion != "Normal" and own[emotion].shape == size:
                look_id = re.sub(r"(?<=[a-z])(?=\d)", "-", emotion.lower())
                looks[look_id] = (re.sub(r"(\d+)$", r" \1", emotion).replace("-E", "-e"), picture(emotion, own, shiny))
        other = female if female and female != first and "Normal" in faces[female][0] and faces[female][0]["Normal"].shape == size else None
        found.portrait = {"plain": picture("Normal", own, shiny), "looks": looks,
                          "female": picture("Normal", *faces[other]) if other else None}
        found.credits.append({"part": "portrait", "role": "source", "name": PMD, "url": f"{PMD_SITE}#/{dex}", "licence": PMD_LICENCE})
        credit("portrait", "portrait", "0000", first, "")
        credit("portrait", "portrait", "0001", first, "The shiny colors.")
        if other:
            credit("portrait", "portrait", "0000", other, "The female.")
            credit("portrait", "portrait", "0001", other, "The female's shiny colors.")
            if len(faces[other][0]) > 1:
                found.note.append("The female has emotions of her own, which were not brought: a look's replacements do not chain.")
        still = [f"{e} ({which})" if which == "shiny" else e for (g, which), es in sorted(kept.items()) if g in (first, other) for e in es]
        if still:
            found.note.append(f"The backdrop of these portraits is not one the collab's portraits share, and was kept: {', '.join(still)}.")
        if "Normal" not in shiny and shiny:
            found.note.append("The shiny portrait has no plain face, so the shiny portrait shows the plain colors.")

    # ---- map
    sheets = {g: (pmd_sheets(folder("sprite", "0000", g)), pmd_sheets(folder("sprite", "0001", g))) if "map" in parts else ({}, {})
              for g in {"0000", male, female} - {None}}
    first = "0000" if sheets["0000"][0] else male if male and sheets[male][0] else female if female and sheets[female][0] else None
    if first:
        own, shiny = sheets[first]
        other = female if female and female != first and sheets[female][0] else None
        animations, unpaired, unmatched = [], [], []
        for name, sheet in own.items():
            # the schema's id, or the collab's name in the schema's spelling: MultiScratch is multi-scratch, Special0 special-0
            anim_id = PMD_ANIMATIONS.get(name) or re.sub(r"(?<=[a-z])(?=[A-Z0-9])", "-", name).lower()
            if name not in PMD_ANIMATIONS and (not every or anim_id in PMD_NAMES):
                continue
            rows, was_paired = paired(sheet, shiny.get(name))
            if not was_paired:
                unpaired.append(name)
            views = [v for v, _ in MAP_VIEWS][:len(rows)]
            frames = [{v: rows[r][f] for r, v in enumerate(views)} for f in range(len(sheet["ticks"]))]
            hers = None
            if other:
                theirs = sheets[other][0].get(name)
                if theirs and theirs["ticks"] == sheet["ticks"] and len(theirs["rows"]) == len(rows):
                    her_rows, _ = paired(theirs, sheets[other][1].get(name))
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


def pmd_collab(args):
    checkout = Path(args.checkout).expanduser().resolve()
    tracker = json.loads((checkout / "tracker.json").read_text())
    names = {}
    for line in (checkout / "credit_names.txt").read_text().splitlines()[1:]:
        cells = (line.split("\t") + ["", "", ""])[:3]
        names[cells[1]] = (cells[0].strip(), cells[2].strip())
    commit = args.commit
    if not commit and (checkout / ".git").exists():
        commit = subprocess.run(["git", "-C", str(checkout), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    parts = tuple(p for p in ("portrait", "map") if p in (args.parts or "portrait,map").split(","))
    about = {"source": PMD, "repository": "https://github.com/PMDCollab/SpriteCollab", "commit": commit or "unknown",
             "licence": PMD_LICENCE, "tool": [PMD_TOOL, *parts, "the schema's animations" if args.named_only else "every animation"]}
    wanted = set()
    for span in (args.dex or "").split(","):
        if span:
            a, _, b = span.partition("-")
            wanted |= set(range(int(a), int(b or a) + 1))
    spu = batch.spu_command(args.spu)
    library = Library()
    backdrops = pmd_backdrops(checkout) if "portrait" in parts else None
    counted, notes = {}, []
    for dex, key in pmd_forms(tracker, wanted):
        found = pmd_found(checkout, tracker, names, dex, key, backdrops, parts, not args.named_only)
        sprite_id, did, said = consolidate(found, library, "pmd-collab", about, args.force, spu)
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
                sprite.write(path)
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
    pmd.set_defaults(act=pmd_collab)
    crediting = commands.add_parser("credits", help="give every sprite already here the credits for what it holds")
    crediting.set_defaults(act=credits)
    args = parser.parse_args()
    args.act(args)


if __name__ == "__main__":
    main()
