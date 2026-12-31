"""Exercise batch landing with real temporary catalogues and mocked sprite and Git operations."""
import argparse
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from tools import batch


class InPlaceTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        self.sources = self.root / "sources"
        self.sources.mkdir()
        self.ids = ["gen1/0001-first", "gen9/0906-second"]
        self.args = argparse.Namespace(batch="faces", in_place=True, said_good=self.ids, spu="spu", review=None)
        self.data, self.events = {}, {}

        def mock(obj, field, *args, **kwargs):
            p = patch.object(obj, field, *args, **kwargs)
            self.addCleanup(p.stop)
            return p.start()

        mock(batch, "ROOT", self.root)
        mock(batch, "LIBRARY", self.root)
        mock(batch, "BATCHES", self.root / "batches")
        mock(batch.provenance, "ROOT", self.root)
        for base, ids in ((self.root, self.ids[:1]), (self.sources, self.ids)):
            rows = []
            for sid in ids:
                target = base / f"{sid}.spu"
                self.data[target] = str(target).encode()
                rows.append({"id": sid, "number": 1, "name": "Keep", "gaps": 0,
                             "file": str(target.relative_to(self.root)),
                             "thumb": str((base / f"thumbs/{sid}.png").relative_to(self.root))})
            (base / "index.json").write_text(json.dumps({"sprites": rows, "gaps": [["missing"]]}))
        self.indexes = {p: p.read_bytes() for p in (self.root / "index.json", self.sources / "index.json")}
        self.targets = [self.root / f"{self.ids[0]}.spu", self.sources / f"{self.ids[1]}.spu"]
        self.entries = []
        for sid, target in zip(self.ids, self.targets):
            row = dict(id=sid, name="Candidate", file=f"{sid}.spu")
            self.entries.append(row)
            self.data[batch.folder("faces") / row["file"]] = sid.encode()
            self.events[sid.encode()] = [{"input_sha256": batch.provenance.digest(self.data[target])}]
        batch.write("faces", {"sprites": self.entries})
        for field in ("is_file", "exists", "read_bytes"):
            original = getattr(Path, field)
            def fake(path, original=original):
                if path.suffix == ".spu":
                    return self.data[path] if original.__name__ == "read_bytes" else path in self.data
                return original(path)
            mock(Path, field, fake)
        mock(batch.provenance, "read_data", side_effect=lambda data: (None, [], self.events[data]))
        self.prepare = mock(batch.provenance, "prepare", return_value=("key", {}))
        self.check = mock(batch.provenance, "check")
        mock(batch.provenance, "append")
        mock(batch.provenance, "retire")
        mock(batch.provenance, "batch_logs", return_value=[f"provenance/{sid}.jsonl" for sid in self.ids] +
             ["provenance/gen1/withdrawn.jsonl"])
        mock(batch, "layout", return_value=[])
        self.gaps = mock(batch, "gaps", return_value=[["missing"]])
        mock(batch, "waiting")
        self.move = mock(batch.shutil, "move")
        self.run = mock(batch, "run")
        self.git = mock(batch, "git", return_value="")

    def test_mixed_batch_updates_each_input_without_reordering_or_promoting(self):
        batch.land(self.args)
        self.assertEqual([call.args[1] for call in self.move.call_args_list], self.targets)
        self.assertEqual([call.args[0] for call in self.prepare.call_args_list], self.targets)
        for call in self.prepare.call_args_list:
            self.assertEqual(call.kwargs["operation"], "approve")
            self.assertEqual(call.kwargs["basis"].relative_to(batch.BATCHES).parts[0], "faces")
        self.assertEqual(self.check.call_count, 2)
        self.assertEqual(self.run.call_args.args[-1], str(self.sources / f"thumbs/{self.ids[1]}.png"))
        for path, data in self.indexes.items():
            self.assertEqual(path.read_bytes(), data)
        added, committed, pushed = (c.args for c in self.git.call_args_list[-3:])
        paths = added[added.index("--") + 1:]
        self.assertEqual(paths, committed[committed.index("--") + 1:])
        self.assertEqual(set(paths), {"batches/index.json", "provenance/gen1/withdrawn.jsonl",
                                      f"{self.ids[0]}.spu", f"sources/{self.ids[1]}.spu",
                                      f"thumbs/{self.ids[0]}.png", f"sources/thumbs/{self.ids[1]}.png",
                                      *(f"provenance/{sid}.jsonl" for sid in self.ids)})
        self.assertEqual(pushed, ("push", "-q", "origin", "HEAD"))

    def test_attributes_delegated_decisions_to_the_actual_reviewer(self):
        self.args.reviewer = "Codex (delegated portrait review)"
        self.args.said_good = [self.ids[0]]
        batch.land(self.args)
        self.assertEqual(self.prepare.call_args.kwargs["by"], self.args.reviewer)
        self.assertEqual(self.move.call_count, 1)
        self.assertEqual(batch.read("faces")["sprites"], self.entries[1:])
        self.assertIn(self.args.reviewer, self.git.call_args_list[-2].args[3])

    def test_reviewer_name_is_never_an_approval(self):
        self.args.said_good = []
        self.args.reviewer = "Codex"
        with self.assertRaises(SystemExit):
            batch.land(self.args)
        self.prepare.assert_not_called()
        self.git.assert_not_called()

    def test_previously_tracked_batch_deletions_are_staged(self):
        self.git.return_value = "batches/faces/thumbs/gen9/0906-second.png"
        batch.land(self.args)
        self.assertIn("batches/faces", self.git.call_args_list[-3].args)
        self.assertIn("batches/faces", self.git.call_args_list[-2].args)

    def test_change_to_source_gaps_only_updates_its_entry(self):
        self.gaps.side_effect = [[["missing"]], [["different"]]]
        batch.land(self.args)
        index = json.loads((self.sources / "index.json").read_text())
        self.assertEqual(index["gaps"], [["missing"], ["different"]])
        self.assertEqual([r["gaps"] for r in index["sprites"]], [0, 1])
        self.assertEqual(index["sprites"][1]["name"], "Keep")

    def test_missing_or_stale_latest_revision_blocks_the_whole_selection(self):
        events = self.events[self.ids[1].encode()]
        for suspect in ([], events + [{"input_sha256": "stale"}]):
            self.events[self.ids[1].encode()] = suspect
            with self.assertRaises(SystemExit):
                batch.land(self.args)
        self.move.assert_not_called()
        self.git.assert_not_called()

    def test_does_not_accept_an_older_source_or_an_ambiguous_digest(self):
        old = self.data[self.sources / f"{self.ids[0]}.spu"]
        self.events[self.ids[0].encode()] = [{"input_sha256": batch.provenance.digest(old)}]
        with self.assertRaises(SystemExit):
            batch.land(self.args)
        self.data[self.targets[0]] = old
        with self.assertRaises(SystemExit):
            batch.land(self.args)
        self.move.assert_not_called()

    def test_no_old_group_alias_or_unindexed_target(self):
        self.args.said_good = ["gen2/0001-first"]
        with self.assertRaises(SystemExit):
            batch.land(self.args)
        self.args.said_good = self.ids
        (self.sources / "index.json").write_text('{"sprites":[]}')
        with self.assertRaises(SystemExit):
            batch.land(self.args)
        self.move.assert_not_called()
