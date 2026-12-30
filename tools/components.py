"""Read the independent pieces of a sprite and their immediate references.

Keys use percent-escaped SPU ids. Only material and palette color numbers have
no ids in SPU. The digest describes a piece itself, so e.g. changing the shiny
palette leaves the drawing and motion digests alone. Follow dependencies for
what a piece uses. Evidence points to embedded source records. It can establish
the origin of a view without establishing authorship of every pixel in it.
"""
from collections import Counter, defaultdict
from hashlib import sha256
import json
from urllib.parse import quote

if __package__:
    from .spufile import png_read
else:
    from spufile import png_read


def key(*parts):
    return "/".join(quote(str(part), safe="") for part in parts)


def _digest(value):
    if not isinstance(value, bytes):
        value = json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False).encode()
    return sha256(value).hexdigest()


def _crop(sheet, place):
    """Both kinds of sheet use four bytes per pixel. Ignore atlas packing and PNG encoding."""
    width, height, raw = sheet
    x, y, w, h = place[:4]
    if x + w > width or y + h > height:
        raise ValueError("Drawing outside its sheet")
    stride, start = 4 * width, 4 * (y * width + x)
    return b"".join(raw[i:i + 4 * w] for i in range(start, start + h * stride, stride))


def _section(view):
    if view == "portrait":
        return "portrait"
    if view.startswith("map-"):
        return "map"
    return "battle"


def _evidence(sprite):
    """Use explicit import membership and the Gen 5 archive layout. Keep legacy
    source files as sprite-level evidence where their exact scope is unknown."""
    links = defaultdict(list)
    for name, data in sprite.extras:
        path = key("extra", name)
        if name.startswith("gen5/") and name.endswith(".bin") and name[5:-4].isdigit():
            index = int(name[5:-4])
            if index < 18:
                links["views", "battle-front" if index < 9 else "battle-back"].append(path)
            elif index < 20:
                links["palettes", "normal" if index == 18 else "shiny"].append(path)
        elif name.startswith("import/") and name.endswith(".json"):
            # These are the lists the importer uses to replace its own work.
            record = json.loads(data)
            for kind in ("views", "parts", "drawings", "looks"):
                for identifier in record.get(kind, []):
                    links[kind, identifier].append(path)
            if record.get("colors"):
                for palette in sprite.palettes:
                    links["palettes", palette["id"]].append(path)
        elif name.startswith(("source/", "source-projects/", "legacy/", "history/")) or name.endswith(
                ("-provenance.json", "-source.json", "-coverage.json")):
            links["info"].append(path)
    return links


def components(sprite, *, pixels_by_key=None):
    """Return {path: {sha256, section, dependencies?, evidence?, ...}} for a parsed Sprite.

    The editor's provenance.json is the journal itself and is excluded from the
    artwork. Other extras, including source images and credits, use byte hashes.
    """
    result = {}
    evidence = _evidence(sprite)

    def add(path, section, value, deps=(), sources=(), **detail):
        if path in result:
            raise ValueError(f"Two components have the same key: {path}")
        item = {"sha256": _digest(value), "section": section, **detail}
        if deps:
            item["dependencies"] = sorted(set(deps))
        if sources:
            item["evidence"] = sorted(set(sources))
        result[path] = item

    for name, data in sprite.extras:
        if name != "provenance.json":
            add(key("extra", name), "all", data)
    seen = Counter()
    for kind, data in sprite.unknown:
        add(key("chunk", kind.hex(), seen[kind]), "all", data)
        seen[kind] += 1

    views = [v["id"] for v in sprite.views]
    parts = [p["id"] for p in sprite.parts]
    drawings = [d["id"] for d in sprite.drawings]
    palettes = [key("palette", p["id"]) for p in sprite.palettes]
    base = sprite.animations[0]["id"] if sprite.animations else None
    add("info", "all", [sprite.name, sprite.author, sprite.version, sprite.schema, sprite.ticks_per_second,
                        base, palettes[:1]], sources=evidence["info"])
    for path, palette in zip(palettes, sprite.palettes):
        add(path, "looks", palette, sources=evidence["palettes", palette["id"]])
    for i, material in enumerate(sprite.materials):
        add(key("material", i), "lighting", material, palettes)

    # Parents are positions within one view's ordered list of layers. Convert
    # both kinds of indices to stable ids before comparing two versions.
    usage = defaultdict(set)
    for view, v in zip(views, sprite.views):
        section = _section(view)
        order = [parts[p] for p, _ in v["parts"]]
        layers = [key("layer", view, part) for part in order]
        add(key("view", view), section, [v["name"], v["x"], v["y"], v["width"], v["height"], order],
            layers, evidence["views", view])
        for path, (part, parent) in zip(layers, v["parts"]):
            usage[part].add(section)
            parent = layers[parent] if parent is not None else None
            deps = [key("part", parts[part])] + ([parent] if parent else [])
            add(path, section, parent, deps, evidence["parts", parts[part]])
    for i, part in enumerate(sprite.parts):
        section = next(iter(usage[i])) if len(usage[i]) == 1 else "all"
        add(key("part", parts[i]), section, part, sources=evidence["parts", parts[i]])

    lighting = {}
    for i, v in enumerate(sprite.views):
        view = views[i]
        color = png_read(v["color"], 4)
        light = png_read(v["light"], 4) if v["light"] else None
        for drawing, d in zip(drawings, sprite.drawings):
            place = d["places"][i]
            if place is None:
                continue
            path = key("drawing", view, drawing)
            pixels = _crop(color, place)
            if pixels_by_key is not None:
                pixels_by_key[path] = (place[2:4], pixels)
            # SCOL is 16-bit gray+alpha: (index high, index low, opacity, opacity).
            colors = sorted({pixels[k] << 8 | pixels[k + 1] for k in range(0, len(pixels), 4) if pixels[k + 2]})
            art = _digest([place[2:4], _digest(pixels)])
            add(path, _section(view), [d["name"], place[4:], art], [key("view", view), *palettes[:1]],
                evidence["drawings", drawing], pixels_sha256=art, colors=colors)
            if light:
                lit = _crop(light, place)
                used = {m for m, opacity in zip(lit[2::4], pixels[2::4]) if opacity}
                materials = [key("material", m) for m in used if m < len(sprite.materials)]
                lighting[path] = key("lighting", view, drawing)
                add(lighting[path], "lighting", [place[2:4], _digest(lit)], [path, *materials])
    for drawing, d in zip(drawings, sprite.drawings):
        if not any(d["places"]):
            add(key("drawing", drawing), "all", d["name"], sources=evidence["drawings", drawing])

    def picture(view, index):
        # A legal key or swap may reference an empty slot in this view.
        path = key("drawing", view, drawings[index])
        if path not in result:
            add(path, _section(view), [sprite.drawings[index]["name"], None], empty=True)
        return path

    for look in sprite.looks:
        palette = palettes[look["palette"]] if look["palette"] is not None else None
        show = [key("part", parts[p]) for p in look["show"]]
        hide = [key("part", parts[p]) for p in look["hide"]]
        swaps = [[picture(views[v], n) for n in (a, b)] for v, a, b in look["replace"]]
        deps = show + hide + [item for pair in swaps for item in pair] + ([palette] if palette else [])
        deps.extend(lighting[to] for _, to in swaps if to in lighting)
        add(key("look", look["id"]), "looks", [look["name"], palette, show, hide, swaps], deps,
            evidence["looks", look["id"]])

    for animation in sprite.animations:
        clip = animation["id"]
        if not any(animation["motions"]):
            add(key("animation", clip), "animation", animation["name"])
        for view, motion in zip(views, animation["motions"]):
            if motion is None:
                continue
            section = _section(view)
            if section == "battle":
                section = "animation"
            tracks = []
            for track in motion["tracks"]:
                part = parts[track["part"]]
                path = key("animation", view, clip, part)
                images = [(tick, picture(view, d) if d is not None else None) for tick, d in track["image"]]
                deps = [key("layer", view, part)] + [drawing for _, drawing in images if drawing]
                deps.extend(lighting[d] for _, d in images if d in lighting)
                add(path, section, {**track, "part": part, "image": images}, deps)
                tracks.append(path)
            timing = [animation["name"], motion["length"], motion["loop"], motion["cues"], sorted(tracks)]
            add(key("animation", view, clip), section, timing, [key("view", view), *tracks])
    return result
