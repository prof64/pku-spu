"""Read existing SPUs and exercise changes in memory only."""
import copy
from hashlib import sha256
from pathlib import Path
import unittest

from tools.components import components, key
from tools.spufile import Sprite, png_read, png_write

ROOT = Path(__file__).resolve().parents[1]


class ComponentsTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.original = Sprite.read(ROOT / "gen1/0025-pikachu.spu")
        cls.before = components(cls.original)

    def setUp(self):
        self.sprite = copy.deepcopy(self.original)

    def changed(self):
        now = components(self.sprite)
        return {k for k in self.before.keys() | now.keys() if self.before.get(k) != now.get(k)}

    def test_artwork_dependencies_and_evidence(self):
        c = self.before
        for row in c.values():
            for field in ("dependencies", "evidence"):
                for path in row.get(field, ()):
                    self.assertIn(path, c)
        self.assertEqual(key("extra", "a/b%"), "extra/a%2Fb%25")
        self.assertEqual(c["drawing/portrait/portrait-angry"]["evidence"], ["extra/import%2Fpmd-collab.json"])
        self.assertIn("drawing/portrait/portrait-angry", c["look/angry"]["dependencies"])
        self.assertIn("palette/shiny", c["look/shiny"]["dependencies"])
        self.assertIn("extra/gen5%2F02.bin", c["view/battle-front"]["evidence"])
        self.assertIn("extra/gen5%2F11.bin", c["view/battle-back"]["evidence"])
        self.assertIn("view/battle-front", c["drawing/battle-front/atama"]["dependencies"])
        self.assertEqual(c["animation/battle-front/attack"]["section"], "animation")
        self.assertEqual(c["animation/map-down/attack"]["section"], "map")
        self.assertIn("layer/map-down/map", c["animation/map-down/attack/map"]["dependencies"])
        self.assertTrue(any("lighting/battle-front/atama" in item.get("dependencies", ())
                            for path, item in c.items() if path.startswith("animation/battle-front/")))

    def test_referenced_blank_slot_and_escaped_id(self):
        s = self.sprite
        at = s.find(s.views, "portrait")
        empty = s.add_drawing("test/empty", "Empty")
        s.animations[0]["motions"][at]["tracks"][0]["image"] = [(0, empty)]
        c = components(s)
        blank = "drawing/portrait/test%2Fempty"
        self.assertIn(blank, c["animation/portrait/idle/portrait"]["dependencies"])
        self.assertTrue(c[blank]["empty"])

    def test_sources_without_standard_credits(self):
        sprite = Sprite.read(ROOT / "sources/tandor/152-colarva-back-extra.spu")
        c = components(sprite)
        self.assertIn("extra/uranium-source.json", c["info"]["evidence"])
        source = "source/Graphics/Battlers/152bs.png"
        self.assertEqual(c[key("extra", source)]["sha256"], sha256(sprite.extra(source)).hexdigest())

    def test_independent_palette_light_and_pixels(self):
        s = self.sprite
        s.palettes[1]["colors"][1] = (1, 2, 3, 255)
        view = s.views[0]
        x, y, *_ = s.drawings[0]["places"][0]
        for channel, kind, depth in (("color", 4, 16), ("light", 6, 8)):
            w, h, raw = png_read(view[channel], 4)
            pixels = bytearray(raw)
            offset = 4 * (y * w + x)
            if channel == "color":
                pixels[offset + 2] ^= 255
                pixels[offset + 3] ^= 255
            else:
                pixels[offset + 3] ^= 1
            view[channel] = png_write(w, h, kind, depth, pixels)
        self.assertEqual(self.changed(), {"palette/shiny", "lighting/battle-front/atama", "drawing/battle-front/atama"})

    def test_atlas_repacking_and_journal_do_not_count_as_new_art(self):
        s = self.sprite
        i = s.find(s.views, "portrait")
        w, h, raw = png_read(s.views[i]["color"], 4)
        s.views[i]["color"] = png_write(w, h + 1, 4, 16, bytes(w * 4) + raw)
        for d in s.drawings:
            if d["places"][i]:
                x, y, *rest = d["places"][i]
                d["places"][i] = (x, y + 1, *rest)
        s.set_extra("provenance.json", b'{"version":1,"events":[]}')
        self.assertEqual(self.changed(), set())
        s.set_extra("credits.json", b'{"credits":[]}')
        self.assertEqual(self.changed(), {"extra/credits.json"})

    def test_reordering_drawings_preserves_incoming_references(self):
        s = self.sprite
        s.drawings.reverse()
        last = len(s.drawings) - 1
        for a in s.animations:
            for m in a["motions"]:
                for track in m["tracks"] if m else []:
                    track["image"] = [(t, last - i if i is not None else None) for t, i in track["image"]]
        for look in s.looks:
            look["replace"] = [(v, last - a, last - b) for v, a, b in look["replace"]]
        self.assertEqual(self.changed(), set())

    def test_changes_to_parent_timing_and_track(self):
        s = self.sprite
        layers = s.views[0]["parts"]
        i = next(i for i, (_, parent) in enumerate(layers) if parent is not None)
        part, _ = layers[i]
        layers[i] = (part, None)
        m = s.animations[0]["motions"][0]
        m["length"] += 1
        track = m["tracks"][0]
        track["opacity"] = [(0, 0.5, 0)]
        self.assertEqual(self.changed(), {
            key("layer", "battle-front", s.parts[part]["id"]),
            "animation/battle-front/idle",
            key("animation", "battle-front", "idle", s.parts[track["part"]]["id"]),
        })
