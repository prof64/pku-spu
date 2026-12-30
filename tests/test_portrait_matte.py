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
    def test_trace_missing_stripe_only_between_two_known_colors(self):
        # Only the leftmost strip is the sky. A patch of that same
        # color in the face must survive, as must a lone dither seam.
        pair = np.zeros((40, 40), int)
        pair[:10, :5] = 1
        pair[10:20, :5] = pair[24:30, 23:27] = 2
        pair[20:, :5] = 3
        pair[10, 1:5:2] = 1
        pair[19, 1:5:2] = 3
        tone = (pair > 0) * 190
        same = np.ones_like(pair, bool)
        bg = (pair == 1) | (pair == 3)
        flags = []
        checked = matte.check_bands(pair, bg, bg, tone, same, flags)
        self.assertTrue(checked[:, :5].all())
        self.assertFalse(checked[:, 5:].any())
        self.assertIn("check alternating stripe", flags)
        same[19] = False
        self.assertTrue(np.array_equal(matte.check_bands(pair, bg, bg, tone, same, []), bg))

    def test_shared_frame_highlight_must_have_distant_sky_and_matching_paint(self):
        pair = np.zeros((40, 40), int)
        pair[25:, :5] = 1
        pair[:4, 10:15] = pair[8:12, 10:15] = 2
        pair[:2, 11:14] = pair[9:11, 11:14] = 1
        original = np.zeros_like(pair, bool)
        original[25:, :5] = True
        bg = original.copy()
        bg[:2, 11:14] = True
        tone = (pair > 0) * 190
        same = np.ones_like(bg)
        flags = []
        after = matte.check_bands(pair, bg, original, tone, same, flags)
        self.assertTrue(np.array_equal(after, original))
        self.assertIn("check frame highlight", flags)
        pair[8:12, 10:15] = 0
        self.assertTrue(np.array_equal(matte.check_bands(pair, bg, original, tone, same, []), bg))

    def test_shared_sky_in_highlight_and_loop(self):
        f = example()
        # Both regions share the palette and an accent border. The small
        # highlight is a detail. The large hole is open sky inside a loop.
        for source in (f["raw"], f["normal"]):
            source[12:16, 12:17] = (40, 130, 170, 255)
            source[13:15, 13:16] = BACKGROUND
            source[18:28, 12:22] = (40, 130, 170, 255)
            source[19:27, 13:21] = BACKGROUND
            source[20:24, 13:21] = (180, 211, 156, 255)
        f["raw_shiny"] = f["raw"].copy()
        bg = f["normal"][..., 3] == 0
        bg[13:15, 13:16] = bg[19:27, 13:21] = True
        flags = []
        model = {"Normal": [BACKGROUND[:3], (180, 211, 156)]}
        after, _ = matte.check_regions(f, bg, model, flags)
        self.assertFalse(after[13:15, 13:16].any())
        self.assertTrue(after[19:27, 13:21].all())
        self.assertTrue(bg[13:15, 13:16].all())
        self.assertIn("check recovered detail", flags)

    def test_split_palette_separates_a_gap_from_paint(self):
        f = example()
        for source in (f["raw"], f["normal"]):
            source[15:21, 15:21] = INK
            source[16:20, 16:20] = SKIN
            source[16, 16:18] = BACKGROUND
        bg = f["normal"][..., 3] == 0
        twin = f["raw"].copy()
        twin[16:20, 16:20] = BACKGROUND
        # The same regular colors are used on either side of the line.
        for source in (f["raw"], f["normal"]):
            source[17, 17] = source[23, 23] = (141, 79, 37, 255)
        original, _ = matte.check_regions(f, bg, MODEL, [])
        self.assertTrue(np.array_equal(original, bg))
        flags = []
        after, _ = matte.check_regions(dict(f, raw_shiny=twin), bg, MODEL, flags)
        self.assertTrue(after[16:20, 16:20].all())
        self.assertEqual(after.sum() - bg.sum(), 16)
        self.assertIn("check enclosed gaps", flags)

    def test_single_bright_dot_is_not_a_large_highlight(self):
        f = example()
        for source in (f["raw"], f["normal"]):
            source[16:19, 17:20] = (255, 243, 197, 255)
            source[17, 18] = BACKGROUND
        bg = f["normal"][..., 3] == 0
        bg[17, 18] = True
        f["raw_shiny"] = f["raw"].copy()
        after, _ = matte.check_regions(f, bg, MODEL, [])
        self.assertTrue(after[17, 18])

    def test_two_pixel_tint_only_when_supported_on_other_edges(self):
        f = example()
        # A narrow opening has a thick tint between it and the line.
        # Only one of the tints also occurs along the exposed contour.
        tint = (101, 158, 210, 255)
        for source in (f["raw"], f["normal"]):
            source[12:17, 12:19] = INK
            source[14, 14:16] = BACKGROUND
            source[14, 16] = tint
            source[14, 12] = (97, 151, 199, 255)
            source[10, 20:25] = tint
        f["raw_shiny"] = f["raw"].copy()
        f["raw_shiny"][(f["raw"] == tint).all(-1)] = (182, 161, 87, 255)
        f["raw_shiny"][14, [12, 15]] = SKIN
        bg, extra = matte.check_regions(f, f["normal"][..., 3] == 0, MODEL, [])
        self.assertTrue(bg[14, 14])
        self.assertTrue(extra[14, 16])
        self.assertFalse(extra[14, 12])
        # Two-step sampling must not bleed into any other interior pixel.
        _, a = matte.unmix(f, bg, extra)
        self.assertTrue(0 < a[14, 16] < 255)
        self.assertEqual(a[14, 12], 255)

    def test_band_must_not_seed_from_a_solid_two_tone_marking(self):
        other = (180, 211, 156, 255)
        model = {"Normal": [BACKGROUND[:3], other[:3]]}
        faces = [example() for _ in range(4)]
        for f in faces:
            f["drawing"] = "portrait"
            f["raw"][:, :5] = other
            for source in (f["normal"], f["raw"]):
                source[10:17, 13:18] = BACKGROUND
                source[19:26, 19:27] = INK
                source[20:25, 20:23] = BACKGROUND
                source[20:25, 23:26] = other
            f["raw_shiny"] = f["raw"].copy()
        _, _, alpha, _ = next(matte.process(faces, model))
        self.assertTrue((alpha[10:17, 13:18] == 0).all())
        self.assertTrue((alpha[20:25, 20:26] == 255).all())

    def test_paired_pinholes_near_outline_and_isolated_dot(self):
        f = example()
        for source in (f["raw"], f["normal"]):
            source[11:15, 12:20] = INK
            source[11, [13, 15, 18]] = BACKGROUND
        f["raw_shiny"] = f["raw"].copy()
        after, _ = matte.check_regions(f, f["normal"][..., 3] == 0, MODEL, [])
        self.assertTrue(after[11, 13] and after[11, 15])
        self.assertFalse(after[11, 18])

    def test_pale_rim_must_agree_in_both_looks(self):
        f = example()
        raw = f["raw"]
        raw[9, [12, 18]] = (127, 204, 217, 255)
        twin = raw.copy()
        twin[9, 18] = SKIN
        bg = f["normal"][..., 3] == 0
        bg[9, [12, 18]] = False
        after = matte.trim_rim(raw, twin, bg)
        self.assertTrue(after[9, 12])
        self.assertFalse(after[9, 18])
        self.assertFalse(after[10:30, 10:30].any())

    def test_diagonal_touch_does_not_merge_areas_or_wrap_at_edge(self):
        mask = np.zeros((40, 40), bool)
        mask[0, [0, 1, 39]] = mask[1, 2] = True
        self.assertEqual(sorted(a.sum() for a in matte.regions(mask)), [1, 1, 2])
        self.assertEqual(mask.sum(), 4)

    def test_connected_band_inside_stable_pose_stops_at_dark_boundary(self):
        faces = [example() for _ in range(4)]
        for f in faces:
            f["drawing"] = "portrait"
            f["raw"][10:17, 13:18] = f["normal"][10:17, 13:18] = BACKGROUND
            f["raw"][20, 20] = f["normal"][20, 20] = BACKGROUND
        for _, _, a, flags in matte.process(faces, MODEL):
            self.assertIn("check remaining sky bands", flags)
            self.assertEqual(a[16, 14], 0)
            self.assertGreater(a[20, 20], 0)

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
