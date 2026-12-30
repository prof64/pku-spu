"""Exercise import attribution in memory without changing any sprite files."""
from hashlib import sha256
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

try:
    from tools import consolidate as importer
except ModuleNotFoundError as exc:
    if exc.name not in ("numpy", "PIL"):
        raise
    raise unittest.SkipTest("The PMD importer requires numpy and Pillow") from exc


SOURCE = "pmd-collab"
ABOUT = {"source": importer.PMD, "licence": importer.PMD_LICENCE, "tool": [3, "portrait", "map"],
         "repository": "https://github.com/PMDCollab/SpriteCollab", "commit": "1" * 40}


class ImportHistoryTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        face = self.root / "portrait/0002"
        sheet = self.root / "sprite/0002"
        shiny = face / "0000/0001"
        shiny.mkdir(parents=True)
        sheet.mkdir(parents=True)
        png = importer.png_write(1, 1, 6, 8, bytes([10, 20, 30, 255]))
        for file in (face / "Normal.png", face / "Happy.png", shiny / "Normal.png", sheet / "Idle-Anim.png"):
            file.write_bytes(png)
        (face / "credits.txt").write_text("date\tprior\tOLD\tUnspecified\tHappy\n")
        (sheet / "AnimData.xml").write_text(
            "<Anims><Anim><Name>Idle</Name><FrameWidth>1</FrameWidth><FrameHeight>1</FrameHeight>"
            "<Durations><Duration>3</Duration></Durations></Anim>"
            "<Anim><Name>Walk</Name><CopyOf>Idle</CopyOf></Anim></Anims>")
        tracker = {"0002": {"name": "Example", "portrait_credit": {"primary": "artist"},
                            "sprite_credit": {"primary": "CHUNSOFT"}, "subgroups": {
                                "0000": {"name": "", "subgroups": {
                                    "0001": {"portrait_credit": {"primary": "artist"}}}}}}}
        self.found = importer.pmd_found(self.root, tracker, {"artist": ("Artist", "")}, "0002", "0000", {})
        self.sprite = importer.Sprite()
        importer.merge(self.sprite, self.found, SOURCE, ABOUT)
        self.sprite = importer.Sprite.parse(self.sprite.encode())

    def test_evidence_names_the_actual_files_and_variants(self):
        receipt = importer.took(self.sprite, SOURCE)
        self.assertEqual(receipt["key"], "0002/0000")
        self.assertEqual(receipt["commit"], ABOUT["commit"])
        self.assertEqual(receipt["licence"], ABOUT["licence"])
        portrait = receipt["inputs"]["portrait"]
        self.assertEqual(portrait["names"]["portrait-happy"], "Happy")
        self.assertIn("prior", portrait["variants"][0]["credit_log"][0])
        self.assertEqual(portrait["variants"][1]["path"], "portrait/0002/0000/0001")
        self.assertTrue(portrait["variants"][1]["shiny"])
        self.assertEqual(portrait["variants"][1]["tracker_credit"]["primary"], "artist")
        self.assertEqual(portrait["variants"][1]["credits"], ["Artist"])
        self.assertEqual(receipt["inputs"]["map"]["names"]["walk"], {"action": "Walk", "sheet": "Idle"})
        hashes = {p: digest for part in receipt["inputs"].values() for p, digest in part["files_sha256"].items()}
        self.assertEqual(hashes, {p.relative_to(self.root).as_posix(): sha256(p.read_bytes()).hexdigest()
                                  for p in self.root.rglob("*") if p.is_file()})
        self.assertEqual(receipt["output_sha256"], importer.import_digest(self.sprite, SOURCE))

    def test_refresh_preserves_previous_credits(self):
        prior = importer.credits_of(self.sprite)
        self.found.credits = [{"part": "portrait", "role": "author", "name": "Additional artist"}]
        importer.merge(self.sprite, self.found, SOURCE, dict(ABOUT, commit="2" * 40))
        rows = importer.credits_of(self.sprite)
        self.assertTrue(all(r in rows for r in prior))
        self.assertIn(self.found.credits[0], rows)

    def test_partial_rerun_and_unreviewed_overwrites_do_not_remove_art(self):
        before = self.sprite.encode()
        original_map, self.found.map = self.found.map, None
        with self.assertRaisesRegex(ValueError, "partially"):
            importer.merge(self.sprite, self.found, SOURCE, ABOUT, review="cannot drop map")
        self.assertEqual(self.sprite.encode(), before)
        self.found.map = original_map
        self.sprite.palettes[0]["colors"][0] = (20, 30, 40, 255)
        edited = self.sprite.encode()
        with self.assertRaisesRegex(ValueError, "--review"):
            importer.merge(self.sprite, self.found, SOURCE, ABOUT)
        self.assertEqual(self.sprite.encode(), edited)
        self.assertTrue(importer.merge(self.sprite, self.found, SOURCE, ABOUT, review="reviewed the edited palette"))

    def test_legacy_receipt_and_source_collisions(self):
        sprite = importer.Sprite.parse(self.sprite.encode())
        receipt = importer.took(sprite, SOURCE)
        del receipt["output_sha256"]
        sprite.set_extra("import/pmd-collab.json", json.dumps(receipt).encode())
        with self.assertRaisesRegex(ValueError, "predates edit checks"):
            importer.merge(sprite, self.found, SOURCE, ABOUT)
        self.found.key = "0002/0001"
        with self.assertRaisesRegex(ValueError, "another source form"):
            importer.merge(self.sprite, self.found, SOURCE, ABOUT, review="cannot redirect an existing import")

    def test_receipt_must_be_accepted_before_writing(self):
        with patch("provenance.record", side_effect=ValueError("stale")) as record, patch.object(self.sprite, "write") as write:
            with self.assertRaisesRegex(ValueError, "stale"):
                importer.store(self.sprite, self.root / "untouched.spu", "import", "source@revision")
            self.assertEqual(record.call_args.args[1], self.sprite.encode())
            write.assert_not_called()

    def test_archive_requires_a_revision(self):
        for bad in (None, "unknown", "../foo", "1" * 7):
            with self.assertRaises(SystemExit):
                importer.revision(self.root, bad)
        self.assertEqual(importer.revision(self.root, "2" * 40), "2" * 40)
