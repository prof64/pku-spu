#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# dependencies = ["pillow", "numpy"]
# ///
"""New whole-body poses for a sprite's moves, drawn by an image model from the sprite itself.

A move sometimes needs a pose the art does not have (down on all fours, lying fainted). Drawn by
hand, pixel by pixel, such a pose came out crude next to the game's own art. Drawn by an image model
that is shown the sprite, then snapped to the sprite's own pixel grid and palette, it comes out in the
same style. This tool does that; tools/animate.py then shows the result in a move (POSES, "body").

    uv run tools/pose.py ref  SPRITE.spu VIEW OUT.png            the reference the model is shown
    uv run tools/pose.py rest SPRITE.spu VIEW OUT.png            the sprite at rest as a pose picture (to `edit` from)
    uv run tools/pose.py draw SPRITE.spu VIEW OUT_PREFIX --pose "..." [--like POSE.png] [--n 3]
    uv run tools/pose.py edit SPRITE.spu VIEW POSE.png OUT_PREFIX --change "..." [--look female]
    uv run tools/pose.py snap SPRITE.spu GENERATED.png OUT.png [--ref PREFIX.ref.png]
    uv run tools/pose.py numbers SPRITE.spu POSE.png              the pose as color numbers (for lighting rules)

`draw` shows the model the sprite at rest in that view (the Idle's first tick, enlarged 8 times on
magenta) and asks for the same creature in the pose described; `--like` adds a picture of the pose
already drawn for the other view, so both views agree. It asks `--n` times at once, snaps every
answer to the sprite's pixel grid and its palette (exact colors; the palette's first color, which the
art leaves unused, is never chosen), and writes OUT_PREFIX-1.png ... (native pixels, transparent),
the answers as the model gave them (OUT_PREFIX-1.model.png ...), the prompt (OUT_PREFIX.prompt.txt)
and OUT_PREFIX-sheet.png: the sprite at rest beside every candidate at the same pixel size. Look at the
sheet and keep the candidate that is the same creature, the same size, in the pose asked for.
Keep its OUT_PREFIX-1.provenance.json and the prompt alongside the selected PNG, renaming
all three to the same stem. The receipt records the chosen model, hashes of the inputs,
model output and native PNG, and the grid and colors used to normalize it.

`edit` changes one thing in a pose already drawn and keeps the rest: the version a look needs (`--look
female` shows the model the sprite at rest in that look: "give the tail tip the female's heart-shaped notch"),
or eyes closed. `snap --ref` snaps again a drawing whose grid came out wrong (the creature too big or small).

Describe the pose the way an animator would: what touches the ground, where the head, each limb, the
tail and the ears are, the face (eyes shut for a faint). Say what to leave out when another part
draws it (a flame that keeps flickering on its own part: "draw the tail without its flame").

Needs GEMINI_API_KEY (Google's API, asked directly) or OPENROUTER_API_KEY in the environment. Each drawing
costs a few cents.
"""
import argparse, base64, concurrent.futures, json, math, os, re, subprocess, sys, tempfile, types, urllib.error, urllib.request
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path

import numpy as np
from PIL import Image
if __package__:
    from . import views
else:
    import views

ROOT = Path(__file__).resolve().parent.parent
MODEL = "google/gemini-nano-banana-2.1"
KEY = (255, 0, 255)
VIEWS = {
    "front": "the front battle view: the creature seen at three-quarters, facing image-left",
    "back": "the back battle view: the creature seen from behind at three-quarters, facing image-right",
}

PROMPT = """Asset: one complete pixel-art battle sprite of {name}, in the exact style of Pokémon Black 2 / White 2 battle sprites.

Input 1 is the original sprite ({view}), enlarged 8 times: every 8x8 block is one sprite pixel. It defines the creature's design, colors, outline, shading and pixel density.{like}

Redraw the same {name} in a NEW POSE: {pose}
Keep the camera of Input 1 ({view}). Keep the creature's size: the head and body are as many sprite pixels across as in Input 1.

PRESERVE: every marking, color and shape of the design in Input 1, its dark outline, and its shading with the light coming from the upper left.

DRAWING CRAFT: a uniform grid of sprite pixels, each shown as a crisp 8x8 block. A confident 1-pixel dark outline, deliberate stair steps, flat color clusters, only colors taken from Input 1. No blur, no antialiasing, no gradients, no dithering, no mixed pixel sizes, no smooth curves.

OUTPUT: only the one sprite on a solid flat magenta (#FF00FF) background, with a margin. No text, no shadow, no ground line, no frame, no effects."""

LIKE = "\n\nInput 2 shows the same pose already drawn from the other side. Match its pose exactly: the same limbs, head, ears and tail in the same places, seen from this camera."


EDIT = """Input 1 is a pixel-art battle sprite of {name} in the exact style of Pokémon Black 2 / White 2, enlarged 8 times: every 8x8 block is one sprite pixel.{look}

Change ONLY this: {change}
Keep every other sprite pixel of Input 1 exactly as it is: the same pose, the same size, the same colors, the same outline. Do not redraw, move, shade or clean up anything else.

OUTPUT: only the one sprite, enlarged 8 times like Input 1, on a solid flat magenta (#FF00FF) background, with a margin. No text, no shadow, no frame."""

LOOK = "\n\nInput 2 shows {name} at rest in its {look} look, enlarged the same way: take the difference this look makes from there."


def enlarge(png, out, k=8):
    """A native picture enlarged k times on magenta, as the model is shown it."""
    im = Image.open(png).convert("RGBA"); big = im.resize((im.width * k, im.height * k), Image.NEAREST)
    canvas = Image.new("RGBA", (big.width + 4 * k, big.height + 4 * k), KEY + (255,)); canvas.paste(big, (2 * k, 2 * k), big)
    canvas.convert("RGB").save(out); return out


def smeargle():
    out = subprocess.run([os.environ.get("SMEARGLE", "smeargle"), "python"], capture_output=True, text=True, check=True)
    mod = types.ModuleType("smeargle"); exec(out.stdout, mod.__dict__)
    # The two battle views are called front and back here, as in the motion files (tools/views.py).
    mod.Sprite = views.short_names(mod.Sprite); return mod


def palette(spu):
    """The sprite's normal palette as a list of (r, g, b), and its name."""
    s = smeargle().Sprite(spu)
    try:
        o = s.overview()
    finally:
        subprocess.run([os.environ.get("SMEARGLE", "smeargle"), "close", spu], capture_output=True)
    pal = next((p for p in o["palettes"] if p["id"] == "normal"), o["palettes"][0])
    palette.looks = {v["id"]: v["name"] for v in o["variants"]}
    return [tuple(int(c[i:i + 2], 16) for i in (1, 3, 5)) for c in pal["colors"]], o["name"]


def reference(spu, view, out, k=8, look=None):
    """The sprite at rest in one view (the Idle's first tick, as drawn; in a look if given), cropped, enlarged
    k times on magenta."""
    with tempfile.TemporaryDirectory() as tmp:
        copy = os.path.join(tmp, "ref.spu"); Path(copy).write_bytes(Path(spu).read_bytes())
        s = smeargle().Sprite(copy)
        try:
            idle = s.overview()["animations"][0]["id"]
            p = os.path.join(tmp, "ref.png")
            s.render(view=view, animation=idle, tick=0, scale=1, background="none", png=p, **({"variants": [look]} if look else {}))
            im = Image.open(p).convert("RGBA"); im.load()
        finally:
            subprocess.run([os.environ.get("SMEARGLE", "smeargle"), "close", copy], capture_output=True)
    im = im.crop(im.getbbox())
    big = im.resize((im.width * k, im.height * k), Image.NEAREST)
    canvas = Image.new("RGBA", (big.width + 4 * k, big.height + 4 * k), KEY + (255,))
    canvas.paste(big, (2 * k, 2 * k), big)
    canvas.convert("RGB").save(out)
    return im


def ask(model, prompt, images, out):
    """One drawing from the model, saved at out; None, or what went wrong. With GEMINI_API_KEY, Google's own
    API is asked (a Google model, named without "google/"); otherwise OpenRouter, with OPENROUTER_API_KEY."""
    if os.environ.get("GEMINI_API_KEY") and model.startswith("google/"):
        parts = [{"text": prompt}] + [{"inline_data": {"mime_type": "image/png", "data": base64.b64encode(data).decode()}}
                                      for data in images]
        body = {"contents": [{"parts": parts}], "generationConfig": {"responseModalities": ["IMAGE", "TEXT"]}}
        req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{model.split('/', 1)[1]}:generateContent",
                                     data=json.dumps(body).encode(),
                                     headers={"x-goog-api-key": os.environ["GEMINI_API_KEY"], "Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=600) as r:
                d = json.load(r)
        except urllib.error.HTTPError as e:
            return f"{model}: HTTP {e.code}: {e.read()[:300]!r}"
        for part in (d.get("candidates") or [{}])[0].get("content", {}).get("parts", []):
            data = part.get("inlineData") or part.get("inline_data")
            if data:
                Path(out).write_bytes(base64.b64decode(data["data"])); return None
        return f"no drawing came back: {str(d)[:300]}"
    content = [{"type": "text", "text": prompt}]
    for data in images:
        content.append({"type": "image_url", "image_url": {"url": "data:image/png;base64," + base64.b64encode(data).decode()}})
    body = {"model": model, "messages": [{"role": "user", "content": content}], "modalities": ["image", "text"]}
    req = urllib.request.Request("https://openrouter.ai/api/v1/chat/completions", data=json.dumps(body).encode(),
                                 headers={"Authorization": "Bearer " + os.environ["OPENROUTER_API_KEY"], "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=600) as r:
            d = json.load(r)
    except urllib.error.HTTPError as e:
        return f"{model}: HTTP {e.code}: {e.read()[:300]!r}"
    images = (d["choices"][0]["message"].get("images") or [])
    if not images:
        return f"no drawing came back: {str(d['choices'][0]['message'].get('content'))[:300]}"
    Path(out).write_bytes(base64.b64decode(images[0]["image_url"]["url"].split(",", 1)[1]))
    return None


def _lab(rgb):
    rgb = np.asarray(rgb, float) / 255.0
    rgb = np.where(rgb > 0.04045, ((rgb + 0.055) / 1.055) ** 2.4, rgb / 12.92)
    xyz = rgb @ np.array([[0.4124, 0.3576, 0.1805], [0.2126, 0.7152, 0.0722], [0.0193, 0.1192, 0.9505]]).T
    xyz = xyz / np.array([0.95047, 1.0, 1.08883])
    f = np.where(xyz > 0.008856, np.cbrt(xyz), 7.787 * xyz + 16 / 116)
    return np.stack([116 * f[..., 1] - 16, 500 * (f[..., 0] - f[..., 1]), 200 * (f[..., 1] - f[..., 2])], -1)


def _scores(signal, lo, hi, step=2):
    """For every grid size from lo to hi: (size, best offset, how well the color edges fall on that grid)."""
    out, n = [], len(signal)
    for p10 in range(int(lo * 10), int(hi * 10) + 1, step):
        p, best = p10 / 10, (0.0, 0.0)
        for ph10 in range(0, int(p * 10), 2):
            idx = np.round(np.arange(ph10 / 10, n, p)).astype(int)
            idx = idx[idx < n]
            score = signal[idx].sum() / max(1, len(idx)) ** 0.5
            if score > best[0]: best = (score, ph10 / 10)
        out.append((p, best[1], best[0]))
    return out


def _grid(signal, lo, hi):
    p, ph, _ = max(_scores(signal, lo, hi, 1), key=lambda q: q[2])
    return p, ph


def used(png, pal):
    """The palette numbers a native picture uses (exact colors)."""
    a = np.asarray(Image.open(png).convert("RGBA"))
    have = {tuple(int(v) for v in c[:3]) for c in a.reshape(-1, 4) if c[3] > 127}
    return sorted(i for i, c in enumerate(pal) if i and tuple(c) in have)


def snap(src, pal, out, cell=None, area=None, colors=None):
    """A generated drawing to native pixels: find its pixel grid, give every cell its most common palette
    color, clear the magenta background. Returns the native size and the grid found. `cell` fixes the
    grid's size. Edges fall on a grid's multiples too, so among the grids that fit, `area` (how many pixels
    the sprite covers at rest) picks the one that keeps the creature its own size. `colors`: the palette
    numbers it may use (those the art itself uses: the lighting knows what each of them is)."""
    im = np.asarray(Image.open(src).convert("RGB"), float)
    H, W, _ = im.shape
    edges_x = np.concatenate([[0], (np.abs(np.diff(im, axis=1)).sum(-1) > 60).sum(0)]).astype(float)
    edges_y = np.concatenate([[0], (np.abs(np.diff(im, axis=0)).sum(-1) > 60).sum(1)]).astype(float)
    keyed = np.abs(im - np.array(KEY, float)).sum(-1) < 160
    if cell:
        px = py = float(cell); _, phx = _grid(edges_x, px, px); _, phy = _grid(edges_y, py, py)
    else:
        sc = _scores(edges_x, 6, 48)
        top = max(s for _, _, s in sc)
        peaks = [q for i, q in enumerate(sc) if q[2] >= 0.4 * top and (i == 0 or q[2] >= sc[i - 1][2])
                 and (i == len(sc) - 1 or q[2] >= sc[i + 1][2])]
        if area:
            fg = float((~keyed).sum())
            px, phx, _ = min(peaks, key=lambda q: abs(math.log(fg / q[0] ** 2 / area)))
        else:
            px, phx, _ = max(peaks, key=lambda q: q[2])
        _, phx = _grid(edges_x, px, px)
        py, phy = _grid(edges_y, px * 0.97, px * 1.03)
    usable = list(colors or range(1, len(pal)))                       # the first color is the art's unused one
    lab_pal = _lab(np.array([pal[i] for i in usable]))
    nearest = np.argmin(((_lab(im.reshape(-1, 3))[:, None, :] - lab_pal[None]) ** 2).sum(-1), 1).reshape(H, W)
    keyed = np.abs(im - np.array(KEY, float)).sum(-1) < 160
    cols, rows = int((W - phx) // px), int((H - phy) // py)
    idx = np.full((rows, cols), -1, int)
    for r in range(rows):
        for c in range(cols):
            x0, y0 = phx + c * px, phy + r * py
            xa, ya = int(round(x0 + px * 0.25)), int(round(y0 + py * 0.25))
            xs, ys = slice(xa, max(int(round(x0 + px * 0.75)), xa + 1)), slice(ya, max(int(round(y0 + py * 0.75)), ya + 1))
            if keyed[ys, xs].mean() > 0.5: continue
            idx[r, c] = usable[np.bincount(nearest[ys, xs].ravel(), minlength=len(usable)).argmax()]
    ys, xs = np.where(idx >= 0)
    if not len(xs): sys.exit(f"{src}: nothing but background")
    idx = idx[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    rgba = np.zeros(idx.shape + (4,), np.uint8)
    for i, c in enumerate(pal):
        rgba[idx == i] = c + (255,)
    Image.fromarray(rgba, "RGBA").save(out)
    return dict(native=[idx.shape[1], idx.shape[0]], cell=round(px, 2),
                grid={"width": px, "height": py, "x": phx, "y": phy})


def file_hash(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def model_id(value):
    """Keep only a provider/model identifier, never a local path or URL."""
    if isinstance(value, str) and re.fullmatch(r"[\w][\w.:+-]*(?:/[\w][\w.:+-]*)?", value):
        if value not in (os.environ.get("GEMINI_API_KEY"), os.environ.get("OPENROUTER_API_KEY")):
            return value
    return None


def generate(options, prompt, inputs, source_hash, pose=None):
    """Send the very bytes named in each candidate's receipt. No paths, free text or API keys."""
    images = [Path(path).read_bytes() for path in inputs]
    if file_hash(options.spu) != source_hash:
        raise ValueError("The source sprite changed while preparing its references")
    prompt_file = Path(f"{options.prefix}.prompt.txt")
    prompt_file.write_text(prompt + "\n", encoding="utf-8")
    receipt = {"action": options.cmd, "view": options.view, "model": model_id(options.model),
               "source_spu_sha256": source_hash, "inputs_sha256": [sha256(image).hexdigest() for image in images],
               "prompt_sha256": sha256(prompt.encode()).hexdigest(), "prompt_file_sha256": file_hash(prompt_file)}
    if not receipt["model"]:
        receipt["model_sha256"] = sha256(options.model.encode()).hexdigest()
    if pose:
        receipt["source_pose_sha256"] = file_hash(pose)
    with concurrent.futures.ThreadPoolExecutor(options.n) as pool:
        errors = list(pool.map(lambda i: ask(options.model, prompt, images, f"{options.prefix}-{i}.model.png"),
                               range(1, options.n + 1)))
    return errors, receipt


def recorded_snap(src, pal, out, receipt, cell=None, area=None, colors=None):
    """A manual re-snap can be tied to a prior generation only by its exact model output."""
    receipt = dict(receipt)
    model_hash = file_hash(src)
    if receipt["action"] == "snap":
        raw = Path(src)
        previous = raw.with_name(raw.name.removesuffix(".model.png") + ".provenance.json")
        if raw.name.endswith(".model.png") and previous.is_file():
            data = previous.read_bytes()
            prior = json.loads(data)
            if prior.get("model_output_sha256") == model_hash:
                receipt["generation_receipt_sha256"] = sha256(data).hexdigest()
                receipt["model"] = model_id(prior.get("model"))
                if prior.get("view") in VIEWS:
                    receipt["view"] = prior["view"]
                for field in ("prompt_sha256", "prompt_file_sha256", "model_sha256"):
                    if re.fullmatch(r"[a-f0-9]{64}", str(prior.get(field))):
                        receipt[field] = prior[field]
                # Re-snapping to the same filename replaces the old receipt. Carry
                # the original generation inputs forward, separate from --ref.
                generation = prior.get("generation", prior)
                if isinstance(generation, dict) and generation.get("action") in ("draw", "edit"):
                    original = {"action": generation["action"]}
                    for field in ("source_spu_sha256", "source_pose_sha256", "tool_sha256"):
                        if re.fullmatch(r"[a-f0-9]{64}", str(generation.get(field))):
                            original[field] = generation[field]
                    inputs = generation.get("inputs_sha256")
                    if isinstance(inputs, list) and all(re.fullmatch(r"[a-f0-9]{64}", str(s)) for s in inputs):
                        original["inputs_sha256"] = inputs
                    receipt["generation"] = original
    info = snap(src, pal, out, cell, area, colors)
    receipt.update(version=1, time=datetime.now(timezone.utc).isoformat(timespec="seconds"),
                   tool_sha256=file_hash(__file__), model_output_sha256=model_hash, output_sha256=file_hash(out),
                   snap={**info, "requested_cell": cell, "area": area, "colors": list(colors or range(1, len(pal)))})
    Path(out).with_suffix(".provenance.json").write_text(json.dumps(receipt, indent=2, allow_nan=False) + "\n")
    return info


def sheet(images, out, k=4):
    ims = [Image.open(p).convert("RGBA") for p in images]
    H = max(i.height for i in ims) * k + 2 * k
    W = sum(i.width * k + 4 * k for i in ims) + 4 * k
    s = Image.new("RGBA", (W, H), (96, 104, 112, 255)); x = 4 * k
    for i in ims:
        big = i.resize((i.width * k, i.height * k), Image.NEAREST)
        s.paste(big, (x, H - k - big.height), big); x += big.width + 4 * k
    s.save(out)


def main(argv):
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = a.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("ref"); r.add_argument("spu"); r.add_argument("view"); r.add_argument("out")
    q = sub.add_parser("rest"); q.add_argument("spu"); q.add_argument("view"); q.add_argument("out")
    d = sub.add_parser("draw"); d.add_argument("spu"); d.add_argument("view"); d.add_argument("prefix")
    d.add_argument("--pose", required=True); d.add_argument("--like"); d.add_argument("--n", type=int, default=3)
    d.add_argument("--model", default=MODEL)
    d.add_argument("--colors", type=lambda s: [int(c) for c in s.split(",")], help="more palette numbers it may use")
    e = sub.add_parser("edit"); e.add_argument("spu"); e.add_argument("view"); e.add_argument("pose"); e.add_argument("prefix")
    e.add_argument("--change", required=True); e.add_argument("--look"); e.add_argument("--n", type=int, default=2)
    e.add_argument("--model", default=MODEL)
    e.add_argument("--colors", type=lambda s: [int(c) for c in s.split(",")], help="more palette numbers it may use")
    n = sub.add_parser("snap"); n.add_argument("spu"); n.add_argument("src"); n.add_argument("out"); n.add_argument("--cell", type=float)
    m = sub.add_parser("numbers"); m.add_argument("spu"); m.add_argument("png")
    n.add_argument("--ref", help="the reference the model was shown (the .ref.png): keeps the creature its size and colors")
    n.add_argument("--colors", type=lambda s: [int(c) for c in s.split(",")], help="more palette numbers it may use")
    o = a.parse_args(argv)
    if o.cmd == "ref":
        reference(o.spu, o.view, o.out); print(o.out); return
    if o.cmd == "rest":
        # the Idle's first tick, cropped, in the sprite's own colors: a start for `edit` when a pose is close
        # to standing (a bulb opening, settling down to sleep), which keeps the likeness better than a new drawing
        with tempfile.TemporaryDirectory() as tmp:
            big = os.path.join(tmp, "ref.png"); im = reference(o.spu, o.view, big)
        im.save(o.out); print(f"{o.out}: {im.width} x {im.height} px"); return
    source_hash = file_hash(o.spu)
    pal, name = palette(o.spu)
    if o.cmd == "numbers":
        # every pixel as its palette number in hex ("." clear), with column and row numbers: where a
        # lighting rule's rect goes (rects are in the picture's own pixels, top-left 0, 0)
        im = Image.open(o.png).convert("RGBA")
        index = {}
        for i, c in enumerate(pal):
            if i: index.setdefault(c, i)
        print("    " + "".join(str(x // 10 % 10) for x in range(im.width)))
        print("    " + "".join(str(x % 10) for x in range(im.width)))
        for y in range(im.height):
            row = "".join("." if a < 128 else format(index.get((r, g, b), 0), "x")
                          for r, g, b, a in (im.getpixel((x, y)) for x in range(im.width)))
            print(f"{y:3d} {row}")
        return
    if o.cmd == "snap":
        area = colors = None
        if o.ref:   # the reference the model was shown: 8 x 8 screen pixels for each of the sprite's
            r = np.asarray(Image.open(o.ref).convert("RGB"), float)
            area = float((np.abs(r - np.array(KEY, float)).sum(-1) >= 160).sum()) / 64
            have = {tuple(int(v) for v in c) for c in r.reshape(-1, 3)}
            colors = sorted({i for i, c in enumerate(pal) if i and tuple(c) in have} | set(o.colors or []))
        receipt = {"action": "snap", "source_spu_sha256": source_hash, "inputs_sha256": [file_hash(o.ref)] if o.ref else []}
        print(json.dumps(recorded_snap(o.src, pal, o.out, receipt, o.cell, area, colors))); return
    if not (os.environ.get("GEMINI_API_KEY") or os.environ.get("OPENROUTER_API_KEY")): sys.exit("needs GEMINI_API_KEY or OPENROUTER_API_KEY")
    if o.view not in VIEWS: sys.exit(f"view is one of {', '.join(VIEWS)}")
    prefix = Path(o.prefix); prefix.parent.mkdir(parents=True, exist_ok=True)
    if o.cmd == "edit":
        inputs = [enlarge(o.pose, f"{prefix}.input.png")]
        if o.look:
            if o.look not in palette.looks: sys.exit(f'no look "{o.look}" (the sprite has {", ".join(palette.looks)})')
            reference(o.spu, o.view, f"{prefix}.look.png", look=o.look); inputs.append(f"{prefix}.look.png")
        prompt = EDIT.format(name=name, change=o.change.strip(),
                             look=LOOK.format(name=name, look=palette.looks[o.look]) if o.look else "")
        area = float((np.asarray(Image.open(o.pose).convert("RGBA"))[..., 3] > 127).sum())
        colors = set(used(o.pose, pal)) | set(o.colors or [])
        if o.look:
            look_rest = Image.open(f"{prefix}.look.png").convert("RGB")   # enlarged on magenta: its colors are the look's
            have = {c for c in look_rest.getdata()}
            colors |= {i for i, c in enumerate(pal) if i and tuple(c) in have}
        errors, receipt = generate(o, prompt, inputs, source_hash, o.pose)
        made = [o.pose]
        for i, err in enumerate(errors, 1):
            if err: print(f"{prefix}-{i}: {err}"); continue
            got = recorded_snap(f"{prefix}-{i}.model.png", pal, f"{prefix}-{i}.png", receipt,
                                area=area, colors=sorted(colors))
            print(f"{prefix}-{i}.png: {got['native'][0]} x {got['native'][1]} px (grid {got['cell']})")
            made.append(f"{prefix}-{i}.png")
        sheet(made, f"{prefix}-sheet.png")
        print(f"{prefix}-sheet.png: the pose as it was, then each edit"); return
    ref = f"{prefix}.ref.png"; rest = reference(o.spu, o.view, ref)
    area = float((np.asarray(rest)[..., 3] > 127).sum())
    rest_png = f"{prefix}.rest.png"; rest.save(rest_png)
    colors = sorted(set(used(rest_png, pal)) | set(o.colors or []))
    inputs = [ref]
    if o.like:
        like = Image.open(o.like).convert("RGBA"); like = like.resize((like.width * 8, like.height * 8), Image.NEAREST)
        canvas = Image.new("RGBA", (like.width + 32, like.height + 32), KEY + (255,)); canvas.paste(like, (16, 16), like)
        canvas.convert("RGB").save(f"{prefix}.like.png"); inputs.append(f"{prefix}.like.png")
    prompt = PROMPT.format(name=name, view=VIEWS[o.view], pose=o.pose.strip(), like=LIKE if o.like else "")
    errors, receipt = generate(o, prompt, inputs, source_hash, o.like)
    made = [rest_png]
    for i, err in enumerate(errors, 1):
        if err: print(f"{prefix}-{i}: {err}"); continue
        got = recorded_snap(f"{prefix}-{i}.model.png", pal, f"{prefix}-{i}.png", receipt, area=area, colors=colors)
        print(f"{prefix}-{i}.png: {got['native'][0]} x {got['native'][1]} px (grid {got['cell']})")
        made.append(f"{prefix}-{i}.png")
    sheet(made, f"{prefix}-sheet.png")
    print(f"{prefix}-sheet.png: the sprite at rest, then each candidate")


if __name__ == "__main__":
    main(sys.argv[1:])
