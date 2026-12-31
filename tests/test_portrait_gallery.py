"""Local comparison data must contain the exact source, earlier and saved pixels."""
import base64
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

try:
    import numpy as np
    from tools import portrait_gallery as gallery
    from tools import portrait_review as review
    from tools.spufile import png_read
except ModuleNotFoundError as error:
    if error.name not in ("numpy", "PIL"):
        raise
    raise unittest.SkipTest("Portrait tests require numpy and Pillow") from error


class Gallery(unittest.TestCase):
    def test_every_pixel_and_both_palettes_share_the_correct_row(self):
        grid = np.random.default_rng(12).integers(0, 256, size=(3, 3, 2, 40, 40, 4), dtype=np.uint8)
        w, h, data = png_read(gallery.raster(grid), 4)
        self.assertEqual((w, h), (240, 120))
        image = np.frombuffer(data, np.uint8).reshape(h, w, 4)
        for i in range(3):
            for col in range(6):
                tile = image[i*40:(i+1)*40, col*40:(col+1)*40]
                np.testing.assert_array_equal(tile, grid[i, col//2, col%2])
        with self.assertRaises(ValueError):
            gallery.raster(grid[:, :, :1])

    def test_marks_separate_small_voids_from_diagonal_openings_and_the_edge(self):
        ink = np.ones((40, 40), bool)
        ink[3, 4] = ink[0, 15] = False
        ink[22:26, 2:7] = False
        ink[:3, 32] = ink[3, 33] = False
        flags = gallery.details(np.arange(1600).reshape(40, 40), ink)
        self.assertEqual(np.argwhere(flags["tiny_gaps"]).tolist(), [[3, 4]])
        self.assertEqual(np.argwhere(flags["diagonal_gaps"]).tolist(), [[3, 33]])
        self.assertFalse(flags["flat_cuts"].any())

    def test_paired_color_prevents_a_false_seam_except_on_a_redrawn_shiny(self):
        ink = np.ones((2, 40, 40), bool)
        ink[:, 7, 4] = False
        art = np.zeros((2, 40, 40, 4), np.uint8)
        art[1, 7, 4, 1] = 233
        flags = gallery.detail_flags(art, ink)
        self.assertNotIn("flat_cuts", flags)
        self.assertEqual(flags["tiny_gaps"], [[284], [284]])
        with patch.object(review.model, "separate", return_value=True):
            independent = gallery.detail_flags(art, ink)
        self.assertEqual(independent["flat_cuts"], [[244, 283, 284, 285, 324], []])
        ink[0] = True
        self.assertEqual(gallery.detail_flags(art, ink)["tiny_gaps"], [[], [284]])

    def test_changed_candidate_is_rejected_before_reading_it(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder, "changed.bin")
            path.write_bytes(b"not the reviewed file")
            with self.assertRaisesRegex(ValueError, "candidate changed"):
                gallery.candidate(path, {"sha256": "0"*64}, {"id": "test"}, [], "binding")

    def test_historical_comparison_requires_the_exact_recorded_input(self):
        row = dict(id="gen1/test", file="gen1/test.spu")
        receipt = dict(version=review.VERSION, input="sources/gen1/test.spu", input_sha256=review.digest(b"old"))
        with patch.object(review.provenance, "git", return_value=b"old") as git, \
             patch.object(gallery.Sprite, "parse", return_value="old sprite"), \
             patch.object(review.inputs, "_placed", return_value={"portrait": {}}) as placed:
            self.assertEqual(gallery.earlier(row, receipt, "abc"), {"portrait": {}})
            git.assert_called_once_with("cat-file", "blob", "abc:sources/gen1/test.spu")
            placed.assert_called_once_with("old sprite")
            with self.assertRaisesRegex(ValueError, "baseline differs"):
                gallery.earlier(row, dict(receipt, input_sha256="wrong"), "abc")
            with self.assertRaisesRegex(ValueError, "original input"):
                gallery.earlier(row, dict(receipt, input="gen1/other.spu"), "abc")

    def test_historical_gallery_uses_the_old_pixels_and_keeps_selection_history(self):
        art = np.full((2, 40, 40, 4), 255, dtype=np.uint8)
        old = art.copy()
        old[:, 4, 8] = 0
        row = dict(id="gen1/test", file="gen1/test.spu", number=1, name="Test")
        receipt = dict(input="sources/gen1/test.spu", input_sha256="old", previous_matte={"selection": True})
        f = dict(drawing="portrait", expression="Normal", normal=art[0], shiny=art[1],
                 raw=art[0], raw_shiny=art[1])
        previous = {"portrait": dict(normal=old[0], shiny=old[1])}
        items = {"portrait": dict(preserve_selection=False)}
        with tempfile.TemporaryDirectory() as folder, \
             patch.object(gallery, "earlier", return_value=previous), \
             patch.object(review, "source", return_value=(None, "new", None, None, receipt)), \
             patch.object(gallery, "candidate", return_value=(items, {"portrait": art})) as read:
            output = Path(folder, "saved.png")
            entry = gallery.entry(row, [f], None, "rev", True, output, baseline="abc")
            self.assertTrue(entry["drawings"][0]["selected"])
            self.assertEqual(entry["drawings"][0]["counts"], [[1, 0, 0], [1, 0, 0]])
            self.assertEqual(output.read_bytes(), gallery.raster([[art, old, art]]))
            self.assertEqual(read.call_args.args[2]["file"], receipt["input"])
            self.assertEqual(read.call_args.args[-1], "old")

    def test_gallery_preserves_paths_and_flags_without_interpreting_markup(self):
        row = dict(id="gen4/test", number=433, name="Test </script> ' &")
        art = np.full((2, 40, 40, 4), 255, dtype=np.uint8)
        before = art.copy()
        before[0, 6, 5] = 0
        mask = np.zeros(art.shape[:-1], bool)
        mask[1, 10, 12] = True
        f = dict(drawing="portrait", expression="Normal", normal=before[0], shiny=before[1],
                 raw=art[0], raw_shiny=art[1])
        item = dict(preserve_selection=False, inspection={"uncertain": review.pack(mask)})
        with tempfile.TemporaryDirectory() as folder, \
             patch.object(review.inputs.pmd, "revision", return_value="x"), \
             patch.object(review.inputs, "load_faces", return_value=[(row, [f])]), \
             patch.object(review, "source", return_value=(None, "binding", None, None, {})), \
             patch.object(gallery, "candidate", return_value=({"portrait": item}, {"portrait": art})):
            dest = Path(folder, "output")
            gallery.build(Path(folder, "src"), dest, [{"id": row["id"], "file": "unused"}], saved=True)
            html = (dest / "index.html").read_text()
            self.assertNotIn(row["name"], html)
            data = json.loads(html.split('id="database" type="application/json">')[1].split("</script>")[0])
            entry, = data["entries"]
            self.assertEqual(row["name"], entry["name"])
            self.assertTrue((dest / "images" / entry["file"]).is_file())
            pose, = entry["drawings"]
            self.assertEqual(pose["counts"], [[1, 0, 0], [0, 0, 0]])
            bits = [base64.b64decode(s) for s in pose["flags"]["uncertain"]]
            self.assertEqual(b"".join(bits), np.packbits(mask).tobytes())
