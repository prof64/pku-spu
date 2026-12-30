"""Read placed library portraits alongside their original PMD artwork.

The PMD files are returned untouched, including their backdrops. Only current
visible pixels are compared, since a previous import removed some backgrounds.
"""
from collections import defaultdict
from hashlib import sha256
import json
from pathlib import Path
import re
from types import SimpleNamespace

import numpy as np
from PIL import Image

if __package__:
    from . import consolidate as pmd
    from .spufile import Sprite, png_read
else:
    import consolidate as pmd
    from spufile import Sprite, png_read


def _forms(rows, tracker):
    # Use the importer's form aliases. Name matches alone are not proof of a
    # mapping: more than one PMD form can resolve to a single library ID.
    by_number = defaultdict(list)
    for row in rows.values():
        if row.get("group") not in ("Pokéstar Studios", "Eggs") and "number" in row:
            by_number[row["number"]].append(row)
    library = SimpleNamespace(by_number=by_number)
    forms = defaultdict(list)
    for dex, key in pmd.pmd_forms(tracker, None):
        form = tracker[dex]["subgroups"][key]
        label = form["name"].replace("_", " ").strip()
        found = pmd.Found(f"{dex}/{key}", int(dex), label or None, "")
        sprite_id = pmd.Library.entry(library, found)
        if sprite_id:
            forms[sprite_id].append((dex, key, form))
    return forms


def _placed(sprite):
    at = sprite.find(sprite.views, "portrait")
    if at is None or not sprite.views[at]["color"]:
        return {}
    width, height, data = png_read(sprite.views[at]["color"], 4)
    sheet = np.frombuffer(data, ">u2").reshape(height, width, 2)
    normal = np.asarray(sprite.palettes[0]["colors"], dtype=np.uint8)
    shiny = next((look["palette"] for look in sprite.looks if look["id"] == "shiny"), None)
    shiny = np.asarray(sprite.palettes[shiny or 0]["colors"], dtype=np.uint8)
    placed = {}
    for drawing in sprite.drawings:
        place = drawing["places"][at]
        if not place:
            continue
        x, y, w, h, *_ = place
        if (w, h) != (40, 40) or x + w > width or y + h > height:
            raise ValueError(f"unexpected portrait placement {place}")
        cells = sheet[y:y + h, x:x + w]
        indices = cells[..., 0].astype(np.int32)
        opacity = cells[..., 1].astype(np.uint32)

        def rgba(colors):
            pixels = colors[indices]
            pixels[..., 3] = (pixels[..., 3] * opacity + 32767) // 65535
            pixels[pixels[..., 3] == 0] = 0
            return pixels

        placed[drawing["id"]] = dict(drawing=drawing["id"], indices=indices,
                                     normal=rgba(normal), shiny=rgba(shiny))
    return placed


def _read(path):
    with Image.open(path) as image:
        if image.size != (40, 40):
            raise ValueError(f"{path}: unexpected portrait size {image.size}")
        return np.array(image.convert("RGBA"))


def _match(checkout, placed, dex, key, form):
    genders = {group["name"]: code for code, group in
               form["subgroups"].get("0000", {}).get("subgroups", {}).items()}

    def folder(gender, shiny=False):
        parts = [dex, key, "0001" if shiny else "0000", gender]
        while parts[-1] == "0000":
            parts.pop()
        return checkout.joinpath("portrait", *parts)

    female = genders.get("Female")
    main = next((g for g in ("0000", genders.get("Male"), female)
                 if g and (folder(g) / "Normal.png").is_file()), None)
    if not main:
        raise ValueError("no Normal.png")
    paths = {}
    for path in folder(main).glob("*.png"):
        if "^" not in path.stem:
            suffix = re.sub(r"(?<=[a-z])(?=\d)", "-", path.stem.lower())
            drawing = "portrait" if path.stem == "Normal" else f"portrait-{suffix}"
            paths[drawing] = (path, main)
    if female and main != female:
        paths["portrait-female"] = (folder(female) / "Normal.png", female)
    result = []
    for drawing, current in placed.items():
        if drawing not in paths or not paths[drawing][0].is_file():
            raise ValueError(f"{drawing}: no matching PMD image")
        if not current["normal"][..., 3].any():
            raise ValueError(f"{drawing}: no visible pixels to verify")
        path, gender = paths[drawing]
        twin = folder(gender, True) / path.name
        raw = _read(path)
        raw_shiny = _read(twin) if twin.is_file() else None
        plain, shiny = raw, raw_shiny
        recolor, _ = pmd.PMD_RECOLORED.get(f"{dex}/{key}", ({}, None))
        if "portrait" in recolor and gender == main:
            guide = checkout / "portrait" / dex / recolor["guide"] / path.name
            plain, shiny = recolor["portrait"](raw, raw_shiny, _read(guide) if guide.is_file() else None)
        for look, source in (("normal", plain), ("shiny", shiny if shiny is not None else plain)):
            actual = current[look]
            bad = ((actual[..., 3] > 0) & (actual != source).any(axis=2)).sum()
            if bad:
                source_path = twin if look == "shiny" and raw_shiny is not None else path
                raise ValueError(f"{drawing}: {bad} {look} pixels differ from {source_path.relative_to(checkout)}")
        result.append(dict(current, expression=path.stem, path=path.relative_to(checkout).as_posix(),
                           raw=raw, raw_shiny=raw_shiny,
                           shiny_path=twin.relative_to(checkout).as_posix() if raw_shiny is not None else None))
    return result


def _faces(checkout, path, candidates):
    sprite = Sprite.read(path)
    placed = _placed(sprite)
    # An approved regular portrait and its untouched shiny share a drawing.
    # Protect both on subsequent runs while still processing other emotions.
    selection = json.loads(sprite.extra("portrait-matte.json") or "{}").get("selection")
    if selection:
        if (selection.get("drawing"), selection.get("palette")) != ("portrait", "normal"):
            raise ValueError(f"{path}: unsupported portrait selection")
        actual = placed.pop("portrait")["normal"]
        if sha256(actual.tobytes()).hexdigest() != selection.get("rgba_sha256"):
            raise ValueError(f"{path}: previously approved portrait has changed")
    if not placed:
        return []
    key = json.loads(sprite.extra("import/pmd-collab.json") or "{}").get("key")
    matches, failures = [], []
    for dex, form_key, form in candidates:
        if key and key != f"{dex}/{form_key}":
            continue
        try:
            matches.append(_match(checkout, placed, dex, form_key, form))
        except ValueError as err:
            failures.append(f"{dex}/{form_key}: {err}")
    if len(matches) != 1:
        details = "; ".join(failures) or "ambiguous mapping or missing tracker entry"
        raise ValueError(f"{path}: {len(matches)} matching PMD forms. {details}")
    return matches[0]


def load_faces(checkout, root, *, only=None):
    """Yield (index row, list of portraits) in ID order. Approved supersedes sources."""
    checkout, root = Path(checkout), Path(root)
    rows = {row["id"]: row for index in ("sources/index.json", "index.json")
            for row in json.loads((root / index).read_text())["sprites"]
            if re.fullmatch(r"gen\d+/.+", row["id"])}
    forms = _forms(rows, json.loads((checkout / "tracker.json").read_text()))
    for sprite_id in sorted(rows if only is None else only):
        row = rows[sprite_id]
        yield row, _faces(checkout, root / row["file"], forms[sprite_id])
