"""Portable portrait inference, cutout, consistency and receipt checks."""
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import unittest
from unittest.mock import Mock, patch

try:
    import numpy as np
    from tools import portrait_review as review
    from tools import portrait_consistency as consistency, portrait_cutout as cutout
    from tools import portrait_model as model
except ModuleNotFoundError as exc:
    if exc.name not in ("numpy", "PIL"):
        raise
    raise unittest.SkipTest("Portrait tests require numpy and Pillow") from exc


def example():
    pair = np.empty((2, 40, 40, 4), np.uint8)
    pair[:] = [164, 211, 239, 255]
    pair[:, 8:32, 8:32] = [20, 35, 47, 255]
    pair[:, 9:31, 9:31] = [221, 161, 83, 255]
    pair[1, 9:31, 9:31] = [87, 170, 113, 255]
    pair[:, 7, 11:30] = [92, 123, 143, 255]  # 50% ink, 50% sky
    mask = np.zeros(pair.shape[:-1], dtype=bool)
    mask[:, 8:32, 8:32] = mask[:, 7, 11:30] = True
    face = dict(drawing="portrait", expression="Normal", raw=pair[0], raw_shiny=pair[1],
                normal=pair[0].copy(), shiny=pair[1].copy(), paint=pair,
                path="Normal.png", shiny_path=None, guide_path=None)
    face["normal"][~mask[0]] = 0
    face["shiny"][~mask[1]] = 0
    return face, mask


class Inference(unittest.TestCase):
    def test_weight_recipe_and_native_grid(self):
        meta = review.checkpoint()
        self.assertEqual(meta["model_sha256"], sha256(model.WEIGHTS.read_bytes()).hexdigest())
        net = model.Model()
        face, _ = example()
        p = net.predict(face["paint"], "Normal")
        self.assertEqual((2, 40, 40), p.shape)
        self.assertTrue(np.isfinite(p).all())
        self.assertLess(p[0, 1, 1], p[0, 16, 16])
        np.testing.assert_array_equal(p, net.predict(face["paint"], "Normal"))
        proposal = review.propose(face, net, {})
        self.assertFalse(proposal["preserve_selection"])
        self.assertTrue(review.unpack(proposal["foreground"]).any())
        with self.assertRaises(ValueError):
            model.features(face["paint"][:, :, :39], None)

    def test_independent_shiny_is_not_evidence_for_regular_art(self):
        face, mask = example()
        pair = face["paint"]
        pair[1] = np.roll(pair[1], 4, axis=0)
        self.assertTrue(model.separate(pair))
        mask[1] = np.roll(mask[1], 4, axis=0)
        np.testing.assert_array_equal(model.classify(pair, mask.astype(float)), mask)
        with self.assertRaises(ValueError):
            model.classify(pair, np.full_like(mask, np.nan, dtype=float))

    def test_inspect_eyes_and_trapped_sky_without_erasing_either(self):
        face, masks = example()
        face["paint"][:, 23, 20] = face["paint"][:, 0, 0]
        masks[:, 20, 19] = False
        before = masks.copy()
        flags = review.inspection(face["paint"], masks, masks.astype(float))
        self.assertTrue(review.unpack(flags["openings"])[:, 20, 19].all())
        self.assertTrue(review.unpack(flags["shared_paint"])[:, 23, 20].all())
        np.testing.assert_array_equal(masks, before)

    def test_dither_only_flags_a_tile_straddling_the_cut(self):
        code = np.full((40, 40), 5, dtype="i")
        code[15:17, 20:22] = [[3, 7], [7, 3]]
        mask = np.zeros((40, 40), dtype=bool)
        mask[15:17, 20:22] = True
        self.assertFalse(consistency.checkerboard(code, mask).any())
        mask[16, 20] = False
        np.testing.assert_array_equal(consistency.checkerboard(code, mask), mask)
        mask[:] = False
        self.assertFalse(consistency.checkerboard(code, mask).any())

    def test_flat_edge_can_reveal_a_sealed_checkerboard(self):
        face, mask = example()
        paint = face["paint"]
        # A flat color at one end of a gradient is missing from the
        # exposed sky, and also repeats in the mouth. Never auto-clear it.
        red, rose = [231, 64, 114, 255], [222, 115, 181, 255]
        paint[:, :6, 33:] = red
        mask[:, :6, 33:] = True
        paint[:, 13:15, 16:18] = [[red, rose], [rose, red]]
        paint[:, 22:24, 14:17] = red
        original = mask.copy()
        marks = review.inspection(paint, mask, mask.astype(float))
        hit = review.unpack(marks["backdrop_patches"])
        self.assertTrue(hit[:, 3, 38].all())
        self.assertTrue(hit[:, 13:15, 16:18].all())
        self.assertFalse(hit[:, 22:24, 14:17].any())
        np.testing.assert_array_equal(mask, original)
        paint[1, :6, 33:] = [85, 92, 156, 255]
        self.assertFalse(consistency.backdrop_patches(
            model.colors(paint[0]), mask[0], paint[0, ..., :3],
            model.colors(paint[0]) == model.colors(paint[1])).any())

    def test_recolored_blue_antenna_is_distinct_from_sky_spill(self):
        face, mask = example()
        pair = face["paint"]
        pair[:] = (240, 128, 155, 255)
        mask[:] = False
        mask[:, 15:19, 21] = True
        pair[0, 15:19, 21] = (17, 76, 201, 255)
        pair[1, 15:19, 21] = (182, 34, 66, 255)
        preview = pair.copy()
        preview[:, 15:19, 21] = (32, 35, 30, 172)
        flags = consistency.colored_tips(pair, mask, preview)
        np.testing.assert_array_equal(flags[0], mask[0])
        self.assertFalse(flags[1].any())
        self.assertFalse(consistency.colored_tips(pair, mask, pair).any())

    def test_repeated_patch_at_edge_is_checked_in_each_palette(self):
        face, m = example()
        pair = face["paint"]
        pair[:, :11, 15:21] = [239, 225, 122, 255]
        m[:, :11, 15:21] = True
        pictures = np.stack([pair] * 3)
        masks = np.stack([m] * 3)
        masks[1, 0, :6, 15:21] = False
        original = masks.copy()
        flags = consistency.conflicts(pictures, masks)
        self.assertTrue(flags[1, 0, 0, 17])
        self.assertFalse(flags[:, 1].any())
        np.testing.assert_array_equal(masks, original)
        self.assertFalse(consistency.conflicts(pictures[:1], masks[:1]).any())

    def test_alignment_finds_shifted_feature_and_does_not_wrap(self):
        face, mask = example()
        rng = np.random.default_rng(501)
        face["paint"][:, 12:20, 13:22, :3] = rng.integers(0, 145, size=(8, 9, 3))
        pictures = np.stack([face["paint"], np.roll(face["paint"], 3, axis=1)])
        masks = np.stack([mask, np.roll(mask, 3, axis=1)])
        masks[1, :, 18, 17] = False
        flags = consistency.conflicts(pictures, masks)
        self.assertTrue(flags[1, :, 18, 17].all())
        self.assertFalse(flags[:, :, -1].any())
        bits = np.zeros((2, 40, 40), bool)
        bits[:, 0, 0] = 1
        boxes = consistency._windows(bits, 2)
        self.assertEqual(boxes[0, :3, :3].sum(), 9)
        self.assertEqual(boxes.sum(), 18)


class Rendering(unittest.TestCase):
    def test_blend_uses_original_ink_and_preserves_inside(self):
        face, m = example()
        result = cutout.render(face["paint"], m)
        np.testing.assert_array_equal(result[:, 7, 20, :3], face["paint"][:, 8, 20, :3])
        np.testing.assert_allclose(result[:, 7, 20, 3], 127.5, atol=1)
        np.testing.assert_array_equal(result[:, 12:26, 12:26], face["paint"][:, 12:26, 12:26])
        self.assertTrue((result[~m] == 0).all())
        np.testing.assert_array_equal(result[..., 3] > 0, m)

    def test_saturated_fringe_leading_into_a_dark_inside_corner(self):
        face, m = example()
        pair = face["paint"]
        ink, red = [48, 62, 42, 255], [205, 66, 81, 255]
        pair[:, 8, 8:32] = ink
        pair[:, 8:32, 8] = ink
        pair[:, 7, 11:30] = red
        # A second stroke rises from a horizontal line. A two-pixel fringe
        # touches the canvas diagonally at its lower endpoint.
        pair[:, 3:9, 22:24] = ink
        m[:, 3:9, 22:24] = True
        pair[:, 8, 21] = red
        pair[:, 9, 21] = ink
        m[:, 7, 20] = False
        pair[:, 7, 20] = pair[:, 0, 0]
        pair[:, 14, 19] = red
        result = cutout.render(pair, m)
        self.assertTrue((result[:, 8, 21, 3] < 255).all())
        np.testing.assert_array_equal(result[0, 8, 21, :3], ink[:3])
        np.testing.assert_array_equal(result[:, 14, 19], pair[:, 14, 19])
        np.testing.assert_array_equal(result[..., 3] > 0, m)
        pair[:, 9, 21] = pair[:, 14, 13]
        np.testing.assert_array_equal(cutout.render(pair, m)[:, 8, 21], pair[:, 8, 21])

    def test_accent_and_detached_effect_are_opaque(self):
        face, m = example()
        pair = face["paint"]
        pair[:, 2:5, 4] = [241, 250, 254, 255]
        m[:, 2:5, 4] = True
        accent = np.zeros_like(m)
        accent[:, 7, 15] = True
        result = cutout.render(pair, m, accent)
        np.testing.assert_array_equal(result[:, 2:5, 4], pair[:, 2:5, 4])
        np.testing.assert_array_equal(result[:, 7, 15], pair[:, 7, 15])
        self.assertLess(result[0, 7, 16, 3], 255)

    def test_locked_palettes_and_independent_opacity(self):
        colors = [[0, 0, 0, 0], [53, 65, 45, 255]]
        palettes = [dict(id=name, colors=colors) for name in ("normal", "shiny", "third")]
        old = np.ones((40, 40), np.int32)
        rgba = np.zeros((2, 40, 40, 4), np.uint8)
        rgba[:, 0, 0] = [53, 65, 45, 121]
        rgba[0, 0, 1:3] = [42, 196, 195, 94]
        palette = cutout.Palette(palettes[:2])
        ids, alpha = palette.encode(old, rgba)
        self.assertEqual(len(palette.extra), 1)
        self.assertEqual(ids[0, 1], ids[0, 2])
        self.assertEqual(alpha[0, 0], 121)
        self.assertEqual(alpha[0, 1], 255)
        table = np.concatenate([palette.original, np.array(palette.extra)])
        decoded = table[ids].transpose(2, 0, 1, 3)
        decoded[..., 3] = decoded[..., 3].astype(int) * alpha // 255
        decoded[decoded[..., 3] == 0] = 0
        np.testing.assert_array_equal(rgba, decoded)
        self.assertTrue((old == 1).all())
        with self.assertRaises(ValueError):
            cutout.Palette(palettes).encode(old, rgba)
        with self.assertRaises(ValueError):
            cutout.render(rgba, rgba[..., 3] > 0, locked=True)

    def test_partially_transparent_reflections_use_verified_paint(self):
        face, m = example()
        item = review.decision(face, m, np.zeros_like(m))
        region = np.zeros_like(m)
        region[:, 12, 14] = True
        item["reflections"] = [dict(region=review.pack(region), opacity=104, source_index=8 * 40 + 13)]
        rgba = review.render(face, item)
        np.testing.assert_array_equal(rgba[:, 12, 14, :3], face["paint"][:, 8, 13, :3])
        self.assertTrue((rgba[:, 12, 14, 3] == 104).all())
        item["reflections"] *= 2
        with self.assertRaisesRegex(ValueError, "overlapping"):
            review.render(face, item)


class Receipts(unittest.TestCase):
    def setUp(self):
        self.face, self.m = example()
        self.item = review.decision(self.face, self.m, np.zeros_like(self.m))
        self.row = dict(id="gen1/example", file="gen1/example.spu")
        self.meta = review.method("source-commit", "test reviewer")
        self.plan = review.plan(self.row, "original", [self.item], self.meta["model_sha256"])

    def test_bound_masks_and_malformed_data(self):
        np.testing.assert_array_equal(review.unpack(review.pack(self.m)), self.m)
        with self.assertRaises(ValueError):
            review.pack(self.m[0])
        packed = review.pack(self.m)
        for bad in ("", packed[:-4], packed + "AAAA"):
            with self.assertRaises((ValueError, review.zlib.error)):
                review.unpack(bad)
        self.face["raw"][4, 4, 1] += 1
        with self.assertRaisesRegex(ValueError, "different art"):
            review.render(self.face, self.item)

    def test_rejects_stale_duplicate_and_incomplete_plan(self):
        for edit in (dict(input_sha256="changed"), dict(model_sha256="new"),
                     dict(drawings=[self.item] * 2), dict(drawings=[])):
            with self.assertRaises(ValueError):
                review.validate_plan(self.row, [self.face], "original", self.plan | edit, self.meta["model_sha256"])

    def test_only_overrides_a_verified_previous_selection(self):
        self.item["preserve_selection"] = True
        with self.assertRaisesRegex(ValueError, "unverified"):
            review.render(self.face, self.item)
        digest = review.digest(self.face["normal"].tobytes())
        result = review.render(self.face, self.item, previous=dict(selection=dict(rgba_sha256=digest)))
        np.testing.assert_array_equal(result[0], self.face["normal"])

    def test_replay_checks_code_inputs_pixels_and_matching_smeargle_event(self):
        face = deepcopy(self.face)
        result = review.render(face, self.item)
        face.update(normal=result[0], shiny=result[1])
        self.item.update(inputs={"Normal.png": "hash"}, rgba_sha256=review.rgba_hashes(result))
        receipt = self.meta | self.plan | dict(attribution={"contributor": "review-tool"})
        event = dict(attribution=receipt["attribution"], tool="batch", input_sha256="original")
        sprite = Mock(palettes=[{}, {}])

        def verify():
            review.verify(self.row, [face], receipt, sprite, "source-commit", Path("."), strict_code=True)

        with patch.object(review, "source_files", return_value=self.item["inputs"]):
            sprite.extra.return_value = json.dumps(dict(events=[]))
            with self.assertRaisesRegex(ValueError, "matching Smeargle"):
                verify()
            sprite.extra.return_value = json.dumps(dict(events=[event]))
            verify()
            receipt["input"] = "sources/" + self.row["file"]
            verify()
            receipt["input"] = "sources/gen1/different.spu"
            with self.assertRaisesRegex(ValueError, "unexpected reviewed input"):
                verify()
            receipt["input"] = self.row["file"]
            receipt["code"] = {}
            with self.assertRaisesRegex(ValueError, "stale"):
                verify()
            receipt["code"] = self.meta["code"]
            face["shiny"][15, 18, 0] += 1
            with self.assertRaisesRegex(ValueError, "cannot reproduce"):
                verify()
        with patch.object(review, "source_files", return_value={}):
            with self.assertRaisesRegex(ValueError, "upstream"):
                verify()
