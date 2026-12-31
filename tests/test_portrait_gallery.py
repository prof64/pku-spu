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

    def test_frame_gaps_never_join_the_opposite_edge(self):
        ink = np.ones((40, 40), bool)
        ink[12, 39] = False
        ink[13:20, :10] = False
        ink[30, 0] = False
        code = np.ones((40, 40), int)
        code[30, 0] = 2  # Never seen on the foreground.
        flags = gallery.details(code, ink)
        self.assertEqual(np.argwhere(flags["edge_gaps"]).tolist(), [[12, 39]])
        self.assertFalse(flags["tiny_gaps"].any())

    def test_flecks_exclude_the_tip_of_an_attached_stroke(self):
        ink = np.eye(40, dtype=bool)
        ink[10, 24] = ink[11, 23] = ink[20, 35] = True
        flags = gallery.details(ink, ink)
        self.assertEqual(np.argwhere(flags["flecks"]).tolist(), [[10, 24], [11, 23], [20, 35]])

    def test_shifted_strokes_point_to_the_original_pose_only_in_the_matching_look(self):
        art = np.full((2, 3, 2, 40, 40, 4), 255, np.uint8)
        art[0, 0, :, 4:18, 4:18, :3] = 60
        art[1, 0, :, 6:20, 3:17, :3] = 67
        art[0, 0, :, 12, 11, :3] = 230
        art[1, 0, 0, 14, 10, :3] = 233
        art[0, 2, :, 12, 11, 3] = 0
        # A matching area of empty light background offers no evidence.
        art[0, 2, :, 27, 25, 3] = 0
        rows = [{"flags": {}}, {"flags": {}}]
        with patch.object(review.consistency, "_offsets", return_value=[(1, 2, -1)]):
            gallery.compare_poses(art, rows)
        self.assertEqual(rows[0]["flags"]["matching_strokes"], [[491], []])
        self.assertEqual(rows[0]["matches"], [{491: [1, 2, -1]}, {}])
        self.assertNotIn("matches", rows[1])
        # A faint antialiased pixel is too weak a reference.
        art[1, 2, 0, 14, 10, 3] = 55
        self.assertFalse(gallery.matching_strokes(art[:, 0, 0], art[:, 2, 0, ..., 3])[0])

    def test_palette_changes_in_an_enclosed_detail_require_corroboration(self):
        art = np.full((5, 40, 40, 4), 255, np.uint8)
        art[:, 9:25, 9:25, :3] = 50
        art[:, 15:18, 16:18, :3] = [245, 216, 99]
        art[1:3, 15:18, 16:18, :3] = [127, 188, 210]
        alpha = np.full((5, 40, 40), 255, np.uint8)
        alpha[[0, 3, 4], 15:18, 16:18] = 0
        found = gallery.matching_strokes(art[:3], alpha[:3])[0]
        self.assertEqual(set(found), {616, 617, 656, 657, 696, 697})
        self.assertTrue(all(ref[0] in (1, 2) for ref in found.values()))
        self.assertFalse(gallery.matching_strokes(art, alpha)[0])
        with patch.object(review.consistency, "_offsets", return_value=[(1, 0, 0)] * 2):
            self.assertFalse(gallery.matching_strokes(art[:3], alpha[:3])[0])
        # A recolored patch at the frame is not an enclosed detail.
        alpha[:, :15, 16] = 0
        self.assertFalse(gallery.matching_strokes(art[:3], alpha[:3])[0])

    def test_clipped_tip_must_continue_the_same_swatch_in_both_poses(self):
        art = np.full((2, 40, 40, 4), 255, np.uint8)
        art[:, :8, 9:21, :3] = 80
        art[0, :4, 12:15, :3] = [254, 230, 121]
        art[1, :4, 12:15, :3] = [247, 210, 79]
        alpha = np.full((2, 40, 40), 255, np.uint8)
        alpha[0, 0, 12:15] = 0
        with patch.object(review.consistency, "_offsets", return_value=[(1, 0, 0)]):
            self.assertEqual(gallery.matching_strokes(art, alpha)[0],
                             {i: [1, 0, 0] for i in (12, 13, 14)})
            # The reference must have a visible continuation into the drawing.
            alpha[1, 1:3, 12:15] = 0
            self.assertFalse(gallery.matching_strokes(art, alpha)[0])
            alpha[1] = 255
            art[1, 1:3, 12:15, :3] = [246, 210, 79]
            self.assertFalse(gallery.matching_strokes(art, alpha)[0])
            art[1, 1:3, 12:15, :3] = [247, 210, 79]
            # A changed contour cannot confirm the tip.
            art[1, 2:6, 15:19, :3] = 210
            self.assertFalse(gallery.matching_strokes(art, alpha)[0])

    def test_opening_in_a_shifted_pose_requires_sky_and_local_ink(self):
        art = np.full((2, 3, 2, 40, 40, 4), 255, np.uint8)
        art[0, 0, :, 4:18, 4:18, :3] = 60
        art[1, 0, :, 6:20, 3:17, :3] = 67
        # White ink is used in both looks. Only the regular color appears
        # elsewhere as background in this drawing.
        art[0, 0, :, 12, 11, :3] = 255
        art[0, 0, 1, 12, 11, :3] = 245
        art[1, 0, :, 14, 10, :3] = [148, 214, 220]
        art[0, 2, :, 0, :, 3] = 0
        art[1, 2, :, 14, 10, 3] = 0
        art[1, 2, :, 24, 24, 3] = 0  # No matching ink here.
        rows = [{"flags": {}}, {"flags": {}}]
        with patch.object(review.consistency, "_offsets", return_value=[(1, 2, -1)]):
            gallery.compare_poses(art, rows)
            self.assertEqual(rows[0]["flags"]["matching_gaps"], [[491], []])
            self.assertEqual(rows[0]["openings"], [{491: [1, 2, -1]}, {}])
            self.assertNotIn("openings", rows[1])
            art[0, 2, :, 12, 11, 3] = 64  # A soft edge.
            self.assertFalse(gallery.matching_gaps(art[:, 0, 0], art[:, 2, 0, ..., 3])[0])
            art[0, 2, :, 12, 11, 3] = 255
            art[1, 2, :, 14, 10, 3] = 64
            self.assertFalse(gallery.matching_gaps(art[:, 0, 0], art[:, 2, 0, ..., 3])[0])

    def test_openings_can_reveal_sky_without_an_exposed_sample(self):
        pictures = np.full((5, 40, 40, 4), 255, np.uint8)
        alpha = np.full((5, 40, 40), 255, np.uint8)
        pictures[:, 12:25, 12:25, :3] = 46
        pictures[:, 16:19, 17, :3] = [120, 202, 224]
        pictures[1:3, 16:19, 17, :3] = [236, 165, 180]
        alpha[1:3, 16:19, 17] = 0
        self.assertFalse(np.any(alpha[0] == 0))
        # No sky sample in the candidate. Both references show the gap.
        found = gallery.matching_gaps(pictures[:3], alpha[:3])[0]
        self.assertEqual(set(found), {657, 697, 737})
        self.assertTrue(all(ref[0] in (1, 2) for ref in found.values()))
        # The same reference must not vote twice, and two corroborating
        # painted poses cancel two votes for a gap.
        with patch.object(review.consistency, "_offsets", return_value=[(1, 0, 0), (1, 0, 0)]):
            self.assertFalse(gallery.matching_gaps(pictures[:3], alpha[:3])[0])
        self.assertFalse(gallery.matching_gaps(pictures, alpha)[0])
        alpha[1:3, 16, 17] = 255
        self.assertFalse(gallery.matching_gaps(pictures[:3], alpha[:3])[0])

    def test_local_opening_moves_independently_of_whole_pose(self):
        pictures = np.full((2, 40, 40, 4), 255, np.uint8)
        alpha = np.zeros((2, 40, 40), np.uint8)
        for i, y, x in ((0, 8, 9), (1, 10, 12)):
            alpha[i, y - 2:y + 4, x - 2:x + 3] = 255
            pictures[i, y - 2:y + 4, x - 2:x + 3, :3] = 32
            pictures[i, y, x, :3] = 255
        alpha[1, 10, 12] = 0
        # Most of the face is stationary. Its offset misses the gap.
        with patch.object(review.consistency, "_offsets", return_value=[(1, 0, 0)]):
            found = gallery.matching_gaps(pictures, alpha)
            self.assertEqual(found, [{329: [1, 2, 3]}, {}])
            alpha[1, 10, 12] = 125
            self.assertEqual(gallery.matching_gaps(pictures, alpha), [{}, {}])
            alpha[1, 10, 12] = 0
            pictures[1, 8:14, 10:15, :3] = 98
            self.assertEqual(gallery.matching_gaps(pictures, alpha), [{}, {}])

    def test_solid_background_change_inside_a_moving_outline(self):
        art = np.full((2, 3, 2, 40, 40, 4), 255, np.uint8)
        pictures, alpha = art[:, 0], art[:, 2, ..., 3]
        alpha[:] = 0
        for i, y, x in ((0, 8, 9), (1, 10, 12)):
            alpha[i, :, y-2:y+4, x-2:x+3] = 255
            pictures[i, :, y-2:y+4, x-2:x+3, :3] = 32
            pictures[i, :, y, x, :3] = [255, 255, 255] if i == 0 else [221, 153, 178]
        rows = [{"flags": {}}, {"flags": {}}]
        gallery.compare_poses(art, rows)
        self.assertEqual(rows[0]["flags"]["changing_colors"], [[329], [329]])
        self.assertEqual(rows[0]["shifts"], {329: [1, 2, 3]})
        self.assertEqual(rows[1]["shifts"], {412: [0, -2, -3]})
        # A change in shiny ink, a nearly identical shade or no visible
        # background swatch in either pose must not trigger this check.
        pictures[1, 1, 10, 12, :3] = 99
        self.assertEqual(gallery.changing_colors(pictures, alpha), [{}, {}])
        pictures[1, :, 10, 12, :3] = 252
        self.assertEqual(gallery.changing_colors(pictures, alpha), [{}, {}])
        pictures[1, :, 10, 12, :3] = [221, 153, 178]
        pictures[0, :, 8, 9, :3] = [102, 181, 244]
        self.assertEqual(gallery.changing_colors(pictures, alpha), [{}, {}])
        pictures[0, :, 8, 9, :3] = 255
        alpha[1, 1, 10, 12] = 0
        self.assertEqual(gallery.changing_colors(pictures, alpha), [{}, {}])

    def test_missed_gradient_can_match_the_sky_only_in_the_second_palette(self):
        art = np.zeros((1, 3, 2, 40, 40, 4), np.uint8)
        pictures, opacity = art[:, 0], art[:, 2, ..., 3]
        pictures[..., :3] = [239, 95, 103]
        pictures[0, 0, 0, :3, :3] = [239, 71, 71]
        opacity[0, :, 0, :3] = 255
        # Even a single pose can contain an offset gradient step.
        rows = [{"flags": {}}]
        gallery.compare_poses(art, rows)
        self.assertEqual(rows[0]["flags"]["gradient_bands"], [[0, 1, 2]] * 2)
        # A widely reused paint, a different shiny outline and an isolated
        # highlight do not give the same evidence.
        self.assertFalse(gallery.gradient_bands(pictures.repeat(3, 0), opacity.repeat(3, 0)).any())
        with patch.object(review.model, "separate", return_value=True):
            self.assertFalse(gallery.gradient_bands(pictures, opacity).any())
        opacity[0, :, 0, 1:3] = 0
        self.assertFalse(gallery.gradient_bands(pictures, opacity).any())
        # A second rare dither color inside the frame corroborates the tip.
        pictures[0, :, 1, 0, :3] = [239, 94, 102]
        opacity[0, :, 1, 0] = 255
        self.assertEqual(np.flatnonzero(gallery.gradient_bands(pictures, opacity)).tolist(), [0, 40])

    def test_partial_recolor_finds_a_second_use_of_the_body_color(self):
        art = np.zeros((1, 3, 2, 40, 40, 4), np.uint8)
        pictures, alpha = art[:, 0], art[:, 2, ..., 3]
        pictures[..., :3] = [130, 180, 240]
        pictures[0, :, :2, :2, :3] = [239, 205, 15]
        pictures[0, 0, 7:14, 5:14, :3] = [239, 205, 15]
        pictures[0, 1, 7:14, 5:14, :3] = [55, 32, 160]
        alpha[0, :, :2, :2] = alpha[0, :, 7:14, 5:14] = 255
        rows = [{"flags": {}}]
        gallery.compare_poses(art, rows)
        self.assertEqual(rows[0]["flags"]["split_palettes"], [[0, 1, 40, 41]] * 2)
        self.assertTrue(gallery.split_palettes(pictures[:, ::-1], alpha[:, ::-1]).any())
        self.assertFalse(gallery.split_palettes(pictures.repeat(4, 0), alpha.repeat(4, 0)).any())
        with patch.object(review.model, "separate", return_value=True):
            self.assertFalse(gallery.split_palettes(pictures, alpha).any())
        alpha[0, 1, 1, 1] = 20
        self.assertFalse(gallery.split_palettes(pictures, alpha).any())
        alpha[0, 1, 1, 1] = 255
        pictures[0, 1, :2, :2, :3] = [55, 32, 160]
        self.assertFalse(gallery.split_palettes(pictures, alpha).any())

    def test_partial_recolor_checks_quantization_and_separate_highlights(self):
        pictures = np.zeros((1, 2, 40, 40, 4), np.uint8)
        alpha = np.zeros((1, 2, 40, 40), np.uint8)
        pictures[0, 0, :8, :8, :3] = [215, 174, 7]
        pictures[0, 1, :8, :8, :3] = [101, 113, 165]
        pictures[0, 1, :2, :2, :3] = pictures[0, 1, 6, 6, :3] = [237, 215, 2]
        alpha[0, :, :8, :8] = 255
        self.assertFalse(gallery.split_palettes(pictures, alpha).any())
        pictures[0, :, 15, 15, :3] = [237, 215, 2]
        self.assertEqual(np.flatnonzero(gallery.split_palettes(pictures, alpha)).tolist(),
                         [0, 1, 40, 41])
        alpha[0, :, :2, :2] = 0
        self.assertFalse(gallery.split_palettes(pictures, alpha).any())

    def test_same_pose_across_forms_finds_missing_paint_and_extra_sky(self):
        art = np.full((40, 40, 4), 255, np.uint8)
        art[9:25, 9:25, :3] = 30
        other = art.copy()
        other[9:25, 9:25, :3] = [153, 55, 122]
        wrong = np.roll(art, 4, 0)
        entries = [dict(drawings=[dict(flags={})]) for _ in range(6)]
        ink = np.zeros(1600, np.uint8)
        ink[411:422] = 255
        ink[413] = 129
        edited = ink.copy()
        edited[411] = edited[413] = 0
        edited[805] = 255
        forms = {(25, "Angry", False, 1): [
            (0, 0, gallery.form_edges(art), edited),
            (1, 0, gallery.form_edges(other), ink),
            (2, 0, gallery.form_edges(other), ink),
            (3, 0, gallery.form_edges(art), ink),
            (4, 0, gallery.form_edges(wrong), edited)],
            (25, "Angry", True, 1): [(5, 0, gallery.form_edges(art), edited)]}
        gallery.compare_forms(entries, forms)
        case = entries[0]["drawings"][0]
        self.assertEqual(case["flags"]["form_differences"], [[], [411, 805]])
        self.assertEqual(set(case["forms"][1]), {411, 805})
        for ref, drawing in case["forms"][1].values():
            self.assertIn(ref, [1, 2, 3])
            self.assertEqual(drawing, 0)
        for entry in entries[1:]:
            self.assertEqual(entry["drawings"][0], dict(flags={}))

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

    def test_soft_edge_can_hide_a_bright_band_in_just_one_palette(self):
        art = np.zeros((2, 40, 40, 4), np.uint8)
        art[:, :, :, :3] = 230
        art[0, 1:3, 1:4, :3] = np.array([[230, 185, 230], [185, 230, 185]])[..., None]
        alpha = np.full((2, 40, 40), 255, np.uint8)
        alpha[:, 2, 1:4] = 70
        alpha[:, 3:, :] = 0
        ink = alpha > 0
        self.assertNotIn("dither", gallery.detail_flags(art, ink))
        self.assertEqual(gallery.detail_flags(art, ink, alpha)["dither"], [[42], []])
        self.assertEqual(gallery.detail_flags(art[::-1], ink, alpha)["dither"], [[], [42]])
        # A distant matching background, unrelated sky color, or lone
        # alternating square does not justify a mark at the soft rim.
        alpha[:, 3:9] = 255
        self.assertNotIn("dither", gallery.detail_flags(art, alpha > 0, alpha))
        alpha[:, 3:9] = 0
        art[:, 3:, :, :3] = 142
        self.assertNotIn("dither", gallery.detail_flags(art, ink, alpha))
        art[:, 3:, :, :3] = 230
        art[0, 2, 3, :3] = 230
        self.assertNotIn("dither", gallery.detail_flags(art, ink, alpha))

    def test_dither_at_the_frame_tracks_current_cut_and_palette(self):
        art = np.zeros((2, 40, 40, 4), np.uint8)
        art[:, 8:10, 38:, 0] = [[1, 2], [2, 1]]
        mask = np.zeros((2, 40, 40), bool)
        mask[:, 9, 39] = True
        self.assertEqual(gallery.detail_flags(art, mask)["dither"], [[399], [399]])
        mask[0, 9, 39] = False
        self.assertEqual(gallery.detail_flags(art, mask)["dither"], [[], [399]])
        mask[1, 8:10, 38:] = True
        self.assertNotIn("dither", gallery.detail_flags(art, mask))
        mask[:, 8, 38] = True
        art[1, 8, 38, 0] = 3
        self.assertNotIn("dither", gallery.detail_flags(art, mask))
        with patch.object(review.model, "separate", return_value=True):
            self.assertEqual(gallery.detail_flags(art, mask)["dither"], [[358], []])

    def test_diagonal_endpoints_need_matching_color_and_solid_ink_in_each_look(self):
        art = np.zeros((2, 40, 40, 4), np.uint8)
        alpha = np.full((2, 40, 40), 255, np.uint8)
        for y, x in [(0, 0), (5, 39), (39, 0), (39, 39)]:
            alpha[:, y, x] = 0
            art[:, y, x, 0] = art[:, y + (1 if y < 20 else -1), 1 if not x else 38, 0] = 80
        alpha[1, 1, 1] = 110
        # A shared color in the regular look differs in shiny artwork.
        art[1, 38, 38, 0] = 90
        flags = gallery.detail_flags(art, alpha > 0, alpha)
        self.assertEqual(flags["corner_cuts"], [[41, 278, 1521], [278, 1521]])
        # A shared side is already inspected separately.
        art[:, 0, 1, 0], alpha[:, 0, 1] = 80, 0
        flags = gallery.detail_flags(art, alpha > 0, alpha)
        self.assertIn(41, flags["flat_cuts"][0])
        self.assertNotIn(41, flags["corner_cuts"][0])

    def test_matching_paint_detects_a_whole_sealed_gap_without_wraparound(self):
        color = np.arange(1600).reshape(40, 40)
        mask = np.ones((40, 40), bool)
        mask[8:10, 7] = mask[12, 39] = mask[6, 6] = False
        color[8, 7] = color[7, 9]
        color[12, 39] = color[12, 0]
        flags = gallery.details(color, mask)
        self.assertEqual(np.argwhere(flags["interrupted_paint"]).tolist(), [[8, 7], [9, 7]])
        mask[:7, 6] = mask[7, 6] = False
        self.assertFalse(gallery.details(color, mask)["interrupted_paint"].any())

    def test_soft_rim_ignores_large_fills_and_checks_the_original_color(self):
        shade = np.arange(1600).reshape(40, 40)
        alpha = np.full_like(shade, 255, dtype=np.uint8)
        alpha[9, 3:6] = 80
        shade[9, 2:7] = 42
        self.assertFalse(gallery.abrupt_rims(shade, alpha).any())
        alpha[1, 2] = 0  # Same swatch used in the sky.
        self.assertEqual(np.argwhere(gallery.abrupt_rims(shade, alpha)).tolist(), [[9, 2], [9, 6]])
        shade[9, 6:25] = 42
        self.assertEqual(np.argwhere(gallery.abrupt_rims(shade, alpha)).tolist(), [[9, 2]])
        alpha[9, 4] = 190
        self.assertFalse(gallery.abrupt_rims(shade, alpha).any())

    def test_one_recolored_pose_missing_a_region_does_not_flag_the_rest(self):
        art = np.full((4, 3, 2, 40, 40, 4), 255, np.uint8)
        art[:, 0, :, 3:35, 3:35, :3] = 77
        art[0, 0, 0, 3:12, 6:18, :3] = 255
        art[:, 2, :, :3, :, 3] = 0
        art[0, 2, 0, 3:12, 6:18, 3] = 0
        rows = [{"flags": {}} for _ in art]
        gallery.compare_poses(art, rows)
        self.assertEqual(rows[0]["outlines"], [[1, True], None])
        flags = rows[0]["flags"]["outline_changes"]
        self.assertEqual(len(flags[0]), 108)
        self.assertFalse(flags[1])
        self.assertFalse(any("outlines" in r for r in rows[1:]))
        # A changed pose with different surrounding art is insufficient.
        art[0, 0, 0, :, :, :3] = 220
        self.assertFalse(any(gallery.outline_changes(art[:, 0, 0], art[:, 2, 0, ..., 3])))

    def test_solid_in_one_pose_needs_a_clear_asymmetry(self):
        pics = np.full((3, 40, 40, 4), 90, np.uint8)
        alpha = np.full((3, 40, 40), 255, np.uint8)
        alpha[1:, 16:25, 5:7] = 0
        hits = gallery.outline_changes(pics, alpha)
        self.assertEqual((hits[0][0], hits[0][1].sum(), hits[0][2]), (1, 18, False))
        self.assertFalse(any(hits[1:]))
        alpha[0, 16:25, 25:27] = 0
        self.assertFalse(any(gallery.outline_changes(pics, alpha)))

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
            border = dict(receipt, input_sha256=review.digest(b"later"), previous_review=receipt)
            self.assertEqual(gallery.earlier(row, border, "abc"), {"portrait": {}})
            with self.assertRaisesRegex(ValueError, "baseline differs"):
                gallery.earlier(row, dict(border, previous_review=dict(receipt, input_sha256="wrong")), "abc")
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
