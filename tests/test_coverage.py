"""Run from the library root with python3 -m unittest discover -s tests."""
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from tools.coverage import EMOTIONS, MAP, MOVES, Sprite, features, group_of, inventory, report


def example(views, motions):
    """Construct only the fields used in the report, without writing any sprite files."""
    sprite = Sprite()
    sprite.views = [dict(id=v, color=True, light=False) for v in views]
    sprite.animations = [dict(id=name, motions=[{"tracks": [{"image": [(0, 0)]}]} if v in active else None
                                                for v in views]) for name, active in motions.items()]
    return sprite


class CoverageTests(unittest.TestCase):
    def test_only_real_portrait_replacements_count(self):
        sprite = example(["portrait", "battle-front"], {"idle": {"portrait"}})
        sprite.drawings = [{"places": [True, True]}, {"places": [True, True]}, {"places": [None, True]}]
        sprite.looks = [
            dict(id="happy", replace=[(1, 0, 1)]),    # battle only
            dict(id="female", replace=[(0, 0, 1)]),   # no expression
            dict(id="sad", replace=[(0, 1, 0)]),      # not the displayed drawing
            dict(id="sigh", replace=[(0, 0, 2)]),     # no portrait drawing
        ]
        self.assertEqual(features(sprite, None), {"portrait", "female", "front"})
        sprite.looks = [dict(id=e, replace=[(0, 0, 1)]) for e in ("special-0", *EMOTIONS[:-1])]
        found = features(sprite, None)
        self.assertTrue({"emotion", "emotion_special-0", "emotion_happy"} <= found)
        self.assertNotIn("all_emotions", found)
        sprite.looks.append(dict(id=EMOTIONS[-1], replace=[(0, 0, 1)]))
        self.assertIn("all_emotions", features(sprite, None))

    def test_map_actions_do_not_complete_battle_animations(self):
        views = ["battle-front", "battle-back", *MAP]
        sprite = example(views, {move: set(views) for move in MOVES})
        self.assertIn("all6", features(sprite, []))
        sprite.animations[1]["motions"][1] = None
        found = features(sprite, ["layout:scale"])
        self.assertTrue({"battle", "map_attack", "map"} <= found)
        self.assertFalse({"attack", "all6", "lit", "layout", "complete", "walk"} & found)

    def test_mirrored_walk_and_facing_down_sleep(self):
        motions = {"walk": MAP, "sleep": {"map-down"}, "hop": {"map-up"}}
        self.assertTrue({"walk", "map_sleep", "map_hop"} <= features(example(list(MAP), motions), None))
        self.assertNotIn("walk", features(example([*MAP, "map-left"], motions), None))
        self.assertNotIn("walk", features(example(["map-down"], motions), None))

    def test_counting_forms_and_non_species(self):
        data = report([("gen2", 201, {"portrait", "front"}), ("gen2", 201, {"portrait", "back"}),
                       ("tandor", 201, {"portrait"}), ("props", 650, {"portrait"})])
        self.assertEqual(data["species"]["total"]["portrait"], 1)
        self.assertEqual(data["species"]["gen2"]["battle"], 0)
        self.assertEqual(data["entries"]["gen2"]["portrait"], 2)
        self.assertEqual(data["entries"]["total"]["portrait"], 4)
        self.assertEqual(group_of("gen5", 650), "props")
        self.assertEqual(group_of("gen5", 684), "eggs")
        self.assertEqual(group_of("gen6", 650), "gen6")

    def test_approved_file_supersedes_source_and_pending_revision(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            row = dict(id="gen1/0001-bulbasaur", number=1, file="approved.spu", gaps=0)
            for name, path in [("sources", "source.spu"), ("batches", "pending.spu"), (".", "approved.spu")]:
                (root / name).mkdir(exist_ok=True)
                (root / name / "index.json").write_text(json.dumps({
                    "gaps": [["view:portrait"]], "sprites": [dict(row, file=path)]}))
            with patch.object(Sprite, "read", return_value=example([], {})) as read:
                self.assertEqual(list(inventory(root)), [("gen1", 1, {"approved", "review"})])
                read.assert_called_once_with(root / "approved.spu")
