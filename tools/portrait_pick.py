"""Select the normal, neutral portrait the reviewer saw from a larger draft.

Use prepare(candidate, preview_png, output) before portrait_batch.stage and
batch.py land --in-place. All images except the approved portrait retain
their original decoded pixels, including the shiny palette of that drawing.
"""
from hashlib import sha256
import json
from pathlib import Path
import shutil

import numpy as np
from PIL import Image

if __package__:
    from . import portrait_edit as editor, portrait_inputs as inputs, provenance
else:
    import portrait_edit as editor, portrait_inputs as inputs, provenance

ROOT = Path(__file__).resolve().parents[1]


def paired(placed, approved, palettes):
    """Encode independently approved RGBA pixels without changing shiny."""
    normal = placed["normal"]
    shiny = placed["shiny"]
    indices = placed["indices"].copy()
    opacity = normal[..., 3].copy()
    if not np.isin(opacity, (0, 255)).all() or not np.array_equal(opacity, shiny[..., 3]):
        raise ValueError("Expected an unedited portrait with the original shared mask")
    existing = np.stack(palettes, axis=1).astype(np.uint8)
    lookup = {p.tobytes(): i for i, p in enumerate(existing)}
    extra = []
    for y, x in zip(*np.where((normal != approved).any(-1))):
        pair = np.stack((approved[y, x], shiny[y, x]))
        # At different coverages each palette needs its own RGBA value.
        # The shared drawing opacity must not reduce either one further.
        opacity[y, x] = 255
        key = pair.tobytes()
        if key not in lookup:
            lookup[key] = len(existing) + len(extra)
            extra.append(pair)
        indices[y, x] = lookup[key]
    return (indices, opacity), extra


def prepare(candidate, preview_png, output):
    candidate, preview_png, output = map(Path, (candidate, preview_png, output))
    if output.exists() or output.resolve().is_relative_to(ROOT):
        raise ValueError("Choose a new path outside the library for the staged copy")
    draft = inputs.Sprite.read(candidate)
    record = json.loads(draft.extra(editor.RECEIPT))
    sid = record["id"]
    filename = record["input"]
    if (not provenance.ID.fullmatch(filename) or filename not in
            (f"{sid}.spu", f"sources/{sid}.spu")):
        raise ValueError("Unexpected portrait source")
    source = ROOT / filename
    data = source.read_bytes()
    provenance.validate_file(filename, data)
    if sha256(data).hexdigest() != record["input_sha256"]:
        raise ValueError(f"{sid}: the library has moved since review")
    src = inputs.Sprite.parse(data)
    if src.extra(editor.RECEIPT):
        raise ValueError(f"{sid}: already has a portrait receipt")
    before = inputs._placed(src)
    approved = inputs._placed(draft)["portrait"]["normal"]
    with Image.open(preview_png) as im:
        if not np.array_equal(approved, np.asarray(im.convert("RGBA"))):
            raise ValueError(f"{sid}: candidate differs from the reviewed image")
    change, extra = paired(before["portrait"], approved, [p["colors"] for p in src.palettes])
    record["drawings"] = [d for d in record["drawings"] if d["drawing"] == "portrait"]
    if len(record["drawings"]) != 1 or not record["drawings"][0]["changed"]:
        raise ValueError("A single changed neutral portrait is required")
    record["selection"] = {
        "drawing": "portrait", "palette": "normal",
        "rgba_sha256": sha256(approved.tobytes()).hexdigest(),
        "preview_sha256": sha256(preview_png.read_bytes()).hexdigest(),
        "candidate_sha256": sha256(candidate.read_bytes()).hexdigest(),
        "tool_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
    }
    record["attribution"]["note"] = "Apply only the reviewed regular neutral portrait. Preserve all other expressions and the shiny artwork."
    output.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, output)
    if output.read_bytes() != data:
        raise ValueError("Sprite changed during preparation")
    editor.edit(output, {"portrait": change}, record, colors=extra)
    after = inputs._placed(inputs.Sprite.read(output))
    for key in before:
        for palette in ("normal", "shiny"):
            expected = approved if (key, palette) == ("portrait", "normal") else before[key][palette]
            if not np.array_equal(after[key][palette], expected):
                raise ValueError(f"{sid}: unexpected change to {key}/{palette}")
    return record["selection"]
