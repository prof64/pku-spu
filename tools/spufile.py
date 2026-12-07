"""Read and write .spu files (https://github.com/prof64/spu, docs/spec.md) from Python.

For tools that build or merge whole views (tools/consolidate.py); to edit one sprite by hand or
from an agent, use Smeargle. Everything the format holds is kept: a file read and written back
draws the same pictures. Standard library only; the sheets stay PNG streams unless asked for
(`color_sheet`, which needs nothing either, and `set_color_sheet`).

    s = Sprite.read("gen1/0001-bulbasaur.spu")
    s.views[0]["id"], s.animations[0]["motions"][0]["length"]
    s.extra("credits.json")              # bytes, or None
    s.write("out.spu")

Lists are in file order and everything refers to everything else by position, as in the format.
"""
import struct, zlib
from pathlib import Path

MAGIC = bytes([0x89, 0x53, 0x50, 0x55, 0x0D, 0x0A, 0x1A, 0x0A])
NONE = 65535
NUMBERS = ("x", "y", "rotation", "scaleX", "scaleY", "z", "opacity", "emission")


class In:
    def __init__(self, data):
        self.data, self.at = data, 0

    def take(self, form):
        out = struct.unpack_from("<" + form, self.data, self.at)
        self.at += struct.calcsize("<" + form)
        return out if len(out) > 1 else out[0]

    def text(self):
        n = self.take("H")
        self.at += n
        return self.data[self.at - n:self.at].decode()

    def index(self):
        v = self.take("H")
        return None if v == NONE else v

    def align(self, to):
        self.at += -self.at % to

    def rest(self):
        out, self.at = self.data[self.at:], len(self.data)
        return bytes(out)


class Out:
    def __init__(self):
        self.data = bytearray()

    def put(self, form, *values):
        self.data += struct.pack("<" + form, *values)

    def text(self, s):
        b = s.encode()
        self.put("H", len(b))
        self.data += b

    def index(self, v):
        self.put("H", NONE if v is None else v)

    def align(self, to):
        self.data += bytes(-len(self.data) % to)


def png_chunks(data):
    at = 8
    while at < len(data):
        length, kind = struct.unpack(">I4s", data[at:at + 8])
        yield kind, data[at + 8:at + 8 + length]
        at += 12 + length


def png_write(width, height, color_type, depth, raw_rows):
    """A PNG stream from unfiltered rows (bytes, all rows joined)."""
    stride = len(raw_rows) // height if height else 0
    lines = b"".join(b"\0" + raw_rows[y * stride:(y + 1) * stride] for y in range(height))

    def chunk(kind, body):
        return struct.pack(">I", len(body)) + kind + body + struct.pack(">I", zlib.crc32(kind + body))

    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", width, height, depth, color_type, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(lines, 9)) + chunk(b"IEND", b""))


def png_read(data, bytes_per_pixel):
    """(width, height, unfiltered rows joined) of a non-interlaced PNG with whole-byte pixels."""
    head, packed = None, []
    for kind, body in png_chunks(data):
        if kind == b"IHDR":
            head = struct.unpack(">IIBBBBB", body)
        elif kind == b"IDAT":
            packed.append(body)
    width, height = head[0], head[1]
    raw, stride, bpp = zlib.decompress(b"".join(packed)), width * bytes_per_pixel, bytes_per_pixel
    out, above, at = bytearray(), bytearray(stride), 0
    for _ in range(height):
        how, line = raw[at], bytearray(raw[at + 1:at + 1 + stride])
        at += 1 + stride
        if how == 1:
            for x in range(bpp, stride):
                line[x] = (line[x] + line[x - bpp]) & 255
        elif how == 2:
            for x in range(stride):
                line[x] = (line[x] + above[x]) & 255
        elif how == 3:
            for x in range(stride):
                line[x] = (line[x] + ((line[x - bpp] if x >= bpp else 0) + above[x]) // 2) & 255
        elif how == 4:
            for x in range(stride):
                a, b, c = (line[x - bpp] if x >= bpp else 0), above[x], (above[x - bpp] if x >= bpp else 0)
                p = a + b - c
                pa, pb, pc = abs(p - a), abs(p - b), abs(p - c)
                line[x] = (line[x] + (a if pa <= pb and pa <= pc else b if pb <= pc else c)) & 255
        out += line
        above = line
    return width, height, bytes(out)


class Sprite:
    def __init__(self):
        self.name, self.author, self.version, self.ticks_per_second = "", "", 1, 60.0
        self.views = []        # {id, name, x, y, width, height, parts: [(part, parent or None)], color: PNG bytes, light: PNG bytes or None}
        self.parts = []        # {id, name, extra, depth}
        self.drawings = []     # {id, name, places: [None or (sheet x, y, width, height, offset x, offset y)] per view}
        self.palettes = []     # {id, name, colors: [(r, g, b, opacity)]}
        self.materials = []    # {name, finish, body, base, shades: [color]}
        self.looks = []        # {id, name, palette: index or None, replace: [(view, from, to)], show: [part], hide: [part]}
        self.schema = ""
        self.animations = []   # {id, name, motions: [None or motion] per view}
        #   motion: {length, loop: (from, to) or None, tracks: [track], cues: [(tick, name)]}
        #   track: {part, image: [(tick, drawing or None)], x: [(tick, value, ease)], y: ..., and the rest of NUMBERS}
        self.extras = []       # (path, bytes)
        self.unknown = []      # (type, bytes): chunks this reader does not know, kept

    # ------------------------------------------------------------------ reading
    @classmethod
    def read(cls, path):
        return cls.parse(Path(path).read_bytes())

    @classmethod
    def parse(cls, file):
        if file[:8] != MAGIC or struct.unpack_from("<H", file, 8)[0] != 3:
            raise ValueError("not an SPU file of header version 3")
        s, at, counts, sheets = cls(), 16, None, {}
        while True:
            kind, length, _, flags = struct.unpack_from("<4sIII", file, at)
            data = file[at + 16:at + 16 + length]
            at += 16 + length + (-(16 + length) % 8)
            if flags & 1:
                data = zlib.decompress(data)
            i = In(data)
            if kind == b"IEND":
                break
            elif kind == b"HEAD":
                s.name, s.author = i.text(), i.text()
                s.version, s.ticks_per_second = i.take("If")
                counts = i.take("7H")
            elif kind == b"VIEW":
                for _ in range(counts[0]):
                    v = {"id": i.text(), "name": i.text()}
                    v["x"], v["y"], v["width"], v["height"] = i.take("iiII")
                    v["parts"] = [(i.take("H"), i.index()) for _ in range(i.take("H"))]
                    v["color"], v["light"] = None, None
                    s.views.append(v)
            elif kind == b"PART":
                for _ in range(counts[1]):
                    s.parts.append({"id": i.text(), "name": i.text(), "extra": bool(i.take("B")), "depth": i.take("f")})
            elif kind == b"DRAW":
                for _ in range(counts[2]):
                    d = {"id": i.text(), "name": i.text(), "places": []}
                    for _ in s.views:
                        d["places"].append(i.take("4H2f") if i.take("B") else None)
                    s.drawings.append(d)
            elif kind == b"PALS":
                n = i.take("I")
                for _ in range(counts[3]):
                    p = {"id": i.text(), "name": i.text()}
                    p["colors"] = [tuple(data[i.at + 4 * k:i.at + 4 * k + 4]) for k in range(n)]
                    i.at += 4 * n
                    s.palettes.append(p)
            elif kind == b"MATS":
                for _ in range(counts[4]):
                    m = {"name": i.text()}
                    m["finish"], m["body"], m["base"] = i.take("ffH")
                    m["shades"] = [i.take("H") for _ in range(i.take("H"))]
                    s.materials.append(m)
            elif kind == b"VARS":
                for _ in range(counts[5]):
                    v = {"id": i.text(), "name": i.text(), "palette": i.index()}
                    v["replace"] = [i.take("3H") for _ in range(i.take("H"))]
                    v["show"] = [i.take("H") for _ in range(i.take("H"))]
                    v["hide"] = [i.take("H") for _ in range(i.take("H"))]
                    s.looks.append(v)
            elif kind == b"schm":
                s.schema = i.text()
            elif kind == b"ANIM":
                a = {"id": i.text(), "name": i.text(), "motions": []}
                for _ in s.views:
                    if not i.take("B"):
                        a["motions"].append(None)
                        continue
                    length, start, end = i.take("3I")
                    m = {"length": length, "loop": (start, end) if (start, end) != (0, 0) else None, "tracks": [], "cues": []}
                    for _ in range(i.take("H")):
                        t = {"part": i.take("H")}
                        n = i.take("I")
                        i.align(4)
                        ticks = [i.take("I") for _ in range(n)]
                        t["image"] = [(tick, i.index()) for tick in ticks]
                        for name in NUMBERS:
                            i.align(4)
                            n = i.take("I")
                            ticks = [i.take("I") for _ in range(n)]
                            i.align(8)
                            values = [i.take("d") for _ in range(n)]
                            t[name] = [(ticks[k], values[k], i.take("B")) for k in range(n)]
                        m["tracks"].append(t)
                    m["cues"] = [(i.take("I"), i.text()) for _ in range(i.take("H"))]
                    a["motions"].append(m)
                s.animations.append(a)
            elif kind in (b"SCOL", b"SLIT"):
                view = i.take("H")
                s.views[view]["color" if kind == b"SCOL" else "light"] = i.rest()
            elif kind == b"xtra":
                s.extras.append((i.text(), i.rest()))
            elif kind[:1].islower():
                s.unknown.append((kind, bytes(data)))
            else:
                raise ValueError(f"chunk {kind.decode()} is not known to this reader")
        return s

    # ------------------------------------------------------------------ writing
    def encode(self):
        file = bytearray(MAGIC + struct.pack("<HHI", 3, 0, 0))

        def chunk(kind, data):
            data, flags = bytes(data), 0
            if kind not in (b"SCOL", b"SLIT") and len(data) >= 64:
                packed = zlib.compress(data, 9)
                if len(packed) < len(data):
                    data, flags = packed, 1
            file.extend(struct.pack("<4sIII", kind, len(data), zlib.crc32(kind + data), flags) + data)
            file.extend(bytes(-len(file) % 8))

        o = Out()
        o.text(self.name), o.text(self.author)
        o.put("If7H", self.version, self.ticks_per_second, len(self.views), len(self.parts), len(self.drawings),
              len(self.palettes), len(self.materials), len(self.looks), len(self.animations))
        chunk(b"HEAD", o.data)
        o = Out()
        for v in self.views:
            o.text(v["id"]), o.text(v["name"])
            o.put("iiIIH", v["x"], v["y"], v["width"], v["height"], len(v["parts"]))
            for part, parent in v["parts"]:
                o.put("H", part), o.index(parent)
        chunk(b"VIEW", o.data)
        o = Out()
        for p in self.parts:
            o.text(p["id"]), o.text(p["name"]), o.put("Bf", p["extra"], p["depth"])
        chunk(b"PART", o.data)
        o = Out()
        for d in self.drawings:
            o.text(d["id"]), o.text(d["name"])
            for place in d["places"]:
                o.put("B", place is not None)
                if place is not None:
                    o.put("4H2f", *place)
        chunk(b"DRAW", o.data)
        o = Out()
        o.put("I", len(self.palettes[0]["colors"]))
        for p in self.palettes:
            o.text(p["id"]), o.text(p["name"])
            o.data += b"".join(bytes(c) for c in p["colors"])
        chunk(b"PALS", o.data)
        o = Out()
        for m in self.materials:
            o.text(m["name"]), o.put("ffHH", m["finish"], m["body"], m["base"], len(m["shades"]))
            o.put(f'{len(m["shades"])}H', *m["shades"])
        chunk(b"MATS", o.data)
        o = Out()
        for v in self.looks:
            o.text(v["id"]), o.text(v["name"]), o.index(v["palette"])
            o.put("H", len(v["replace"]))
            for r in v["replace"]:
                o.put("3H", *r)
            for parts in (v["show"], v["hide"]):
                o.put(f"H{len(parts)}H", len(parts), *parts)
        chunk(b"VARS", o.data)
        if self.schema:
            o = Out()
            o.text(self.schema)
            chunk(b"schm", o.data)
        for a in self.animations:
            o = Out()
            o.text(a["id"]), o.text(a["name"])
            for m in a["motions"]:
                o.put("B", m is not None)
                if m is None:
                    continue
                o.put("3IH", m["length"], *(m["loop"] or (0, 0)), len(m["tracks"]))
                for t in m["tracks"]:
                    o.put("HI", t["part"], len(t["image"]))
                    o.align(4)
                    o.put(f'{len(t["image"])}I', *(tick for tick, _ in t["image"]))
                    for _, drawing in t["image"]:
                        o.index(drawing)
                    for name in NUMBERS:
                        keys = t.get(name, [])
                        o.align(4)
                        o.put(f"I{len(keys)}I", len(keys), *(k[0] for k in keys))
                        o.align(8)
                        o.put(f"{len(keys)}d", *(k[1] for k in keys))
                        o.put(f"{len(keys)}B", *(k[2] for k in keys))
                o.put("H", len(m["cues"]))
                for tick, name in m["cues"]:
                    o.put("I", tick), o.text(name)
            chunk(b"ANIM", o.data)
        for kind, key in ((b"SCOL", "color"), (b"SLIT", "light")):
            for n, v in enumerate(self.views):
                if v[key] is not None:
                    chunk(kind, struct.pack("<H", n) + v[key])
        for path, data in self.extras:
            o = Out()
            o.text(path)
            chunk(b"xtra", o.data + data)
        for kind, data in self.unknown:
            chunk(kind, data)
        chunk(b"IEND", b"")
        file[12:16] = struct.pack("<I", len(file))
        return bytes(file)

    def write(self, path):
        Path(path).parent.mkdir(parents=True, exist_ok=True)
        Path(path).write_bytes(self.encode())

    # ------------------------------------------------------------------ finding and changing
    def find(self, things, wanted):
        """Where the thing with this id is in one of the lists (views, parts, drawings, looks, animations); None if it is not."""
        return next((n for n, t in enumerate(things) if t["id"] == wanted), None)

    def extra(self, path):
        return next((data for p, data in self.extras if p == path), None)

    def set_extra(self, path, data):
        """Put an extra at a path, in place of the one there; None takes it away."""
        self.extras = [(p, d) for p, d in self.extras if p != path] + ([(path, data)] if data is not None else [])

    def set_color_sheet(self, view, width, height, numbers, opacities):
        """Give a view its Color sheet: a color number and an opacity (0 to 255) per pixel, row by row."""
        raw = bytearray(width * height * 4)
        raw[0::4] = bytes(n >> 8 for n in numbers)
        raw[1::4] = bytes(n & 255 for n in numbers)
        raw[2::4] = raw[3::4] = bytes(opacities)
        self.views[view]["color"] = png_write(width, height, 4, 16, bytes(raw))

    def color_sheet(self, view):
        """(width, height, color numbers, opacities) of a view's Color sheet."""
        width, height, raw = png_read(self.views[view]["color"], 4)
        return width, height, [raw[k] << 8 | raw[k + 1] for k in range(0, len(raw), 4)], list(raw[2::4])

    def add_view(self, view):
        """Add a view at the end; every drawing and animation gets an empty place for it. Its index."""
        self.views.append({"color": None, "light": None, "parts": [], **view})
        for d in self.drawings:
            d["places"].append(None)
        for a in self.animations:
            a["motions"].append(None)
        return len(self.views) - 1

    def add_drawing(self, drawing_id, name):
        self.drawings.append({"id": drawing_id, "name": name, "places": [None] * len(self.views)})
        return len(self.drawings) - 1

    def animation(self, animation_id, name):
        """The animation with this id, added at the end if the sprite does not have it."""
        at = self.find(self.animations, animation_id)
        if at is None:
            self.animations.append({"id": animation_id, "name": name, "motions": [None] * len(self.views)})
            at = len(self.animations) - 1
        return self.animations[at]

    def look(self, look_id, name):
        at = self.find(self.looks, look_id)
        if at is None:
            self.looks.append({"id": look_id, "name": name, "palette": None, "replace": [], "show": [], "hide": []})
            at = len(self.looks) - 1
        return self.looks[at]

    def remove(self, views=(), parts=(), drawings=(), colors=0):
        """Take out whole views, parts and drawings (by position), and the last `colors` colors of every
        palette, with everything that is theirs: places, motions, tracks, replacements. An animation left
        with no motion goes too (never the first), and a look that then does nothing. The caller answers
        for nothing that stays naming what goes (a kept track showing a removed drawing shows none)."""
        views, parts, drawings = set(views), set(parts), set(drawings)

        def renumber(count, gone):
            kept = [n for n in range(count) if n not in gone]
            return {old: new for new, old in enumerate(kept)}

        view_at, part_at, drawing_at = renumber(len(self.views), views), renumber(len(self.parts), parts), renumber(len(self.drawings), drawings)
        for v in self.views:
            # a part joined to a removed part is joined to nothing
            order = {old: new for new, old in enumerate(n for n, (p, _) in enumerate(v["parts"]) if p not in parts)}
            v["parts"] = [(part_at[p], order.get(parent)) for p, parent in v["parts"] if p not in parts]
        self.views = [v for n, v in enumerate(self.views) if n in view_at]
        self.parts = [p for n, p in enumerate(self.parts) if n in part_at]
        self.drawings = [d for n, d in enumerate(self.drawings) if n in drawing_at]
        for d in self.drawings:
            d["places"] = [place for n, place in enumerate(d["places"]) if n in view_at]
        for a in self.animations:
            a["motions"] = [m for n, m in enumerate(a["motions"]) if n in view_at]
            for m in a["motions"]:
                if m:
                    m["tracks"] = [t for t in m["tracks"] if t["part"] in part_at]
                    for t in m["tracks"]:
                        t["part"] = part_at[t["part"]]
                        t["image"] = [(tick, drawing_at.get(d)) for tick, d in t["image"]]
        self.animations = [a for n, a in enumerate(self.animations) if n == 0 or any(a["motions"])]
        for look in self.looks:
            had = bool(look["replace"] or look["show"] or look["hide"])
            look["replace"] = [(view_at[v], drawing_at[a], drawing_at[b]) for v, a, b in look["replace"]
                               if v in view_at and a in drawing_at and b in drawing_at]
            look["show"] = [part_at[p] for p in look["show"] if p in part_at]
            look["hide"] = [part_at[p] for p in look["hide"] if p in part_at]
            look["emptied"] = had and not (look["replace"] or look["show"] or look["hide"]) and look["palette"] is None
        self.looks = [{k: v for k, v in look.items() if k != "emptied"} for look in self.looks if not look["emptied"]]
        if colors:
            for p in self.palettes:
                del p["colors"][-colors:]
