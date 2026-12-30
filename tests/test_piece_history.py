"""Snapshots use the real parser. The Git log is synthetic so tests work in shallow checkouts."""
from pathlib import Path
import unittest
from unittest.mock import patch

from tools import piece_history


ROOT = Path(__file__).resolve().parents[1]
NAME = "gen1/0025-pikachu.spu"


def revision(number, blob, status, *names):
    return ("\0".join([str(number), "Code author", "2026-12-01T12:00:00Z", "Committer",
                       "2026-12-02T12:00:00Z", f"\n:100644 100644 old {blob} {status}", *names, ""])).encode()


class PieceHistoryTest(unittest.TestCase):
    def test_follow_copy_and_rename_without_reloading_same_blob(self):
        old, temp = "old folder/a\tb.spu", "batch/entry.spu"
        data = (ROOT / NAME).read_bytes()
        log = (revision(5, "xyz", "M", NAME) + revision(4, "xyz", "R100", temp, NAME)
               + revision(3, "xyz", "C090", old, temp) + revision(2, "bad", "M", old)
               + revision(1, "v2", "A", old))
        with patch.object(piece_history.subprocess, "check_output", side_effect=[log, b"old", b"old", data]) as git:
            rows = piece_history.history(ROOT, NAME, "drawing/portrait/portrait")
        self.assertEqual(git.call_count, 4)
        self.assertEqual([r["commit"] for r in rows], ["1", "3", "4"])
        self.assertIsNone(rows[0]["present"])
        self.assertIn("unknown", rows[0])
        self.assertEqual(rows[1]["previous_path"], old)
        self.assertEqual(rows[2]["previous_path"], temp)
        self.assertEqual(rows[2]["path"], NAME)
        self.assertTrue(rows[1]["present"])
        self.assertEqual(rows[1]["sha256"], rows[2]["sha256"])
        self.assertEqual(rows[2]["git_author"], "Code author")
        self.assertEqual(rows[2]["git_committer"], "Committer")
        self.assertTrue(rows[2]["section_credits"])
        self.assertEqual({c["part"] for c in rows[2]["section_credits"]}, {"portrait"})

    def test_only_content_and_credit_transitions(self):
        log = b"".join(revision(i, str(i), "M", NAME) for i in range(5, 0, -1))
        artist = {"part": "portrait", "role": "author", "name": "Portrait artist"}
        same = {"present": True, "sha256": "same", "section_credits": []}
        states = [{"present": False}, same, same, dict(same, section_credits=[artist]), {"present": False}]
        with patch.object(piece_history.subprocess, "check_output", side_effect=[log] + [b""] * 5), \
                patch.object(piece_history, "_snapshot", side_effect=states):
            rows = piece_history.history(ROOT, NAME, "drawing/portrait/portrait")
        self.assertEqual([r["commit"] for r in rows], ["1", "2", "4", "5"])
        self.assertEqual(rows[2]["section_credits"], [artist])
        self.assertFalse(rows[-1]["present"])

    def test_legacy_view_name_and_absence(self):
        sprite = piece_history.Sprite.read(ROOT / NAME)
        sprite.views[0]["id"] = "front"
        with patch.object(piece_history.Sprite, "parse", return_value=sprite):
            found = piece_history._snapshot(b"", "drawing/battle-front/atama")
            missing = piece_history._snapshot(b"", "drawing/battle-front/other")
        self.assertEqual(found["stored_as"], "drawing/front/atama")
        self.assertTrue(found["pixels_sha256"])
        self.assertEqual(missing, {"present": False})
