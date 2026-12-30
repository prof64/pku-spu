"""No image API, editor, sprite or generated artwork needed to test pose receipts."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

try:
    from tools import pose
except ModuleNotFoundError as exc:
    if exc.name not in ("numpy", "PIL"):
        raise
    raise unittest.SkipTest("The pose tool requires numpy and Pillow") from exc


def fake_snap(src, palette, out, cell, area, colors):
    Path(out).write_bytes(b"normalized")
    return {"native": [3, 5], "cell": 8, "grid": {"width": 8, "height": 8, "x": 0, "y": 0}}


class PoseHistoryTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.source = self.root / "mock.input"
        self.source.write_bytes(b"source bytes")
        self.inputs = [self.root / name for name in ("a", "b")]
        for p in self.inputs:
            p.write_bytes(p.name.encode())
        self.options = argparse.Namespace(spu=self.source, cmd="draw", view="back", model="vendor/model-v2",
                                          prefix=self.root / "pose", n=1)
        self.raw = self.root / "pose-1.model.png"
        self.out = self.root / "pose-1.png"
        self.sidecar = self.root / "pose-1.provenance.json"

    def test_draw_and_edit_receipts_follow_exact_bytes(self):
        for action in ["draw", "edit"]:
            self.options.cmd = action
            def fake_ask(model, prompt, images, out):
                self.assertEqual(images, [b"a", b"b"])
                Path(out).write_bytes(b"raw")
            with patch.object(pose, "ask", side_effect=fake_ask):
                errors, info = pose.generate(self.options, "private prompt", self.inputs,
                                             pose.file_hash(self.source), self.inputs[0])
            self.assertEqual(errors, [None])
            with patch.object(pose, "snap", side_effect=fake_snap):
                pose.recorded_snap(self.raw, [], self.out, info, area=27.5, colors=[3, 4])
            text = self.sidecar.read_text()
            self.assertNotIn(str(self.root), text)
            self.assertNotIn("private prompt", text)
            receipt = json.loads(text)
            self.assertEqual(receipt["action"], action)
            self.assertEqual(receipt["view"], "back")
            self.assertEqual(receipt["model"], "vendor/model-v2")
            self.assertEqual(receipt["source_spu_sha256"], pose.file_hash(self.source))
            self.assertEqual(receipt["source_pose_sha256"], pose.file_hash(self.inputs[0]))
            self.assertEqual(receipt["inputs_sha256"], [pose.file_hash(p) for p in self.inputs])
            self.assertEqual(receipt["prompt_sha256"], sha256(b"private prompt").hexdigest())
            self.assertEqual(receipt["prompt_file_sha256"], pose.file_hash(self.root / "pose.prompt.txt"))
            self.assertEqual(receipt["model_output_sha256"], sha256(b"raw").hexdigest())
            self.assertEqual(receipt["output_sha256"], sha256(b"normalized").hexdigest())
            self.assertEqual(receipt["snap"]["colors"], [3, 4])
            self.assertEqual(receipt["snap"]["area"], 27.5)
            self.assertEqual(receipt["snap"]["grid"]["width"], 8)

    def test_manual_snap_only_links_a_matching_generation(self):
        self.raw.write_bytes(b"raw")
        self.sidecar.write_text(json.dumps({"model_output_sha256": pose.file_hash(self.raw), "model": "test",
                                            "view": "front", "prompt_sha256": "f" * 64}))
        out = self.root / "retry.png"
        with patch.object(pose, "snap", side_effect=fake_snap):
            for ok in (True, False):
                if not ok:
                    self.raw.write_bytes(b"different")
                pose.recorded_snap(self.raw, [0, 1, 2], out, {"action": "snap"}, cell=9)
                receipt = json.loads(out.with_suffix(".provenance.json").read_text())
                self.assertEqual(receipt["snap"]["requested_cell"], 9)
                self.assertEqual(receipt["snap"]["colors"], [1, 2])
                self.assertEqual(receipt.get("model"), "test" if ok else None)
                self.assertEqual(receipt.get("generation_receipt_sha256"), pose.file_hash(self.sidecar) if ok else None)

    def test_paths_and_credentials_are_never_model_names(self):
        with patch.dict(pose.os.environ, {"GEMINI_API_KEY": "test-key"}):
            for value in ("test-key", "/absolute/path", "https://example.org/?token=private"):
                self.assertIsNone(pose.model_id(value))

    def test_repeated_snaps_keep_the_original_generation(self):
        self.raw.write_bytes(b"raw")
        generation = {"action": "edit", "source_spu_sha256": "a" * 64, "source_pose_sha256": "b" * 64,
                      "inputs_sha256": ["c" * 64, "d" * 64]}
        self.sidecar.write_text(json.dumps({**generation, "model_output_sha256": pose.file_hash(self.raw)}))
        with patch.object(pose, "snap", side_effect=fake_snap):
            for cell in (9, 11):
                pose.recorded_snap(self.raw, [], self.out, {"action": "snap", "inputs_sha256": []}, cell=cell)
                receipt = json.loads(self.sidecar.read_text())
                self.assertEqual(receipt["generation"], generation)
                self.assertEqual(receipt["inputs_sha256"], [])

    def test_changed_source_stops_before_a_request(self):
        with patch.object(pose, "ask") as ask:
            with self.assertRaisesRegex(ValueError, "changed"):
                pose.generate(self.options, "test", self.inputs, "a" * 64)
            ask.assert_not_called()
