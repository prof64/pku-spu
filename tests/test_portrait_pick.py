"""One reviewed palette must not modify the other palette on the same pixels."""
from hashlib import sha256
import json
from pathlib import Path
import unittest
from unittest.mock import Mock, patch

try:
    import numpy as np
    from tools import portrait_pick as pick
except ModuleNotFoundError as exc:
    if exc.name not in ("numpy", "PIL"):
        raise
    raise unittest.SkipTest("Portrait selection requires numpy and Pillow") from exc


class PickTests(unittest.TestCase):
    def test_select_one_palette_even_when_coverage_differs(self):
        normal = np.array([[[40, 60, 80, 255], [40, 60, 80, 255], [40, 60, 80, 255]]], np.uint8)
        shiny = np.array([[[230, 212, 65, 255]] * 3], np.uint8)
        placed = dict(normal=normal, shiny=shiny, indices=np.zeros((1, 3), int))
        approved = normal.copy()
        approved[0, 0, 3] = 123
        approved[0, 1] = 0
        palettes = [normal[0, :1], shiny[0, :1]]
        (idx, opacity), extra = pick.paired(placed, approved, palettes)
        combined = np.concatenate((np.stack(palettes, axis=1), extra), axis=0)
        np.testing.assert_array_equal(combined[idx][:, :, 0], approved)
        np.testing.assert_array_equal(combined[idx][:, :, 1], shiny)
        self.assertTrue((opacity == 255).all())
        self.assertEqual(idx[0, 2], 0)
        self.assertEqual(len(extra), 2)

    def test_consecutive_runs_skip_verified_selection_and_check_for_drift(self):
        portrait = np.zeros((40, 40, 4), np.uint8)
        portrait[10, 2] = (10, 18, 20, 127)
        sprite = Mock()
        sprite.extra.return_value = json.dumps({"selection": {
            "drawing": "portrait", "palette": "normal", "rgba_sha256": sha256(portrait.tobytes()).hexdigest()}})
        with patch.object(pick.inputs.Sprite, "read", return_value=sprite), \
                patch.object(pick.inputs, "_placed", side_effect=lambda s: {"portrait": {"normal": portrait}}):
            self.assertEqual(pick.inputs._faces(Path("."), Path("sprite.spu"), []), [])
            portrait[0, 0] = 1
            with self.assertRaisesRegex(ValueError, "approved portrait has changed"):
                pick.inputs._faces(Path("."), Path("sprite.spu"), [])
