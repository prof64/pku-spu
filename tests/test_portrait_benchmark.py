"""Scores must measure fresh model predictions on held-out art only."""
from hashlib import sha256
import json
from pathlib import Path
from types import SimpleNamespace
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

try:
    import numpy as np
    from tools import portrait_benchmark as bench
except ModuleNotFoundError as error:
    if error.name not in ("numpy", "PIL"):
        raise
    raise unittest.SkipTest("Portrait tests require numpy and Pillow") from error


class Benchmark(unittest.TestCase):
    def test_count_both_looks_and_keep_scenes_separate(self):
        alpha = np.zeros((40, 40, 4), np.uint8)
        alpha[4, 3, 3] = 1
        masks = np.stack([alpha[..., 3] > 0] * 2)
        face = dict(normal=alpha, shiny=alpha, expression="Normal", drawing="portrait")
        row = dict(id="gen1/fixture", number=1)
        receipt = dict(version=bench.review.VERSION, selection={"drawing": "portrait"})
        predictor = object()
        exact = dict(foreground=bench.review.pack(masks))
        masks[1, 4, 3:5] = [False, True]
        changed = dict(foreground=bench.review.pack(masks))
        scene = dict(face, drawing="portrait-special0", expression="Special0")
        with patch.object(bench.review, "propose", side_effect=[changed, exact]) as proposal:
            cases = list(bench.compare(row, [face, scene], receipt, predictor, True))
        self.assertEqual(proposal.call_args_list[0].args[2], {})
        self.assertTrue(proposal.call_args_list[0].kwargs["locked"])
        self.assertEqual(cases[0]["missing"], [0, 1])
        self.assertEqual(cases[0]["excess"], [0, 1])
        result = bench.summarize(cases)
        self.assertEqual(result["standard"], dict(species=1, drawings=1, exact_both=0,
                                                  differing_pixels_per_image=1))
        self.assertEqual(result["special"]["exact_both"], 1)
        with self.assertRaisesRegex(ValueError, "no complete review"):
            list(bench.compare(row, [face], {}, predictor, False))

    def test_recipe_filters_forms_and_refuses_stale_or_missing_data(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "sources").mkdir()
            weights = root / "model.npz"
            weights.write_bytes(b"model")
            a = dict(id="gen1/a", number=1)
            b = dict(id="gen1/b", number=1)
            rows = [a, b, dict(id="other/a", number=1), dict(id="gen1/c", number=2)]
            (root / "index.json").write_text(json.dumps(dict(sprites=rows)))
            (root / "sources/index.json").write_text(json.dumps(dict(sprites=[a])))
            recipe = dict(weights_sha256=sha256(b"model").hexdigest(), held_out=[1])
            weights.with_suffix(".json").write_text(json.dumps(recipe))
            with patch.object(bench.review, "ROOT", root), patch.object(bench.review, "inputs") as inp, \
                    patch.object(bench.review.model, "Model"), patch.object(bench, "compare") as compare, \
                    patch.object(bench.review, "source", return_value=(None, None, SimpleNamespace(palettes=[]), None, {})):
                with self.assertRaisesRegex(ValueError, "held-out species"):
                    bench.evaluate(root, weights, only=["gen1/c"])
                inp.load_faces.return_value = [(a, [1]), (b, [2])]
                compare.side_effect = [[dict(species=1, total=n, expression="Normal")] for n in (0, 4)]
                report = bench.evaluate(root, weights, details=True)
                inp.load_faces.assert_called_once_with(root, root, only={a["id"], b["id"]}, include_reviewed=True)
                self.assertEqual(report["standard"]["drawings"], 2)
                self.assertEqual(report["standard"]["species"], 1)
                self.assertEqual(len(report["differences"]), 1)
                inp.load_faces.return_value = []
                with self.assertRaisesRegex(ValueError, "Missing reviewed"):
                    bench.evaluate(root, weights)
                weights.write_bytes(b"other")
                with self.assertRaisesRegex(ValueError, "Weights differ"):
                    bench.evaluate(root, weights)
