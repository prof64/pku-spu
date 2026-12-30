"""In-memory Smeargle responses. No sprite files or running engine required."""
import base64
from hashlib import sha256
import json
from pathlib import Path
from types import SimpleNamespace
import unittest
from unittest.mock import Mock, patch

try:
    import numpy as np
except ModuleNotFoundError as exc:
    raise unittest.SkipTest("Portrait edits require numpy") from exc

from tools import portrait_edit as pe


def fixture():
    s = pe.Sprite()
    s.palettes = [dict(id=k, name=k, colors=[(1, 2, 3, 255)]) for k in ("normal", "shiny")]
    s.views = [dict(id=k, name=k, x=-20, y=-40, width=40, height=40, parts=[], light=None)
               for k in ("portrait", "battle")]
    for i in range(2):
        s.set_color_sheet(i, 40, 40, [0]*1600, [255]*1600)
    s.drawings = [dict(id="portrait", name="Face", places=[(0, 0, 40, 40, -20, -40), None])]
    s.extras = [("credits.json", b"original credits"), ("import/pmd-collab.json", b"original import"),
                (pe.LOG, b'{"version":1,"events":[{"tool":"new_sprite"}]}')]
    return s


class PortraitEditTests(unittest.TestCase):
    def setUp(self):
        self.original = fixture().encode()
        self.receipt = {"attribution": {"contributor": "Test", "source": "Fixture"}, "method": 1}
        self.indices = np.zeros((40, 40), np.int32)
        self.opacity = np.full((40, 40), 255, np.uint8)
        self.opacity[0, :2] = [0, 111]
        self.changes = {"portrait": (self.indices, self.opacity)}
        self.colors = [[[1, 2, 4, 0], [5, 6, 7, 233]]]
        self.indices[0, :2] = 1

    def saved(self):
        s = fixture()
        s.set_color_sheet(0, 40, 40, self.indices.ravel().tolist(), self.opacity.ravel())
        for p, c in zip(s.palettes, self.colors[0]):
            p["colors"].append(tuple(c))
        s.set_extra(pe.RECEIPT, json.dumps(self.receipt, sort_keys=True).encode())
        event = dict(input_sha256=sha256(self.original).hexdigest(), tool="batch",
                     attribution=self.receipt["attribution"])
        s.set_extra(pe.LOG, json.dumps({"version": 1, "events": [{"tool": "new_sprite"}, event]}).encode())
        return s

    def run_edit(self, saved, **kwargs):
        path = Path("staged.spu")
        with patch.object(Path, "resolve", return_value=path), \
                patch.object(Path, "read_bytes", side_effect=[self.original, saved.encode()]), \
                patch.object(pe, "_batch") as batch:
            event = pe.edit(path, self.changes, self.receipt, port=55121, **kwargs)
            self.assertEqual(event["attribution"], self.receipt["attribution"])
            batch.assert_called_once()
            return batch.call_args.args

    def test_one_indexed_batch_keeps_shiny_and_transparent_indices(self):
        path, port, calls, attribution = self.run_edit(self.saved(), colors=self.colors)
        self.assertEqual(path, Path("staged.spu"))
        self.assertEqual((port, attribution), (55121, self.receipt["attribution"]))
        self.assertEqual([c["tool"] for c in calls], ["add_colors", "set_colors", "set_picture", "set_extra"])
        self.assertEqual(calls[0]["args"]["colors"], [self.colors[0][0]])
        self.assertEqual(calls[1]["args"], {"palette": "shiny", "colors": [self.colors[0][1]], "from": 1})
        self.assertEqual(calls[2]["args"]["rows"][0].split()[:3], ["1", "1", "0"])
        self.assertEqual(calls[2]["args"]["opacity"][0].split()[:3], ["0", "111", "255"])
        self.assertEqual(json.loads(base64.b64decode(calls[3]["args"]["base64"])), self.receipt)

    def test_no_palette_call_for_existing_indices(self):
        self.indices.fill(0)
        saved = self.saved()
        saved.palettes = fixture().palettes
        calls = self.run_edit(saved)[2]
        self.assertEqual([c["tool"] for c in calls], ["set_picture", "set_extra"])

    def test_reject_unknown_index_or_invalid_pair_before_open(self):
        with patch.object(Path, "read_bytes", return_value=self.original), patch.object(pe, "_batch") as batch:
            for colors in (None, [[0, 0, 0, 1]], [[[256]*4, [0]*4]]):
                with self.assertRaises(ValueError):
                    pe.edit(__file__, self.changes, self.receipt, colors=colors)
            self.changes["portrait"] = (self.indices, self.opacity.astype(int) + 1)
            with self.assertRaises(ValueError):
                pe.edit(__file__, self.changes, self.receipt, colors=self.colors)
            batch.assert_not_called()

    def test_reject_unintended_edits_after_save(self):
        for mutate in (lambda s: s.set_extra("credits.json", None),
                       lambda s: s.set_extra("import/pmd-collab.json", b"changed"),
                       lambda s: s.set_extra(pe.LOG, None),
                       lambda s: s.set_extra(pe.RECEIPT, b"{}"),
                       lambda s: s.palettes[1]["colors"].reverse(),
                       lambda s: s.set_color_sheet(1, 40, 40, [0]*1600, [0]*1600),
                       lambda s: s.set_color_sheet(0, 40, 40, [0]*1600, [255]*1600)):
            saved = self.saved()
            mutate(saved)
            with self.assertRaises(ValueError):
                self.run_edit(saved, colors=self.colors)

    def test_batch_error_still_closes_only_its_session(self):
        request = Mock(return_value=b'{"id":"one","file":"staged.spu","steps":0}')
        client = SimpleNamespace(_request=request, Sprite=type("Fake", (), {"batch": Mock(side_effect=RuntimeError)}))
        with patch.object(pe, "_client", return_value=client), self.assertRaises(RuntimeError):
            pe._batch(Path("staged.spu"), 0, [], {})
        request.assert_called_with("POST", "/close", {"session": "one"})
