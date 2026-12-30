"""Exercise receipts and validation without writing or editing any SPU files."""
import json
import tempfile
from pathlib import Path
from unittest import TestCase
from unittest.mock import patch

from tools import provenance as p

NAME = "gen1/0025-pikachu.spu"
BATCH = "batches/test/" + NAME
BY = {"by": "Example studio", "origin": "Example archive v1"}
CREDIT = {"name": "Earlier artist", "part": "portrait", "role": "author"}
SECOND = {"name": "Other artist", "part": "portrait", "role": "author"}


def fixture(credits, edits=()):
    s = p.Sprite()
    s.palettes = [dict(id="normal", name="Normal", colors=[(0, 0, 0, 255)])]
    s.set_extra("credits.json", json.dumps({"credits": credits}).encode())
    if edits:
        s.set_extra("provenance.json", json.dumps({"version": 1, "events": edits}).encode())
    return s.encode()


class RecordTests(TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        self.files = {NAME: fixture([CREDIT])}
        self.baseline = {NAME: p.digest(self.files[NAME])}
        marker = self.root / p.BASELINE
        marker.parent.mkdir(parents=True)
        marker.write_text("baseline")
        real_read = Path.read_bytes
        real_exists = Path.exists
        real_glob = Path.rglob

        def read(path):
            if path.suffix == ".spu":
                return self.files[path.relative_to(self.root).as_posix()]
            return real_read(path)

        def exists(path):
            if path.suffix == ".spu":
                return path.relative_to(self.root).as_posix() in self.files
            return real_exists(path)

        def glob(path, pattern):
            if pattern == "*.spu":
                return (self.root / n for n in self.files)
            return real_glob(path, pattern)

        for mock in (patch.object(p, "ROOT", self.root), patch.object(p, "baseline", return_value=self.baseline),
                     patch.object(p, "BASELINE_HASH", p.digest(marker.read_bytes())),
                     patch.object(Path, "read_bytes", read), patch.object(Path, "exists", exists),
                     patch.object(Path, "is_file", exists), patch.object(Path, "rglob", glob)):
            mock.start()
            self.addCleanup(mock.stop)

    def submit(self, data, **opts):
        p.record(BATCH, data, operation="submit", **BY, **opts)
        self.files[BATCH] = data

    def test_batch_replay_and_tamper(self):
        event = {"actor": {"kind": "agent", "name": "Pen"}, "tool": "set_credits", "changes": [],
                 "input_sha256": self.baseline[NAME]}
        data = fixture([CREDIT, SECOND], [event])
        self.submit(data)
        self.assertEqual(p.check(), 2)
        self.assertEqual(p.batch_logs("test"), ["provenance/gen1/0025-pikachu.jsonl"])
        self.assertEqual(p.saved(p.log_path(BATCH))[0]["basis"], NAME)
        p.record(NAME, data, operation="approve", basis=BATCH, **BY)
        p.retire(BATCH, "filed", "tools/batch.py")
        self.files[NAME] = self.files.pop(BATCH)
        self.assertEqual(p.check(), 1)
        row = p.saved(p.log_path(NAME))[1]
        self.assertEqual(row["basis_sha256"], p.digest(data))
        self.assertEqual(row["compared_to"], self.baseline[NAME])
        self.assertEqual(row["diff"]["credits_added_or_edited"], [SECOND])
        self.files[NAME] = fixture([CREDIT])
        with self.assertRaisesRegex(ValueError, "differs"):
            p.check()

    def test_reviewed_replacement_still_records_original_artist(self):
        data = fixture([SECOND])
        with self.assertRaisesRegex(ValueError, "credits would"):
            self.submit(data)
        self.assertFalse(p.log_path(NAME).exists())
        self.submit(data, review="Replaced the portrait independently")
        with self.assertRaisesRegex(ValueError, "credits would"):
            p.prepare(NAME, data, operation="approve", basis=BATCH, **BY)
        _, event = p.prepare(NAME, data, operation="approve", basis=BATCH,
                             review="Verified alternative drawing and its source", **BY)
        self.assertEqual(event["diff"]["credits_removed_or_edited"], [CREDIT])
        self.assertEqual(event["credits"], [SECOND])
        self.assertEqual(p.check(), 2)

    def test_unrecorded_revisions_and_unknown_files(self):
        with self.assertRaisesRegex(ValueError, "author credits"):
            self.submit(fixture([]))
        self.files[BATCH] = self.files[NAME]
        with self.assertRaisesRegex(ValueError, "unrecorded files"):
            p.check()
        with self.assertRaisesRegex(ValueError, "unrecorded revision"):
            self.submit(fixture([CREDIT, SECOND]))
        with self.assertRaises(ValueError):
            p.relative("sources/../" + NAME)

    def test_lost_editor_history_and_removed_candidate(self):
        event = {"actor": {"kind": "person"}, "tool": "new_sprite", "changes": []}
        self.submit(fixture([CREDIT], [event]))
        with self.assertRaisesRegex(ValueError, "history lost"):
            self.submit(fixture([CREDIT]))
        p.retire(BATCH, "remove", "batch")
        del self.files[BATCH]
        self.assertEqual(p.check(), 1)
        self.assertEqual(p.saved(p.log_path(NAME))[1]["operation"], "remove")

    def test_no_stale_input_or_unknown_actor(self):
        new = {"actor": {"kind": "person"}, "tool": "set_credits", "changes": [],
               "input_sha256": self.baseline[NAME]}
        self.assertIsNone(p.basis_for(BATCH, [new, dict(new, input_sha256="f"*64)]))
        with self.assertRaisesRegex(ValueError, "Smeargle event"):
            self.submit(fixture([CREDIT], [dict(new, actor={"kind": "unknown"})]))

    def test_previous_log_cannot_be_rewritten(self):
        self.submit(fixture([CREDIT]))
        name = "provenance/gen1/0025-pikachu.jsonl"
        with patch.object(p, "git", side_effect=[name.encode(), b"lost line"]):
            with self.assertRaisesRegex(ValueError, "Earlier history changed"):
                p.check("1" * 40)
        path = p.log_path(NAME)
        entry = p.saved(path)[0]
        entry["before"] = "a" * 64
        path.write_text(json.dumps(entry))
        with self.assertRaisesRegex(ValueError, "broken history"):
            p.check()

    def test_pixels_only_count_visible_and_aligned_data(self):
        a = ((3, 1), bytes([0, 1, 255, 255, 0, 2, 255, 255, 0, 0, 0, 0]))
        b = ((3, 1), bytes([0, 1, 255, 255, 0, 3, 255, 255, 0, 0, 0, 0]))
        self.assertEqual(p.pixel_overlap(a, b), dict(visible_before=2, visible_after=2, same_index_and_opacity=1))
        self.assertEqual(p.pixel_overlap(a, ((1, 3), b[1])), {"resized": True})

    def test_mismatched_pose(self):
        path = self.root / "tools/motion/gen1/poses/0025-pikachu"
        path.mkdir(parents=True)
        (path / "new.provenance.json").write_text(json.dumps({"output_sha256": p.digest(b"other")}))
        (path / "new.png").write_bytes(b"sample bytes")
        with self.assertRaisesRegex(ValueError, "does not match"):
            p.check()
