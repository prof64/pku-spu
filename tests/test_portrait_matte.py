"""Check small, constructed masks in memory. No model or external assets required."""
from collections import Counter
from pathlib import Path
import tempfile
import unittest

try:
    import numpy as np
    from PIL import Image
except ModuleNotFoundError as exc:
    raise unittest.SkipTest("Portrait tests require numpy and Pillow") from exc

from tools import portrait_matte as matte

BACKGROUND = (120, 200, 216, 255)
INK = (24, 40, 56, 255)
SKIN = (194, 95, 26, 255)
MODEL = {"Normal": [BACKGROUND[:3]]}


def example():
    raw = np.empty((40, 40, 4), np.uint8)
    raw[:] = BACKGROUND
    raw[10:30, 10:30] = INK
    raw[11:29, 11:29] = SKIN
    normal = raw.copy()
    prior = np.ones((40, 40), bool)
    prior[10:30, 10:30] = False
    normal[prior] = 0
    indices = np.zeros((40, 40), int)
    indices[~prior] = 1
    indices[11:29, 11:29] = 2
    return dict(raw=raw, expression="Normal", normal=normal, indices=indices)


class MattingTests(unittest.TestCase):
    def test_fit_counts_species_not_costumes(self):
        with tempfile.TemporaryDirectory() as tmp:
            for i in range(6):
                for costume in ("0001", "0002"):
                    d = Path(tmp) / "portrait" / str(i) / costume
                    d.mkdir(parents=True)
                    Image.fromarray(example()["raw"]).save(d / "Normal.png")
                if i == 4:
                    self.assertNotIn("Normal", matte.fit(tmp))
            self.assertEqual(matte.fit(tmp), {"Normal": [list(BACKGROUND[:3])]})

    def test_solve_two_color_mixture(self):
        face = example()
        mix = np.array(INK) // 2 + np.array(BACKGROUND) // 2
        mix[3] = 255
        for name in ("normal", "raw"):
            face[name][9, 15] = mix
        face["indices"][9, 15] = 3
        _, index, alpha, flags = next(matte.process([face], MODEL))
        self.assertEqual(index[9, 15], 1)
        self.assertLessEqual(abs(int(alpha[9, 15]) - 128), 1)
        self.assertFalse(flags)
        self.assertTrue((alpha[10:30, 10:30] == 255).all())
        self.assertTrue((alpha[:9] == 0).all())
        self.assertEqual(index[15, 15], 2)
        self.assertEqual(face["normal"][9, 15, 3], 255)

    def test_enclosed_background_and_shiny_paint(self):
        face = example()
        face["normal"][14:16, 16:18] = BACKGROUND
        face["raw"][14:16, 16:18] = BACKGROUND
        face["raw_shiny"] = face["raw"].copy()
        face["raw_shiny"][14, 16] = SKIN
        _, _, alpha, _ = next(matte.process([face], MODEL))
        self.assertEqual(alpha[14, 16], 255)
        self.assertEqual(alpha[15, 16], 0)
        self.assertEqual(alpha[14, 15], 255)

    def test_recurring_mark_not_removed(self):
        faces = [example() for _ in range(5)]
        for f in faces:
            f["raw"][10, 13] = f["normal"][10, 13] = BACKGROUND
        for _, _, a, _ in matte.process(faces, MODEL):
            self.assertGreater(a[10, 13], 0)

    def test_palette_quantized_colored_fringe_borrows_dark_ink(self):
        face = example()
        # This saturated fringe is not an exact RGB mixture of ink and sky.
        face["raw"][9, 12:15] = face["normal"][9, 12:15] = (160, 178, 40, 255)
        face["indices"][9, 12:15] = 4
        _, idx, a, _ = next(matte.process([face], MODEL))
        self.assertTrue((idx[9, 12:15] == 1).all())
        self.assertTrue(((a[9, 12:15] > 0) & (a[9, 12:15] < 255)).all())
        self.assertTrue((idx[11:29, 11:29] == 2).all())

    def test_background_in_tapered_gap_even_with_stable_pose(self):
        faces = [example() for _ in range(6)]
        for n, face in enumerate(faces):
            # Four pixels of the old background were kept inside a notch
            # in every expression. Only the color of the plate changes.
            plate = (110 + 2 * n, 177, 155, 255)
            face["raw"][:10] = face["raw"][10:14, 14] = plate
            face["normal"][10:14, 14] = plate
            # A disconnected highlight of the same color must survive.
            face["raw"][22, 18] = face["normal"][22, 18] = plate
        for _, _, a, _ in matte.process(faces, {}):
            self.assertTrue((a[10:14, 14] == 0).all())
            self.assertEqual(a[22, 18], 255)

    def test_unknown_full_frame_left_intact(self):
        f = example()
        f["raw"][:] = f["normal"][:] = INK
        _, idx, alpha, flags = next(matte.process([f], {}))
        self.assertTrue((alpha == 255).all())
        self.assertTrue(np.array_equal(idx, f["indices"]))
        self.assertIn("no reliable background", flags)

    def test_recover_cut_out_ink_and_matching_paint_from_original(self):
        f = example()
        f["normal"][10:15, 13:16] = 0
        f["indices"][10:15, 13:16] = 0
        # A detached dark fleck is not part of the missing stroke.
        f["raw"][0, 1] = INK
        _, idx, a, flags = next(matte.process([f], MODEL))
        self.assertIn("recovered prior cuts", flags)
        self.assertEqual(a[10, 13], 255)
        self.assertEqual(idx[10, 13], 1)
        self.assertEqual(idx[13, 14], 2)
        self.assertEqual(a[0, 1], 0)
        self.assertEqual(f["normal"][10, 13, 3], 0)

    def test_different_shiny_paint_not_used_to_recover_holes(self):
        f = example()
        f["normal"][10, 13] = 0
        f["raw_shiny"] = f["raw"].copy()
        f["raw_shiny"][10, 13] = SKIN
        self.assertIs(matte.restore_ink(f, MODEL), f)

    def test_special_background_may_reuse_dark_ink(self):
        f = example()
        f["expression"] = "Special0"
        f["raw"][9, 10:20] = INK
        self.assertIs(matte.restore_ink(f, {"Special0": MODEL["Normal"]}), f)

    def test_independent_palette_alpha(self):
        f = example()
        shiny = f["raw"].copy()
        shiny[17:20, 7:10] = INK
        f["raw_shiny"] = shiny
        palette = np.array([(0, 0, 0, 255), INK, SKIN], np.uint8)
        extra = []
        idx, opacity, _ = matte.separate_shiny(f, MODEL, f["indices"], f["normal"][..., 3],
                                               [palette, palette], extra)
        added = extra[idx[18, 8] - len(palette)]
        self.assertEqual(added[0, 3], 0)
        self.assertEqual(tuple(added[1]), INK)
        self.assertEqual(opacity[18, 8], 255)
        self.assertEqual(idx[13, 13], 2)
        self.assertEqual(opacity[13, 13], 255)

    def test_boundary_at_other_side_is_not_a_neighbor(self):
        one = np.zeros((40, 40), bool)
        one[0, 0] = True
        self.assertEqual(matte.around(one, True).sum(), 3)
        self.assertFalse(matte.around(one, True)[39, 39])
