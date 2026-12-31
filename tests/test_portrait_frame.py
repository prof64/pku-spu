"""Frame recovery must be local, reproducible, and independent of species."""
import unittest

try:
    import numpy as np
    from tools import portrait_frame as frame
    from tools import portrait_review as review
except ModuleNotFoundError as error:
    if error.name not in ("numpy", "PIL"):
        raise
    raise unittest.SkipTest("Portrait tests require numpy and Pillow") from error


class Border(unittest.TestCase):
    def setUp(self):
        # A flat grey-blue strip touching the crop. Only the ends of the
        # strip had adjacent empty pixels in the original image.
        self.src = np.full((2, 40, 40, 4), [104, 128, 176, 255], dtype=np.uint8)
        self.src[:, 0, 13:19] = [104, 104, 120, 255]
        self.src[:, 1:5, 12:20] = [64, 48, 64, 255]
        self.mask = np.zeros(self.src.shape[:3], bool)
        self.mask[:, 0, 13:19] = True
        self.mask[:, 1:5, 12:20] = True
        self.accents = np.zeros_like(self.mask)
        self.img = self.src.copy()
        self.img[~self.mask] = 0
        self.img[:, 0, [13, 18]] = [64, 48, 64, 78]

    def test_all_sides_and_idempotence(self):
        for turn in range(4):
            def rotate(x):
                return np.rot90(x, turn, (1, 2))

            src, img, guard = map(rotate, (self.src, self.img, self.accents))
            fixed = frame.recover(src, img, guard)
            expected = self.img.copy()
            expected[:, 0, 14:18] = [64, 48, 64, 78]
            np.testing.assert_array_equal(fixed, rotate(expected))
            np.testing.assert_array_equal(frame.recover(src, fixed, guard), fixed)

    def test_match_the_correct_end_in_each_palette(self):
        self.src[:] = [248, 248, 176, 255]
        self.src[:, 0, 13] = [240, 208, 184, 255]
        self.src[0, 0, 14:19] = [192, 176, 128, 255]
        self.src[1, 0, 14:19] = [228, 182, 59, 255]
        self.img[:, 0, 13, 3] = 36
        self.img[:, 0, 14:17] = self.src[:, 0, 14:17]
        self.img[:, 0, 17:19, :3] = [64, 48, 64]
        self.img[:, 0, 17:19, 3] = [[76], [72]]
        fixed = frame.recover(self.src, self.img, self.accents)
        for k in (0, 1):
            self.assertEqual(fixed[k, 0, 14:17].tolist(), [[64, 48, 64, [76, 72][k]]] * 3)
        np.testing.assert_array_equal(fixed[:, 1:], self.img[:, 1:])

    def test_darker_center_with_two_lighter_ends(self):
        self.src[:, 0, [13, 18]] = [114, 119, 151, 255]
        fixed = frame.recover(self.src, self.img, self.accents)
        self.assertTrue((fixed[:, 0, 14:18, 3] < 255).all())
        self.assertTrue((fixed[:, 0, 14:18, :3] == [64, 48, 64]).all())

    def test_spares_highlights_accents_gaps_and_unsupported_strokes(self):
        for case in ("highlight", "accent", "gap", "missing backing", "corner"):
            src, img, protected = self.src.copy(), self.img.copy(), self.accents.copy()
            if case == "highlight":
                src[:, 0, 13:19] = img[:, 0, 14:18] = [255, 255, 255, 255]
            if case == "accent":
                protected[:, 0, 15] = True
            if case == "gap":
                img[:, 0, 16] = 0
            if case == "missing backing":
                img[:, 1, 15] = 0
            if case == "corner":
                img[:, 0, :13] = img[:, 0, 13:14]
            np.testing.assert_array_equal(frame.recover(src, img, protected), img, err_msg=case)

    def test_repair_has_a_replayable_receipt_and_preserves_the_old_review(self):
        face = dict(raw=self.src[0], raw_shiny=self.src[1], paint=self.src,
                    drawing="example", expression="Special2")
        item = review.decision(face, self.mask, self.accents)
        before = review.render(face, item)
        face.update(normal=before[0], shiny=before[1])
        after = frame.corrections(face, item, before)
        self.assertEqual((before != after).any(3).sum(), 8)
        record = frame.revised(face, item, after)
        self.assertEqual(record["difference"], [4, 4])
        self.assertNotIn("reflections", item)
        self.assertEqual(record["foreground"], item["foreground"])
        np.testing.assert_array_equal(review.render(face, record), after)
        np.testing.assert_array_equal(frame.corrections(face, dict(item, preserve_selection=True), before), before)
        after[:, 1, 14, 3] = 1
        with self.assertRaisesRegex(ValueError, "frame"):
            frame.revised(face, item, after)
