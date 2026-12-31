"""The labels describe Specials. Only actual standard looks close gaps."""
import io
import json
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from tools import portrait_catalog as pc

SID = "gen1/0004-charmander"
KEY = "portrait-special-0"


class PortraitCatalogTests(unittest.TestCase):
    def setUp(self):
        self.entry = {"tags": ["shadowed", "happy"]}
        self.data = {
            "version": 1,
            "labels": {"expression": dict.fromkeys(pc.STANDARD, "Expression"), "effect": {"shadowed": "Dark"}},
            "portraits": {SID: {KEY: self.entry, "portrait-special-1": {"tags": []}}},
        }

    def test_library_vocabulary(self):
        labels, _ = pc.catalog((pc.ROOT / "docs/portrait-labels.json").read_text())
        self.assertTrue(set(pc.STANDARD) <= labels)

    def test_duplicate_keys_and_labels(self):
        with self.assertRaisesRegex(ValueError, "Duplicate key"):
            pc.catalog('{"portraits":{"x":{},"x":{}}}')
        for name in ["happy", "two words", "wrongCase"]:
            self.data["labels"]["effect"] = {name: "Test"}
            with self.assertRaisesRegex(ValueError, "label"):
                pc.catalog(json.dumps(self.data))

    def test_invalid_assignments(self):
        for tags in [None, "happy", ["unknown"], ["happy", "happy"]]:
            self.entry["tags"] = tags
            with self.assertRaisesRegex(ValueError, SID):
                pc.catalog(json.dumps(self.data))

    def test_tag_intersection(self):
        self.data["portraits"][SID]["portrait-special-2"] = {"tags": ["happy"]}
        with (patch.object(Path, "read_text", return_value=json.dumps(self.data)),
              patch("sys.argv", ["catalog", "--tag", "happy", "--tag", "shadowed"]),
              redirect_stdout(io.StringIO()) as output):
            pc.main()
        self.assertEqual(output.getvalue().splitlines(), [f"{SID} {KEY} shadowed happy"])

    def test_coverage_excludes_specials_and_counts_absent_neutral(self):
        rows = [(SID, None, {"portrait", "emotion_special-0"}), ("other", None, set())]
        with patch.object(pc, "inventory", return_value=rows):
            gaps = pc.gaps_by_form(Path("."))
        self.assertEqual(gaps[SID], list(pc.EMOTIONS))
        self.assertEqual(gaps["other"], list(pc.STANDARD))

    def test_active_primary_and_alternate_forms(self):
        base = dict(id=SID, name="Charmander", number=4, file="source.spu")
        other = dict(base, id=SID + "-alt", name="Charmander (Alt)", file="alternate.spu")
        indexes = [json.dumps({"sprites": [base, other]}), json.dumps({"sprites": [dict(base, file="approved.spu")]})]
        with (patch.object(Path, "read_text", side_effect=indexes * 2),
              patch.object(pc.Sprite, "read", return_value=pc.Sprite()) as read):
            self.assertEqual(pc.gaps_by_form(Path(".")), {SID: list(pc.STANDARD)})
            read.assert_called_once_with(Path("approved.spu"))
            self.assertEqual(set(pc.gaps_by_form(Path("."), forms=True)), {SID, other["id"]})

    def test_explicitly_unclassified_entries_count_and_wrong_targets_fail(self):
        sprite = pc.Sprite()
        sprite.views = [{"id": "portrait"}]
        sprite.drawings = [{"id": name} for name in ("portrait", KEY, "portrait-special-1")]
        sprite.looks = [{"id": slot, "replace": [(0, 0, i + 1)]} for i, slot in enumerate(pc.SPECIALS[:2])]
        _, assignments = pc.catalog(json.dumps(self.data))
        rows = [(SID, sprite, {"emotion_special-0", "emotion_special-1"})]
        with patch.object(pc, "inventory", return_value=rows):
            pc.check(Path("."), assignments)
            with self.assertRaisesRegex(ValueError, "Missing entries.*charmander"):
                pc.check(Path("."), {})
            with self.assertRaisesRegex(ValueError, "Stale.*other"):
                pc.check(Path("."), {**assignments, ("other", KEY): []})
            sprite.looks[0]["replace"] = [(0, 0, 2)]
            with self.assertRaisesRegex(ValueError, "does not select"):
                pc.check(Path("."), assignments)
