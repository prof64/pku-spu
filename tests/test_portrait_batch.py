"""Exercise local batching without writing sprites, sending reviews or running the editor."""
from pathlib import Path
import unittest
from unittest.mock import Mock, call, patch

from tools import portrait_batch as pb


class PortraitBatchTests(unittest.TestCase):
    def setUp(self):
        self.rows = [dict(id=f"gen{i}/sample", name=f"Sample {i}", file=f"/stage/{i}.spu",
                          batch=f"portraits-{i}", note=f"Check expression {i}") for i in (1, 2, 3)]
        self.calls = Mock()
        for mock in (
            patch.object(pb.batch, "known_names", return_value={r["id"]: r["name"] for r in self.rows}),
            patch.object(pb.batch, "add", self.calls.add),
            patch.object(pb.batch, "waiting", self.calls.waiting),
            patch.object(pb.provenance, "check", self.calls.check),
            patch.object(Path, "is_file", return_value=True),
        ):
            mock.start()
            self.addCleanup(mock.stop)

    def test_each_note_and_one_refresh_for_multiple_batches(self):
        self.assertEqual(pb.stage(self.rows, "/bin/spu", by="portrait_matte.py"), 3)
        self.assertEqual(self.calls.add.call_count, 3)
        for (args, kwargs), row in zip(self.calls.add.call_args_list, self.rows):
            self.assertEqual(kwargs, {"refresh": False})
            self.assertEqual(vars(args[0]), dict(row, spu="/bin/spu", by="portrait_matte.py", as_is=False,
                                                 title=None, about=None, origin=None, review=None))
        self.assertEqual(self.calls.mock_calls[3:], [call.waiting("/bin/spu"), call.check()])

    def test_select_only_named_batches(self):
        self.rows[1]["file"] = "unstaged"
        self.assertEqual(pb.stage(self.rows, "spu", batches=["portraits-1", "portraits-3"]), 2)
        self.assertEqual([args[0].id for args, _ in self.calls.add.call_args_list], ["gen1/sample", "gen3/sample"])

    def test_bad_manifest_or_missing_validator_rejected_before_staging(self):
        for bad in (dict(note=" "), dict(file="relative.spu"), dict(batch="../elsewhere"), dict(id="unknown")):
            with self.assertRaises(ValueError):
                pb.stage(self.rows + [dict(self.rows[0], batch="more") | bad], "spu")
        with self.assertRaises(ValueError):
            pb.stage(self.rows * 2, "spu")
        with self.assertRaises(ValueError):
            pb.stage(self.rows, "spu", batches=["portraits-1", "missing"])
        with patch.object(pb.batch, "spu_command", return_value=None), self.assertRaises(ValueError):
            pb.stage(self.rows)
        self.assertFalse(self.calls.mock_calls)

    def test_changed_candidate_blocks_the_whole_batch(self):
        self.rows[-1]["sha256"] = "0" * 64
        with patch.object(Path, "read_bytes", return_value=b"changed"):
            with self.assertRaisesRegex(ValueError, "differs from the reviewed candidate"):
                pb.stage(self.rows, "spu")
        self.assertFalse(self.calls.mock_calls)

    def test_failed_add_stops_the_run_and_refreshes_prior_successes(self):
        self.calls.add.side_effect = [None, ValueError("missing attribution")]
        with self.assertRaisesRegex(ValueError, "missing attribution"):
            pb.stage(self.rows, "spu")
        self.assertEqual(self.calls.add.call_count, 2)
        self.assertEqual(self.calls.mock_calls[2:], [call.waiting("spu"), call.check()])
