"""Check the read-only portrait adapter without requiring a PMD checkout."""
from hashlib import sha256
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

try:
    import numpy as np
    from tools import portrait_inputs as inputs
except ModuleNotFoundError as exc:
    if exc.name not in ("numpy", "PIL"):
        raise
    raise unittest.SkipTest("Portrait checking requires numpy and Pillow") from exc


class PortraitInputsTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.form = {"name": "", "subgroups": {"0000": {"subgroups": {"0002": {"name": "Female"}}}}}

    @staticmethod
    def _array(color):
        data = np.zeros((40, 40, 4), np.uint8)
        data[1, 1] = (*color, 255)
        return data

    def _image(self, name, data):
        path = self.root / "portrait" / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(inputs.pmd.png_write(40, 40, 6, 8, data.tobytes()))

    def test_actual_library_decodes_all_placed_faces_and_indices(self):
        path = Path(__file__).resolve().parents[1] / "gen1/0001-bulbasaur.spu"
        sprite = inputs.Sprite.read(path)
        faces = inputs._placed(sprite)
        self.assertIn("portrait-happy", faces)
        self.assertIn("portrait", faces)
        for face in faces.values():
            self.assertEqual(face["indices"].shape, (40, 40))
            for look in ("normal", "shiny"):
                self.assertEqual(face[look].shape, (40, 40, 4))
                self.assertEqual(face[look].dtype, np.uint8)
                self.assertTrue(face[look][..., 3].any())

    def test_approval_and_selection(self):
        approved = dict(id="gen1/0002-example", number=2, name="Example", file="gen1/0002-example.spu")
        source = dict(approved, file="sources/gen1/0002-example.spu")
        other = dict(id="gen1/0003-other", name="Other", number=3, file="sources/gen1/0003-other.spu")
        (self.root / "sources").mkdir()
        (self.root / "sources/index.json").write_text(json.dumps({"sprites": [other, source]}))
        (self.root / "index.json").write_text(json.dumps({"sprites": [approved]}))
        (self.root / "tracker.json").write_text(json.dumps({"0002": {"subgroups": {"0000": self.form}}}))
        with patch.object(inputs, "_faces", return_value=[]) as faces:
            rows = list(inputs.load_faces(self.root, self.root, only={approved["id"]}))
            self.assertEqual(rows, [(approved, [])])
            faces.assert_called_once_with(self.root, self.root / approved["file"], [("0002", "0000", self.form)])

    def test_female_and_shiny_are_joined_by_folder_and_expression(self):
        normal, shiny = self._array((1, 2, 3)), self._array((6, 7, 8))
        raw = normal.copy()
        raw[0, 0] = (2, 2, 2, 255)  # backdrop missing from the current drawing
        self._image("0002/Normal.png", raw)
        self._image("0002/0000/0001/Normal.png", shiny)
        self._image("0002/Special0.png", normal)
        self._image("0002/0000/0000/0002/Normal.png", normal)
        current = {"portrait": dict(normal=normal, shiny=shiny),
                   "portrait-special-0": dict(normal=normal, shiny=normal),
                   "portrait-female": dict(normal=normal, shiny=normal)}
        base, special, female = inputs._match(self.root, current, "0002", "0000", self.form)
        self.assertEqual(base["shiny_path"], "portrait/0002/0000/0001/Normal.png")
        np.testing.assert_array_equal(base["raw"], raw)
        np.testing.assert_array_equal(base["raw_shiny"], shiny)
        self.assertEqual(special["expression"], "Special0")
        self.assertEqual(female["path"], "portrait/0002/0000/0000/0002/Normal.png")
        self.assertIsNone(female["raw_shiny"])
        self.assertIsNone(female["shiny_path"])
        shiny[1, 1, 0] += 1
        with self.assertRaisesRegex(ValueError, "1 shiny pixels differ"):
            inputs._match(self.root, current, "0002", "0000", self.form)

    def test_reviewed_source_and_placed_art_are_both_bound(self):
        raw = self._array((71, 152, 34))
        self._image("0002/Normal.png", raw)
        normal = raw.copy()
        normal[1, 1] = (30, 40, 50, 153)
        shiny = self._array((88, 153, 51))
        placed = dict(normal=normal, shiny=shiny, drawing="portrait")
        path = "portrait/0002/Normal.png"
        source = sha256((self.root / path).read_bytes()).hexdigest()
        hashes = {k: sha256(placed[k].tobytes()).hexdigest() for k in ("normal", "shiny")}
        entry = dict(drawing="portrait", inputs={path: source}, rgba_sha256=hashes)
        record = dict(version=7, drawings=[entry])
        target = self.root / "fixture.spu"

        def read(**kw):
            return inputs._faces(self.root, target, [("0002", "0000", self.form)], **kw)

        with patch.object(inputs.Sprite, "read") as reader, patch.object(inputs, "_placed") as decode:
            reader.return_value.extra.side_effect = lambda key: (
                json.dumps(record) if key == "portrait-matte.json" else None)
            decode.side_effect = lambda _: {"portrait": placed}
            self.assertEqual(read(), [])
            face, = read(include_reviewed=True)
            np.testing.assert_array_equal(face["raw"], raw)
            np.testing.assert_array_equal(face["normal"], normal)
            record["drawings"] = []
            with self.assertRaisesRegex(ValueError, "incomplete"):
                read()
            record["drawings"] = [entry, entry]
            with self.assertRaisesRegex(ValueError, "unexpected review"):
                read()
            record["drawings"] = [entry]
            shiny[1, 1, 3] -= 1
            with self.assertRaisesRegex(ValueError, "previously reviewed portrait shiny"):
                read()
            shiny[1, 1, 3] += 1
            self._image("0002/Normal.png", normal)
            with self.assertRaisesRegex(ValueError, "PMD sources have changed"):
                read(include_reviewed=True)

    def test_bulbasaur_retains_both_the_raw_and_recolored_pixels(self):
        raw = self._array((73, 153, 72))
        guide = self._array((73, 153, 198))
        self._image("0001/Normal.png", raw)
        self._image("0001/0001/Normal.png", guide)
        normal, _ = inputs.pmd.pmd_bulbasaur_portrait(raw, None, guide)
        current = {"portrait": dict(normal=normal, shiny=normal)}
        face, = inputs._match(self.root, current, "0001", "0000", self.form)
        np.testing.assert_array_equal(face["raw"], raw)
        np.testing.assert_array_equal(face["normal"], normal)
        self.assertFalse(np.array_equal(face["normal"], face["raw"]))
