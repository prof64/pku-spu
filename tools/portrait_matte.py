"""Remove old PMD matte colors without resampling or repainting the interiors.

Fit the backdrop prior once from the pinned original portraits. Infer alpha on
the native pixel grid. Every new edge color must be a local foreground index
already present in the drawing, so the same matte works with the shiny palette.
"""
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
from PIL import Image

VERSION = 3
FRAME = np.zeros((40, 40), bool)
FRAME[[0, -1]] = FRAME[:, [0, -1]] = True
OFFSETS = [(0, 1), (0, -1), (1, 0), (-1, 0), (1, 1), (-1, -1), (1, -1), (-1, 1)]


def fit(checkout):
    """Learn recurring backdrop colors separately for each expression.

    Count distinct species to keep costumes and alternate forms from voting
    multiple times. A common paint color like white is a poor prediction when
    it is usually in the middle of faces. Keep only high precision candidates.
    """
    seen, outside = defaultdict(set), defaultdict(set)
    root = Path(checkout) / "portrait"
    for file in sorted(root.rglob("*.png")):
        parts = file.relative_to(root).parts
        if "^" in file.stem or (len(parts) >= 4 and parts[2] == "0001"):
            continue
        with Image.open(file) as im:
            if im.size != (40, 40):
                continue
            colors = im.convert("RGB")
        data = np.asarray(colors)
        border = Counter(map(bytes, data[FRAME]))
        for count, color in colors.getcolors(1600):
            key = (file.stem, bytes(color))
            seen[key].add(parts[0])
            if count >= 10 and border[key[1]] >= 3:
                outside[key].add(parts[0])
    model = defaultdict(list)
    for (emotion, color), species in outside.items():
        if (len(species) >= 6 and len(species) >= len(seen[emotion, color]) * 0.83
                and max(color) >= 145 and max(color) - min(color) >= 18):
            model[emotion].append(list(color))
    return {e: sorted(v) for e, v in model.items()}


def coded(a):
    rgb = a[..., :3].astype(np.int32)
    return (rgb[..., 0] << 16) + (rgb[..., 1] << 8) + rgb[..., 2]


def around(mask, diagonal=False):
    padded = np.pad(mask, 1)
    return np.logical_or.reduce([padded[1+y:41+y, 1+x:41+x] for y, x in OFFSETS[:8 if diagonal else 4]])


def flood(allowed, seeds):
    result = allowed & seeds
    while True:
        new = result | (allowed & around(result, True))
        if np.array_equal(new, result):
            return result
        result = new


def backdrop(face, model, support, frequency, stable=None):
    """Keep stable markings, use the observed matte as seeds, and allow
    islands of background between enclosed features, e.g. antenna loops.
    """
    raw = face["raw"]
    color = coded(raw)
    prior = face["normal"][..., 3] == 0
    values, inv = np.unique(color, return_inverse=True)
    inv = inv.reshape(color.shape)
    rgb = (values[:, None] >> [16, 8, 0]) & 255
    learned = np.asarray(model.get(face["expression"], []), dtype=int)
    distance = np.full(len(values), 256)
    if learned.size:
        distance = np.abs(rgb[:, None] - learned).max(-1).min(-1)
    # Colors actually removed from this drawing are the best local samples.
    erased = np.bincount(inv[prior], minlength=len(values))
    frame = np.bincount(inv[FRAME], minlength=len(values))
    # Treat near matches as new bands only if they form a real run along
    # the frame. A bright outline or a white eye can touch the edge too.
    colorful = (rgb.max(-1) >= 145) & (np.ptp(rgb, axis=-1) >= 18)
    run = np.zeros(len(values), int)
    for line in (inv[:, 0], inv[:, -1], inv[0], inv[-1]):
        run = np.maximum(run, np.bincount(line[:-4][(line[:-4] == line[2:-2]) &
                                                     (line[:-4] == line[4:])], minlength=len(run)))
    recurring = np.array([frequency[c] >= max(2, len(support) * .5) for c in values])
    touches = np.bincount(inv[around(prior)], minlength=len(values))
    totals = np.bincount(inv.ravel(), minlength=len(values))
    proven = (erased >= 5) & ((erased * 2 >= totals) | (distance <= 5))
    band = ((distance <= 4) & (frame >= 2) & ((touches >= 2) | (run >= 1))) | (
        (distance <= 10) & (run >= 2) & (totals <= 160))
    matte = colorful & (proven | (band & ~recurring))
    if face.get("standalone"):
        # A shiny with different artwork needs its own full mask. The
        # surrounding bands can extend far past the other pose's edge.
        matte |= colorful & (distance <= 10) & (frame >= 3) & (run >= 1)
    certain = proven & (distance <= 10) & ~recurring
    # Guard against colors borrowed from a bright face or the outline itself.
    twin = face.get("raw_shiny")
    shifted = np.zeros_like(prior) if twin is None else np.abs(
        twin[..., :3].astype(int) - raw[..., :3]).max(-1) > 30
    # A different silhouette cannot tell us where this one's outline is.
    # Its matte must be reviewed independently.
    independent = False
    if twin is not None and (shifted & matte[inv]).sum() > 12:
        a, b = raw[..., :3].mean(-1), twin[..., :3].mean(-1)
        overlap = ((a < 95) & (b < 95)).sum()
        independent = (overlap < .65 * min((a < 95).sum(), (b < 95).sum())
                       and ((a < 95) & (b > 160)).sum() > 20
                       and ((b < 95) & (a > 160)).sum() > 12)
        if independent:
            shifted[:] = False
    same_place = np.zeros_like(prior)
    if len(support) >= 3:
        same_place = (support == color).sum(0) >= max(3, int(len(support) * 0.40))
    protected = shifted | same_place
    # Prevent an isolated expression's palette from punching a hole in a
    # region well inside the usual outline.
    if len(support) >= 4 and not independent:
        if stable is None:
            stable = (support >= 0).mean(0)
        common = stable >= .78
        protected |= common & ~around(~common, True) & ~around(prior, True)
    likely = matte[inv] & ~protected
    # Old seeds plus new edge-connected runs or dither. Reaching a diagonally
    # adjacent pixel is important for one-pixel-wide diagonal line work.
    outside = flood(likely | prior, prior | FRAME)
    # Enclosed regions must agree with the surrounding backdrop at this
    # height. Never use generic proximity to a light color inside the face.
    rows = np.zeros((40, len(values)), bool)
    yy, xx = np.where(outside)
    rows[yy, inv[yy, xx]] = True
    rows[1:] |= rows[:-1].copy()
    rows[:-1] |= rows[1:].copy()
    same_row = rows[np.arange(40)[:, None], inv]
    enclosed = likely & certain[inv] & same_row & (erased[inv] * 2 >= totals[inv])
    dropped = outside | enclosed
    # Unseen colors can be a dither seam between two recognized bands.
    # Require repeated alternating neighbors and contact with the exterior.
    side = np.pad(color, ((0, 0), (2, 2)), constant_values=-1)
    alternating = (side[:, :-4] == color) | (side[:, 4:] == color)
    seam = alternating & (distance[inv] <= 19) & ~recurring[inv] & ~protected
    seam &= (totals[inv] <= 70) & colorful[inv]
    dropped |= seam & around(dropped) & around(around(dropped))
    # Follow a short, narrowing gap even when the pose is identical across
    # expressions. The old masks can all make the same mistake. In a gap,
    # the *color* changes with the backdrop, not with the shiny palette.
    # Only follow shades sampled in quantity outside this very portrait.
    samples = np.bincount(inv[dropped], minlength=len(values))
    broad = (samples >= 8) & (samples * 2 >= totals) & colorful
    pocket = broad[inv] & ~shifted & ~same_place
    for _ in range(4):
        dropped |= pocket & around(dropped, True)
    if prior.any() and not independent and not face.get("standalone"):
        # Large disconnected removals can instead be color sharing with
        # bright clothing, skin or sclera. Require independent corroboration.
        far = ~prior & ~around(prior, True) & ~around(around(prior, True), True)
        corroborated = (stable <= .55) if len(support) >= 4 else np.zeros_like(prior)
        uncertain = far & dropped & ~corroborated
        if uncertain.sum() > 16:
            suspect = np.bincount(inv[uncertain], minlength=len(values)) > 5
            dropped &= prior | ~suspect[inv]
    # A complete failure of the original matte is treated separately.
    flags = []
    if independent:
        flags.append("check shiny silhouette")
    if not prior.any():
        flags.append("previously opaque")
    if (~dropped).sum() < 65 or (prior.any() and (dropped & ~prior).sum() > (~prior).sum() * .38):
        flags.append("large cut")
        dropped = prior
    if not dropped.any():
        flags.append("no reliable background")
    return dropped, flags


def conservative_unmix(face, bg):
    """Fit the local two-color compositing equation on the outermost rim.

    The source is quantized to a tiny palette. Recover foreground from
    adjacent darker ink rather than amplifying quantization noise by dividing
    the RGB channels by a small estimated alpha. Never sample across the frame.
    """
    fg = ~bg
    idx = face["indices"].copy()
    opacity = fg.astype(np.uint8) * 255
    y, x = np.where(fg & around(bg))
    if not len(y):
        return idx, opacity
    vy, vx = np.asarray(OFFSETS).T
    yy, xx = y[:, None] + vy, x[:, None] + vx
    valid = (yy >= 0) & (yy < 40) & (xx >= 0) & (xx < 40)
    yy, xx = yy.clip(0, 39), xx.clip(0, 39)
    outer = bg[yy, xx] & valid
    inner = fg[yy, xx] & valid
    raw = face["raw"][..., :3].astype(np.float32)
    painted = raw[y, x]
    nearby = raw[yy, xx]
    # Prefer outer neighbors touching a side over dither colors on a corner.
    weights = outer * np.array([3, 3, 3, 3, 1, 1, 1, 1], np.float32)
    background = (weights[..., None] * nearby).sum(1) / weights.sum(1)[:, None]
    ink = nearby - background[:, None]
    relative = painted - background
    denom = np.maximum((ink * ink).sum(-1), 1)
    alpha = (relative[:, None] * ink).sum(-1) / denom
    error = np.abs(relative[:, None] - alpha[..., None] * ink).max(-1)
    lum = np.array([0.24, 0.60, 0.16], np.float32)
    # A convex corner can contain an artist's intentional light pixel.
    # Demand supporting ink and a plausible reconstruction before unmixing.
    darker = (painted @ lum)[:, None] - nearby @ lum
    can = inner & (darker > 17) & (alpha > .09) & (alpha < .91) & (denom > 6000)
    cost = error + 0.02 * (nearby @ lum) + [0, 0, 0, 0, 3, 3, 3, 3]
    best = np.where(can, cost, 1000).argmin(-1)
    pair = np.arange(len(best)), best
    a = alpha[pair]
    evidence = (inner & (darker > 15)).sum(-1)
    ok = can[pair] & (error[pair] <= 26) & ((evidence >= 2) | (error[pair] <= 12))
    # Use the existing color pair (normal + shiny) of the supporting pixel.
    idx[y[ok], x[ok]] = idx[yy[pair][ok], xx[pair][ok]]
    opacity[y[ok], x[ok]] = np.rint(255 * a[ok].clip(.22, .90)).astype(np.uint8)
    return idx, opacity


def unmix(face, bg):
    """Recover the ink in the exposed contour of a quantized portrait.

    Glow pixels often reuse the artist's shading colors, which do not lie
    on a straight RGB line between ink and background. Infer coverage from
    contrast instead. Use a color already in the portrait for the ink,
    keeping its shiny counterpart. Never change the interior or sample
    across the frame. A single-pixel line needs more coverage than a fringe
    backed by an intact dark outline.
    """
    fg = ~bg
    ring = fg & around(bg)
    idx = face["indices"].copy()
    opacity = fg.astype(np.uint8) * 255
    if not ring.any():
        return idx, opacity
    tone = np.array([.25, .6, .15], dtype=np.float32)
    rgb = face["normal"][..., :3].astype(np.float32)
    lum = rgb @ tone
    low = np.clip(np.quantile(lum[fg], .075), 25., 92.)
    y, x = np.where(ring & (lum > low + 12))
    if not len(y):
        return idx, opacity
    # Find the darkest nearby outline color with a distance penalty. With
    # an isolated pale highlight use the closest hue among existing inks.
    dy, dx = np.indices((5, 5)).reshape(2, -1) - 2
    d = dx * dx + dy * dy
    yy, xx = y[:, None] + dy, x[:, None] + dx
    valid = (yy >= 0) & (yy < 40) & (xx >= 0) & (xx < 40)
    yy, xx = yy.clip(0, 39), xx.clip(0, 39)
    distance = np.linalg.norm(rgb[yy, xx] - rgb[y, x][:, None], axis=2)
    cost = np.where(fg[yy, xx] & valid, lum[yy, xx] + d * 6 + .04 * distance, np.inf)
    best = np.arange(len(y)), cost.argmin(1)
    iy, ix = yy[best], xx[best]
    missing = lum[iy, ix] > low + 29
    if missing.any():
        py, px = np.where(fg & (lum <= low + 15))
        if not len(py):
            return conservative_unmix(face, bg)
        _, keep = np.unique(idx[py, px], return_index=True)
        py, px = py[keep], px[keep]
        delta = rgb[py, px] - rgb[y[missing], x[missing]][:, None]
        choice = (delta * delta).sum(2).argmin(1)
        iy[missing], ix[missing] = py[choice], px[choice]
    ink, painted = lum[iy, ix], lum[y, x]
    near = valid & (d <= 2)
    outer = near & bg[yy, xx]
    plate = face["raw"][..., :3].astype(np.float32) @ tone
    background = (plate[yy, xx] * outer).sum(1) / outer.sum(1)
    threshold = np.minimum(ink + 32, painted - 14)
    under = near & (fg & ~ring)[yy, xx] & (lum[yy, xx] < threshold[:, None])
    alpha = (background - painted) / np.maximum(12., background - ink)
    # On pale or saturated plates, a matching brightness can imply near
    # zero coverage despite chromatic contrast. Preserve thin strokes.
    alpha = np.where(under.any(1), np.clip(alpha, .14, .98), np.clip(alpha, .62, 1.))
    # An enclosed patch of flat color is not evidence of an outline.
    # Only borrow ink from elsewhere for a visible outside edge.
    exterior = around(face["normal"][..., 3] == 0, True) | FRAME
    change = (ink <= painted - 10) & (~missing | exterior[y, x])
    idx[y[change], x[change]] = idx[iy[change], ix[change]]
    opacity[y[change], x[change]] = np.rint(255 * alpha[change]).astype(np.uint8)
    return idx, opacity


def restore_ink(face, model):
    """Undo accidental cuts into the character before finding its outline.

    A bright expression backdrop cannot account for missing dark strokes.
    Restore only colors demonstrably painted elsewhere in this exact drawing
    (both palettes), without synthesizing replacements for missing colors.
    Special portraits can have intentionally dark backgrounds.
    """
    old = face["normal"][..., 3] == 0
    raw = face["raw"]
    dark = raw[..., :3].max(-1) < 113
    if not (old & dark).any() or face["expression"].startswith("Special"):
        return face
    known = np.asarray(model.get(face["expression"], []), dtype=int)
    if not known.size:
        return face
    twin = face.get("raw_shiny")
    rgb = coded(raw)
    key = (rgb.astype(np.int64) << 24) + (coded(twin) if twin is not None else rgb)
    # Always read a witness in the unchanged original color planes.
    paint = face["normal"]
    result = dict(face, normal=paint.copy(), indices=face["indices"].copy())
    restored = np.zeros_like(old)
    for k in np.intersect1d(key[old], key[~old]):
        erased, kept = (key == k) & old, (key == k) & ~old
        y, x = np.argwhere(kept)[0]
        color = raw[y, x, :3].astype(int)
        if not np.array_equal(paint[y, x], raw[y, x]):
            continue
        distance = np.abs(known - color).max(1).min()
        shift = twin is not None and np.abs(twin[y, x, :3] - color).max() > 28
        if not (dark[y, x] or (distance > 18 and shift) or
                (distance >= 38 and color.min() < 185 and erased.sum() <= 2 * kept.sum()) or
                (distance >= 45 and erased.sum() * 5 <= kept.sum())):
            continue
        result["normal"][erased] = paint[y, x]
        result["indices"][erased] = face["indices"][y, x]
        restored |= erased
    # Do not introduce detached fragments of an expression's patterned sky.
    restored &= flood(~old | restored, ~old)
    if not (restored & dark).any() or restored.sum() > 380:
        return face
    result["normal"][old & ~restored] = paint[old & ~restored]
    result["indices"][old & ~restored] = face["indices"][old & ~restored]
    result["restored"] = restored
    return result


def process(faces, model):
    if not faces:
        return
    support = np.stack([np.where(f["normal"][..., 3] > 0, coded(f["raw"]), -1) for f in faces])
    frequency = Counter(c for frame in support for c in np.unique(frame))
    stable = np.zeros_like(support[0], dtype=float)
    # A gap between antennae can be surrounded by ink in every expression.
    # It is still a gap if it keeps changing to that expression's backdrop.
    for f, frame in zip(faces, support):
        known = np.asarray(model.get(f["expression"], []), dtype=int)
        stable += ((frame >= 0) & ~np.isin(frame, coded(known))) if known.size else (frame >= 0)
    stable /= len(faces)
    for face in faces:
        prepared = restore_ink(face, model)
        bg, flags = backdrop(prepared, model, support, frequency, stable)
        if "restored" in prepared:
            bg &= ~prepared["restored"]
            flags.append("recovered prior cuts")
        index, opacity = unmix(prepared, bg)
        yield face, index, opacity, flags



def separate_shiny(face, model, plain_index, plain_alpha, palettes, extra):
    """Allow genuinely different outlines in the two looks. Reuse joint
    indices and append only previously unavailable pairs, as in consolidate.
    """
    source = face["raw_shiny"]
    prior = face["normal"][..., 3] == 0
    # The old matte was shared, so use only the old cutout where this
    # drawing actually agrees with the original background.
    agree = np.abs(source[..., :3].astype(int) - face["raw"][..., :3]).max(-1) <= 15
    base = source.copy()
    base[prior & agree] = 0
    view = dict(face, raw=source, raw_shiny=None, normal=base, indices=np.arange(1600).reshape(40, 40),
                standalone=True)
    known = [coded(source)]
    mask, warnings = backdrop(view, model, np.array(known), Counter())
    if not mask.any():
        return None
    shiny_index, shiny_alpha = unmix(view, mask)
    rgb = source.reshape(-1, 4)[shiny_index, :3]
    normal = palettes[0][plain_index, :3]
    different = plain_alpha != shiny_alpha
    full = np.full_like(plain_alpha, 255)
    opacity = np.where(different, full, plain_alpha)
    pair = np.zeros((40, 40, 2, 4), np.uint8)
    for i, (paint, alpha) in enumerate(((normal, plain_alpha), (rgb, shiny_alpha))):
        pair[..., i, :3] = paint
        pair[..., i, 3] = np.where(different, alpha, full)
        pair[alpha == 0, i, :] = 0
    palette = np.stack(palettes, axis=1)
    existing = {p.tobytes(): i for i, p in enumerate(palette)}
    lookup = {p.tobytes(): len(palette) + i for i, p in enumerate(extra)}
    existing.update(lookup)
    idx = plain_index.copy()
    for y, x in zip(*np.where((opacity != 0) & (pair != palette[plain_index]).any((2, 3)))):
        key = pair[y, x].tobytes()
        if key not in existing:
            existing[key] = len(palette) + len(extra)
            extra.append(pair[y, x])
        idx[y, x] = existing[key]
    return idx, opacity, warnings
