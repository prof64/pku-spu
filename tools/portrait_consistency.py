"""Spot inconsistent cutouts when the same art recurs across expressions.

All comparisons stay on the original pixel grid. The result is a review
overlay, never a replacement for the artist's pixels: poses can legitimately
differ (a tear, an open mouth, a crest moving). No species or filenames needed.
"""
import numpy as np

if __package__:
    from .portrait_model import colors, FRAME, X, Y
    from .portrait_matte import around, flood
else:
    from portrait_model import colors, FRAME, X, Y
    from portrait_matte import around, flood


def _windows(mask, radius):
    """Box sums, zero outside the picture. Preserve a leading batch axis."""
    side = 2 * radius + 1
    pad = (radius + 1, radius)
    a = np.pad(mask, ((0, 0), pad, pad))
    a = a.cumsum(1, dtype=np.int32).cumsum(2, dtype=np.int32)
    return a[:, side:, side:] + a[:, :-side, :-side] - a[:, :-side, side:] - a[:, side:, :-side]


def glints(pair, masks):
    """Look for a cut through a small highlight in a blue sweat drop.

    Some artists reuse every color of the sky in the droplet. A short
    vertical reflection beside missing blue pixels is still informative,
    even when no rim color survives in the foreground. Flag the opening
    for inspection, since bursts and white fur can produce the same cue.
    """
    red, green, blue = np.moveaxis(pair[..., :3].astype(np.int16), -1, 0)
    light = (blue >= 215) & (green >= 202) & (red >= 197) & (blue >= red - 9)
    wet = (blue > 128) & (blue >= red + 18) & (green >= red - 12) & (blue > green - 32)
    missing = ~masks & wet
    empty = np.zeros_like(masks)
    if not missing.any() or not light.any():
        return empty
    vertical = light[:, :-1] & light[:, 1:]
    small = empty.copy()
    small[:, :-1] |= vertical
    small[:, 1:] |= vertical
    small &= (_windows(light, 2) <= 6) & ~FRAME
    if not small.any():
        return empty
    dark = masks & (red + 2 * green + blue < 495)
    near = _windows(missing, 1)
    depth = _windows(masks, 3)
    line = (_windows(light, 3) <= 5) & (depth >= 14)
    inner = (depth >= 30) & (_windows(dark, 3) >= 6)
    mark = small & (line | inner) & (_windows(missing, 2) >= 4)
    mark &= (near >= 2) & (~masks | inner | (_windows(masks & wet, 2) <= 3))
    for k in (0, 1):
        if mark[k].any():
            # White lightning and clouds often run all the way to the frame.
            mark[k] &= ~flood(light[k] & ~masks[k], FRAME)
    return (mark & ~masks) | (missing & (_windows(mark, 1) > 0))


def checkerboard(code, mask):
    """Flag the painted part of a two-color dither crossing the cut edge.

    Only an exact 2x2 alternating tile counts. Interior shading and tiles
    exclusively in the backdrop are both ignored.
    """
    a, b = code[:-1, :-1], code[:-1, 1:]
    c, d = code[1:, :-1], code[1:, 1:]
    alternating = (a == d) & (b == c) & (a != b)
    covered = mask[:-1, :-1] & mask[:-1, 1:] & mask[1:, :-1] & mask[1:, 1:]
    mixed = alternating & ~covered
    flags = np.zeros_like(mask)
    for dy in (0, 1):
        for dx in (0, 1):
            flags[dy:dy + 39, dx:dx + 39] |= mixed
    return flags & mask


def backdrop_patches(code, mask, rgb, stable):
    """Find solid border leaks and dithering isolated inside a closed contour.

    A backdrop can be *entirely* hidden at one end of its gradient. In that
    case a color key based on exposed pixels will miss both the corner and
    any interior gaps sharing that shade. Treat broad unoutlined runs against
    transparent space as candidate swatches. Only follow identical ink, never
    jump to another disconnected patch of it, except to flag matching tiles.
    """
    light = rgb.astype("f") @ np.array([.25, .6, .15], "f") > 84
    valid = stable & light
    rim = mask & valid & FRAME
    exterior = around(~mask, True)
    shades, n = np.unique(code[rim], return_counts=True)
    starts = rim & np.isin(code, shades[n >= 3])
    patches = np.zeros_like(mask)
    for shade in np.unique(code[starts]):
        panel = mask & valid & (code == shade)
        region = panel & starts
        while True:
            more = region | (around(region, True) & panel)
            if np.array_equal(more, region):
                break
            region = more
        if (region & exterior).any() and region.sum() >= 5:
            patches |= region

    known = np.isin(code, np.unique(code[~mask | patches]))
    a, b = code[:-1, :-1], code[:-1, 1:]
    tile = (a == code[1:, 1:]) & (b == code[1:, :-1]) & (a != b)
    motif = tile & valid[:-1, :-1] & valid[:-1, 1:] & (known[:-1, :-1] | known[:-1, 1:])
    for dy in (0, 1):
        for dx in (0, 1):
            patches[dy:dy + 39, dx:dx + 39] |= motif
    return patches & mask


def colored_tips(pictures, masks, preview):
    """Locate thin colored strokes at risk of being mistaken for color spill.

    A change in brightness alone is expected during unmixing. Look for a
    strong change in chroma on a narrow line of repeated color whose hue
    differs from the neighboring canvas. Keep these as review suggestions.
    """
    rgb = pictures[..., :3].astype("f")
    result = preview[..., :3].astype("f")
    change = np.ptp(rgb - result, axis=-1)
    air = _windows(~masks, 1)
    candidates = masks & (air >= 3) & (np.ptp(rgb, axis=-1) >= 82) & (change > 94)
    if not candidates.any():
        return candidates
    sky = np.stack([_windows(np.where(masks, 0, channel), 1)
                    for channel in np.moveaxis(rgb, -1, 0)], -1)
    sky = sky / np.maximum(1, air[..., None])
    sky -= sky.mean(-1, keepdims=True)
    hue = rgb - rgb.mean(-1, keepdims=True)
    aligned = (sky * hue).sum(-1) >= .53 * np.linalg.norm(hue, axis=-1) * np.linalg.norm(sky, axis=-1)
    codes = colors(pictures)
    tips = np.zeros_like(masks)
    for k, selected in enumerate(candidates & ~aligned):
        for shade in np.unique(codes[k, selected]):
            same = codes[k] == shade
            if not (same & ~masks[k]).any():
                tips[k] |= selected & same & (_windows(same[None], 1)[0] >= 2)
    return tips


def _landmarks(luma):
    """Distinctive 3x3 edges stable across small changes in lighting."""
    mid = luma[:, 1:-1, 1:-1]
    windows = np.lib.stride_tricks.sliding_window_view(luma, (3, 3), axis=(1, 2))
    delta = windows.reshape(*mid.shape, 9) - mid[..., None]
    # The base-three code records brighter, similar and darker neighbors.
    levels = (delta > 19).astype("i") + 2 * (delta < -19).astype("i")
    codes = (levels @ (3 ** np.arange(9, dtype="i"))) * 8 + mid.astype("i") // 32
    codes[np.abs(delta).max(-1) <= 45] = 0
    for frame in codes:
        keys, first, count = np.unique(frame, return_index=True, return_counts=True)
        keep = (keys != 0) & (count == 1)
        yield keys[keep], first[keep]


def _offsets(marks, i):
    """Find translations voted for by distinct matching features in each pose."""
    left, p = marks[i]
    for j, (right, q) in enumerate(marks):
        if j == i:
            continue
        # An aligned panel may have no unique marks at all.
        yield j, 0, 0
        _, a, b = np.intersect1d(left, right, assume_unique=True, return_indices=True)
        dy, dx = q[b] // 38 - p[a] // 38, q[b] % 38 - p[a] % 38
        valid = (abs(dy) <= 12) & (abs(dx) <= 12)
        votes = np.bincount((dy[valid] + 12) * 25 + dx[valid] + 12, minlength=625)
        votes[312] = 0
        for pos in np.argsort(-votes, kind="stable")[:3]:
            if votes[pos] < 5:
                break
            yield j, pos // 25 - 12, pos % 25 - 12


def _evidence(ink, luma, masks, i, marks):
    choices = np.array(list(_offsets(marks, i)), dtype="i")
    neighbor, dy, dx = (column[:, None, None] for column in choices.T)
    y, x = Y + dy, X + dx
    valid = (0 <= y) & (y <= 39) & (0 <= x) & (x <= 39)
    src = neighbor, y.clip(0, 39), x.clip(0, 39)
    same = valid & (ink[i] == ink[src])
    nearby = _windows(same, 2)
    errors = _windows(valid & ~same, 2)
    exact = same & (errors <= 3) & (nearby >= 8) & (_windows(valid & ~same, 1) == 0)
    # Anchor a comparison to dark outlines. A moving pupil is poor evidence
    # for a change to the background around a nearby but stationary ear.
    left, right = luma[i], luma[src]
    dark = (left < 135) & (right < 135)
    agree = valid & dark & (abs(left - right) < 19)
    clash = valid & ((left < 116) != (right < 116)) & (abs(left - right) > 44)
    weight = np.minimum(1, _windows(agree, 4) / 9.) * np.minimum(1, _windows(agree, 7) / 23.)
    weight *= np.exp(-.42 * _windows(clash, 3) - .12 * _windows(clash, 6))
    weight *= valid
    # A shared flat panel at the edge can be a long way from any dark line.
    patch = exact & ((_windows(same & masks[i] & masks[src], 2) >= 2)
                     | ((errors == 0) & (_windows(same, 3) > 18)))
    weight = np.maximum(weight, patch * .85)
    # Multiple local translations must never give a pose multiple votes.
    for j in np.unique(neighbor):
        options = np.flatnonzero(choices[:, 0] == j)
        if len(options) > 1:
            best = options[weight[options].argmax(0)]
            weight[options] *= options[:, None, None] == best
    other = masks[src]
    different = masks[i] != other
    support = (weight * different).sum(0)
    agreement = weight.sum(0) - support
    direct = (patch & different & (weight > 0)).any(0)
    # A likely missing detail repeats in the same color. Trapped sky often
    # changes color while surrounding ink stays fixed.
    fixed = same | (abs(left - right) <= 6)
    expected = (weight * different * (fixed == other)).sum(0)
    consensus = (support >= 1.25) & (support > 3 * agreement)
    strong = (support > 2 * agreement) & (expected >= .78)
    return direct | consensus | strong


def conflicts(pictures, masks):
    """Return boolean review flags for one form, all expressions and both looks."""
    if pictures.shape != (len(masks), 2, 40, 40, 4) or masks.shape != pictures.shape[:-1]:
        raise ValueError("Expected pairs of 40x40 pictures and matching foregrounds")
    result = np.zeros(masks.shape, dtype=bool)
    if len(masks) < 2:
        return result
    for k in range(2):
        plane = pictures[:, k]
        ink = colors(plane)
        luma = plane[..., :3].astype("f") @ np.array([.25, .6, .15], "f")
        marks = list(_landmarks(luma))
        for i in range(len(masks)):
            result[i, k] = _evidence(ink, luma, masks[:, k], i, marks)
    return result
