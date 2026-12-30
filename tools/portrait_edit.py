"""Apply one verified portrait edit to a caller's disposable copy using Smeargle.

edit(path, {drawing_id: (indices, opacity)}, receipt, port=None, colors=None)
accepts integer 40x40 arrays. Optional colors are (normal RGBA, shiny RGBA)
pairs appended starting at the previous palette length. No old indices change.
receipt is public JSON; its optional attribution object is passed
to Smeargle. Set SMEARGLE to choose the command. port (or SMEARGLE_PORT) must be
unused. By default a free loopback port is chosen. Sequential calls reuse our
private engine, close each file immediately, and stop our own child on exit.
Discard the staged copy on any error. This module never files library changes.
"""
import atexit
import base64
import json
import os
import socket
import subprocess
import time
import types
from hashlib import sha256
from pathlib import Path
from urllib.error import URLError

import numpy as np

if __package__:
    from .spufile import Sprite, png_read
else:
    from spufile import Sprite, png_read

RECEIPT = "portrait-matte.json"
LOG = "provenance.json"
_engines = {}


def _client(port):
    command = os.environ.get("SMEARGLE", "smeargle")
    key = (os.getpid(), command, port)
    if key in _engines and _engines[key][0].poll() is None:
        return _engines[key][1]
    client = types.ModuleType("smeargle")
    exec(subprocess.check_output([command, "python"], text=True), client.__dict__)
    # Never ask the CLI to upgrade or stop an existing engine.
    with socket.socket() as probe:
        probe.bind(("127.0.0.1", port))
        client.PORT = probe.getsockname()[1]
    client.BASE = f"http://127.0.0.1:{client.PORT}"
    child = subprocess.Popen([command, "engine", "--port", str(client.PORT)])

    @atexit.register
    def stop():
        if key[0] == os.getpid() and child.poll() is None:
            child.terminate()
            child.wait()

    for _ in range(200):
        if child.poll() is not None:
            break
        try:
            if json.loads(client._request("GET", "/health")).get("smeargle"):
                _engines[key] = (child, client)
                return client
        except URLError:
            time.sleep(.05)
    stop()
    raise RuntimeError("Smeargle engine did not start")


def _batch(path, port, calls, attribution):
    client = _client(port)
    # Use the Python client's transport to open and close, avoiding a CLI
    # subprocess per file. The edit itself uses its usual Sprite.batch.
    info = json.loads(client._request("POST", "/open", {"file": str(path)}))
    try:
        s = client.Sprite.__new__(client.Sprite)
        s.session, s.agent = info["id"], "portrait_edit"
        if info["file"] != str(path) or info["steps"]:
            raise RuntimeError(f"Expected a fresh Smeargle session for {path}")
        result = s.batch(intent="Refine portrait edges", calls=calls, attribution=attribution)
        if "file" in result:
            raise RuntimeError(result["file"])  # unsaved or draft
    finally:
        client._request("POST", "/close", {"session": info["id"]})


def _portraits(sprite):
    at = sprite.find(sprite.views, "portrait")
    if at is None:
        raise ValueError("Missing portrait view")
    v = sprite.views[at]
    if (v["width"], v["height"], v["x"], v["y"]) != (40, 40, -20, -40) or v["light"]:
        raise ValueError("Expected an unlit 40x40 portrait view")
    width, height, data = png_read(v["color"], 4)
    sheet = np.frombuffer(data, ">u2").reshape(height, width, 2)
    pictures = {}
    for drawing in sprite.drawings:
        place = drawing["places"][at]
        if place is not None:
            x, y = place[:2]
            if place[2:] != (40, 40, -20, -40) or x+40 > width or y+40 > height:
                raise ValueError(f"Unexpected portrait placement {place}")
            pictures[drawing["id"]] = sheet[y:y+40, x:x+40].tobytes()
    return pictures


def _unchanged(sprite):
    """Compare decoded content, ignoring only portrait packing and the two logs."""
    at = sprite.find(sprite.views, "portrait")
    views = []
    for i, v in enumerate(sprite.views):
        layers = {k: png_read(v[k], 4) if i != at and v[k] else None for k in ("color", "light")}
        views.append({**v, **layers})
    drawings = [{**d, "places": d["places"][:at] + d["places"][at+1:]} for d in sprite.drawings]
    extras = sorted((k, v) for k, v in sprite.extras if k not in (LOG, RECEIPT))
    return {**vars(sprite), "views": views, "drawings": drawings, "extras": extras}


def _rows(array):
    return [" ".join(map(str, row)) for row in array.tolist()]


def _append_colors(original, colors):
    if colors is None or not len(colors):
        return []
    pairs = np.asarray(colors)
    if (pairs.shape != (len(colors), 2, 4) or pairs.dtype.kind not in "iu"
            or pairs.min() < 0 or pairs.max() > 255):
        raise ValueError("Expected pairs of normal and shiny RGBA bytes")
    if [p["id"] for p in original.palettes] != ["normal", "shiny"]:
        raise ValueError("Appending portrait colors requires normal and shiny palettes")
    start = len(original.palettes[0]["colors"])
    if start + len(pairs) > 65536:
        raise ValueError("Too many palette colors")
    normal, shiny = pairs.transpose(1, 0, 2).tolist()
    # Extend only our in-memory expectation for the decoded comparison.
    for palette, tail in zip(original.palettes, (normal, shiny)):
        palette["colors"].extend(map(tuple, tail))
    return [{"tool": "add_colors", "args": {"colors": normal}},
            {"tool": "set_colors", "args": {"palette": "shiny", "from": start, "colors": shiny}}]


def edit(path, changes, receipt, *, port=None, colors=None):
    """Save one attributed batch, verify it from disk, and return the new edit event."""
    path = Path(path).resolve(strict=True)
    raw = path.read_bytes()
    original = Sprite.parse(raw)
    expected = _portraits(original)
    if not changes or not changes.keys() <= expected.keys():
        raise ValueError("Supply existing portrait drawings")
    calls = _append_colors(original, colors)
    for name, pair in changes.items():
        indices, opacity = map(np.asarray, pair)
        for a, limit in ((indices, len(original.palettes[0]["colors"])), (opacity, 256)):
            if a.shape != (40, 40) or a.dtype.kind not in "iu" or a.min() < 0 or a.max() >= limit:
                raise ValueError(f"{name}: expected 40x40 integers in 0..{limit-1}")
        cells = np.empty((40, 40, 2), dtype=">u2")
        cells[..., 0] = indices
        cells[..., 1] = opacity.astype(np.uint16) * 257
        expected[name] = cells.tobytes()
        # Numeric tokens preserve even the color index of a fully transparent cell.
        calls.append({"tool": "set_picture", "args": {"view": "portrait", "drawing": name,
                      "rows": _rows(indices), "opacity": _rows(opacity)}})
    note = json.dumps(receipt, sort_keys=True, allow_nan=False, ensure_ascii=False).encode()
    calls.append({"tool": "set_extra", "args": {"path": RECEIPT, "base64": base64.b64encode(note).decode()}})
    digest = sha256(raw).hexdigest()
    attribution = receipt.get("attribution") or {"source": f"SPU sha256:{digest}",
                                                "note": "Programmatic portrait edge correction"}
    _batch(path, int(os.environ.get("SMEARGLE_PORT", 0) if port is None else port), calls, attribution)

    saved = Sprite.read(path)
    if _portraits(saved) != expected:
        raise ValueError(f"{path}: portrait indices or opacity differ")
    if _unchanged(original) != _unchanged(saved):
        raise ValueError(f"{path}: unrelated sprite data changed")
    prior = json.loads(original.extra(LOG) or b'{"events":[]}')["events"]
    log = json.loads(saved.extra(LOG) or b'{}')
    events = log.get("events", [])
    if (saved.extra(RECEIPT) != note or log.get("version") != 1 or not events or events[:-1] != prior
            or events[-1].get("tool") != "batch" or events[-1].get("input_sha256") != digest
            or events[-1].get("attribution") != attribution):
        raise ValueError(f"{path}: missing or changed receipt or history")
    return events[-1]
