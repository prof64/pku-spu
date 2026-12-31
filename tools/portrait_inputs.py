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


def _match(checkout, placed, dex, key, form, reviewed=None):
    """Bind inputs to the placed art, or to both source and output digests for a reviewed look."""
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
        guide_path = None
        recolor, _ = pmd.PMD_RECOLORED.get(f"{dex}/{key}", ({}, None))
        if "portrait" in recolor and gender == main:
            guide = checkout / "portrait" / dex / recolor["guide"] / path.name
            if guide.is_file():
                guide_path = guide.relative_to(checkout).as_posix()
            plain, shiny = recolor["portrait"](raw, raw_shiny, _read(guide) if guide_path else None)
        relative = path.relative_to(checkout).as_posix()
        shiny_path = twin.relative_to(checkout).as_posix() if raw_shiny is not None else None
        previous = (reviewed or {}).get(drawing)
        if previous:
            paths_used = [relative, shiny_path]
            if previous.get("guide_path"):
                paths_used.append(guide_path)
            inputs = {p: sha256((checkout / p).read_bytes()).hexdigest() for p in paths_used if p}
            if inputs != previous["inputs"]:
                raise ValueError(f"{drawing}: previous PMD sources have changed")
        for look, source in (("normal", plain), ("shiny", shiny if shiny is not None else plain)):
            actual = current[look]
            if previous and look in previous["verified"]:
                if sha256(actual.tobytes()).hexdigest() != previous["verified"][look]:
                    raise ValueError(f"{drawing}: previously reviewed {look} portrait has changed")
                continue
            bad = ((actual[..., 3] > 0) & (actual != source).any(axis=2)).sum()
            if bad:
                source_path = twin if look == "shiny" and raw_shiny is not None else path
                raise ValueError(f"{drawing}: {bad} {look} pixels differ from {source_path.relative_to(checkout)}")
        result.append(dict(current, expression=path.stem, path=relative, raw=raw, raw_shiny=raw_shiny,
                           shiny_path=shiny_path, guide_path=guide_path,
                           paint=np.stack((plain, shiny if shiny is not None else plain))))
    return result


def _faces(checkout, path, candidates, *, include_reviewed=False):
    sprite = Sprite.read(path)
    placed = _placed(sprite)
    # An approved regular portrait and its untouched shiny share a drawing.
    # Protect both on subsequent runs while still processing other emotions.
    receipt = json.loads(sprite.extra("portrait-matte.json") or "{}")
    selection = receipt.get("selection")
    reviewed = {}
    if receipt.get("version") == 7:
        # A full review must account for every placed expression, even when
        # the caller would normally skip previously reviewed art.
        if {entry["drawing"] for entry in receipt["drawings"]} != set(placed):
            raise ValueError(f"{path}: incomplete portrait review")
        for entry in receipt["drawings"]:
            key = entry["drawing"]
            if key in reviewed or key not in placed:
                raise ValueError(f"{path}: unexpected review entry for {key}")
            hashes = entry["rgba_sha256"]
            for look in ("normal", "shiny"):
                if sha256(placed[key][look].tobytes()).hexdigest() != hashes.get(look):
                    raise ValueError(f"{path}: previously reviewed {key} {look} has changed")
            reviewed[key] = dict(verified=hashes, inputs=entry["inputs"], guide_path=entry.get("guide_path"))
            if not include_reviewed:
                del placed[key]
        if not reviewed:
            raise ValueError(f"{path}: empty portrait review")
    elif selection:
        if (selection.get("drawing"), selection.get("palette")) != ("portrait", "normal"):
            raise ValueError(f"{path}: unsupported portrait selection")
        actual = placed["portrait"]["normal"]
        if sha256(actual.tobytes()).hexdigest() != selection.get("rgba_sha256"):
            raise ValueError(f"{path}: previously approved portrait has changed")
        if include_reviewed:
            record, = receipt["drawings"]
            if record["drawing"] != "portrait":
                raise ValueError(f"{path}: inconsistent approval record")
            reviewed["portrait"] = dict(verified={"normal": selection["rgba_sha256"]}, inputs=record["inputs"])
        else:
            del placed["portrait"]
    if not placed:
        return []
    key = json.loads(sprite.extra("import/pmd-collab.json") or "{}").get("key")
    matches, failures = [], []
    for dex, form_key, form in candidates:
        if key and key != f"{dex}/{form_key}":
            continue
        try:
            matches.append(_match(checkout, placed, dex, form_key, form, reviewed))
        except ValueError as err:
            failures.append(f"{dex}/{form_key}: {err}")
    if len(matches) != 1:
        details = "; ".join(failures) or "ambiguous mapping or missing tracker entry"
        raise ValueError(f"{path}: {len(matches)} matching PMD forms. {details}")
    return matches[0]


def load_faces(checkout, root, *, only=None, include_reviewed=False):
    """Yield (index row, list of portraits) in ID order. Approved supersedes sources."""
    checkout, root = Path(checkout), Path(root)
    rows = {row["id"]: row for index in ("sources/index.json", "index.json")
            for row in json.loads((root / index).read_text())["sprites"]
            if re.fullmatch(r"gen\d+/.+", row["id"])}
    forms = _forms(rows, json.loads((checkout / "tracker.json").read_text()))
    for sprite_id in sorted(rows if only is None else only):
        row = rows[sprite_id]
        options = {"include_reviewed": True} if include_reviewed else {}
        yield row, _faces(checkout, root / row["file"], forms[sprite_id], **options)
