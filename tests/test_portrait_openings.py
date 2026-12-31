"""Review flags must distinguish sealed sky from protected or recolored paint."""
import unittest
from unittest.mock import patch

try:
    import numpy as np
    from tools import portrait_openings as openings, portrait_review as review
except ModuleNotFoundError as error:
    if error.name not in ("numpy", "PIL"):
        raise
    raise unittest.SkipTest("Portrait tests require numpy and Pillow") from error


class Openings(unittest.TestCase):
    def setUp(self):
        pair = np.full((2, 40, 40, 4), [129, 201, 210, 255], np.uint8)
        pair[:, 16:] = [215, 255, 191, 255]
        visible = np.zeros(pair.shape[:-1], bool)
        visible[:, 4:34, 4:34] = True
        self.holes = np.zeros((40, 40), bool)
        self.holes[9:11, 18:25] = True
        self.holes[16, [24, 25, 27]] = True
        self.prediction = visible & ~self.holes
        pair[self.prediction] = [54, 54, 53, 255]
        pair[0, 20, 21] = [129, 201, 210, 255]
        pair[1, 20, 21] = [222, 160, 207, 255]
        self.face = dict(raw=pair[0], raw_shiny=pair[1], paint=pair,
                         drawing="portrait", expression="Normal")
        self.accents = np.zeros_like(visible)
        self.item = review.decision(self.face, visible, self.accents)
        self.pair = pair
        self.before = review.render(self.face, self.item)
        self.face.update(normal=self.before[0], shiny=self.before[1])

    def test_reopens_two_bands_but_preserves_an_ambiguous_highlight(self):
        with patch.object(openings, "_predictor") as predictor:
            predictor.return_value.predict.return_value = self.prediction.astype(float)
            flags = openings.inspect(self.face, self.item, self.before)
        np.testing.assert_array_equal(flags, self.holes)
        record, pixels = openings.reopen(self.face, self.item, flags)
        self.assertEqual(record["removed"], [17, 17])
        self.assertEqual(record["training_foreground"], self.item["foreground"])
        np.testing.assert_array_equal(pixels[..., 3] > 0, self.prediction)
        np.testing.assert_array_equal(pixels[:, 20, 21], self.before[:, 20, 21])
        np.testing.assert_array_equal(review.render(self.face, record), pixels)
        self.assertNotIn("opened_sky", self.item)

    def test_does_not_extend_to_unrelated_paint(self):
        for case in ("shiny", "accent", "unrelated", "exterior", "other use", "other band"):
            pair, pixels = self.pair.copy(), self.before.copy()
            guard, model = self.accents.copy(), self.prediction.copy()
            if case == "shiny":
                pair[1, 9, 20] = [130, 200, 110, 255]
            elif case == "accent":
                guard[0, 9, 20] = True
            elif case == "unrelated":
                model[:, 3, 14] = True
            elif case == "exterior":
                pixels[:, 8, 20] = 0
                model[:, 8, 20] = False
            elif case == "other use":
                pair[:, 12, 17] = pair[:, 0, 0]
            else:
                pair[:, 9, 21] = pair[:, -1, 0]
            with self.subTest(case=case):
                self.assertFalse(openings.trapped(pair, pixels, model, guard).any())

    def test_preserves_selections_and_explicit_translucency(self):
        with patch.object(openings, "_predictor") as predictor:
            for override in (dict(preserve_selection=True), dict(reflections=[{}])):
                self.assertIsNone(openings.inspect(self.face, self.item | override, self.before))
            predictor.assert_not_called()
