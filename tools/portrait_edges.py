"""Recover antialiasing painted with a distant band of the sky gradient.

Use the reviewed cutout as a fixed input. A candidate must explain a
transition between *local* sky and retained opaque ink, in both looks.
Construct a separate layer so adding a faint edge can never change the
background estimate or color of an already visible pixel.
"""
import numpy as np

if __package__:
    from .portrait_matte import around, flood
    from .portrait_model import colors, FRAME, Y
else:
    from portrait_matte import around, flood
    from portrait_model import colors, FRAME, Y

TONE = np.array([.25, .60, .15])
OFFSETS = np.indices((5, 5)).reshape(2, -1) - 2
DISTANCE2 = np.sum(OFFSETS**2, axis=0)


def _band(code, rim, exposed):
    """Find repeated sky shades on the rim but far outside their normal rows."""
    values, idx = np.unique(code, return_inverse=True)
    idx = idx.reshape(40, 40)
    n = len(values)
    row = Y * n + idx

    def counts(region):
        return np.bincount(row[region], minlength=n * 40).reshape(40, n)

    visible = counts(exposed)
    nearby = visible > 0
    for _ in range(3):
        was = nearby.copy()
        nearby[1:] |= was[:-1]
        nearby[:-1] |= was[1:]
    # Reject long horizontal runs, the ordinary plate and its dither.
    return (rim & (visible.sum(0)[idx] >= 4) & ~nearby[Y, idx]
            & (counts(rim)[Y, idx] <= 8))


def _outside(air):
    visited = air & FRAME
    while True:
        reached = visited | (air & around(visited))
        if np.array_equal(reached, visited):
            return reached
        visited = reached


def coverage(pair, mask, pixels):
    """Return the original ink address and an opacity byte per palette.

    The same position must work as a source in both looks. Both opacity
    planes are zero outside the supported layer. Never add paint to a
    sealed opening or close an air channel through the original contour.
    """
    source = np.zeros((40, 40), np.int32)
    opacity = np.zeros((2, 40, 40), np.uint8)
    exposed = ~mask & ~around(mask)
    rim = ~mask & ~exposed
    if not rim.any() or not exposed.any():
        return source, opacity
    codes = colors(pair)
    code = (codes[0].astype(np.int64) << 24) | codes[1]
    possible = _band(code, rim, exposed)
    if possible.sum() < 3:
        return source, opacity

    # Sample a small neighborhood without wrapping at the edge of the canvas.
    y, x = np.where(possible)
    yy, xx = y[:, None] + OFFSETS[0], x[:, None] + OFFSETS[1]
    valid = (yy >= 0) & (yy < 40) & (xx >= 0) & (xx < 40)
    yy, xx = yy.clip(0, 39), xx.clip(0, 39)
    adjacent = valid & (DISTANCE2 <= 2)
    backed = (adjacent & mask[yy, xx]).sum(1) >= 2
    solid = mask & (pixels[..., 3] == 255).all(0)
    solid &= (pair[..., :3] == pixels[..., :3]).all((0, 3))
    ink = adjacent & solid[yy, xx]
    samples = valid & exposed[yy, xx] & (DISTANCE2 <= 5)
    n = samples.sum(1)
    rgb = pair[..., :3].astype(np.float64)
    nearby, paint = rgb[:, yy, xx], rgb[:, y, x]
    sky = (samples[None, :, :, None] * nearby).sum(2) / n.clip(1)[None, :, None]
    spread = np.abs(nearby - sky[:, :, None]) * samples[None, :, :, None]
    uniform = (n >= 2) & (spread.max((0, 2, 3)) <= 12)
    light = (sky - paint) @ TONE
    dark = (paint[:, :, None] - nearby) @ TONE
    eligible = ink & (uniform & backed & (light.min(0) >= 11))[:, None]
    eligible &= (dark.min(0) >= 17) & ((nearby @ TONE).max(0) < 115)
    eligible &= np.ptp(nearby, axis=3).max(0) <= 94

    # Fit observed = sky + alpha * (ink - sky). Compare the residual
    # to doing nothing, and require improvement in each palette.
    delta, line = (paint - sky)[:, :, None], nearby - sky[:, :, None]
    alpha = (delta * line).sum(3) / (line * line).sum(3).clip(1)
    residual = delta - alpha[..., None] * line
    ratio = np.linalg.norm(residual, axis=3) / np.linalg.norm(delta, axis=3).clip(1)
    eligible &= (alpha.min(0) > .075) & (alpha.max(0) < .54) & (np.ptp(alpha, axis=0) < .15)
    eligible &= (np.abs(residual).max((0, 3)) <= 36) & (ratio.max(0) <= .79)
    if not eligible.any():
        return source, opacity
    cost = ratio.max(0) + .12 * (DISTANCE2 > 1) + .002 * (nearby @ TONE).max(0)
    best = np.where(eligible, cost.round(9), np.inf).argmin(1)
    idx = np.arange(len(y)), best

    outside = _outside(~mask)
    add = np.zeros_like(mask)
    add[y, x] = eligible.any(1) & outside[y, x]
    after = outside & ~add
    trapped = after & ~_outside(after)
    trapped |= flood(~mask, FRAME) & ~add & ~flood(~mask & ~add, FRAME)
    # Every candidate must touch air that stays open even if it is the
    # only rejected pixel. Discard the complete affected chain on failure.
    unsafe = add & (~(around(after & ~trapped) | FRAME) | around(trapped, True))
    if unsafe.any():
        add &= ~flood(add, unsafe)
    # One fleck does not establish a recurring antialias color.
    values, count = np.unique(code[add], return_counts=True)
    keep = add[y, x] & np.isin(code[y, x], values[count >= 3])
    source[y[keep], x[keep]] = (yy[idx] * 40 + xx[idx])[keep]
    opacity[:, y[keep], x[keep]] = np.rint(
        (255 * alpha[:, idx[0], best][:, keep]).round(9)).astype(np.uint8)
    return source, opacity


def apply(pair, pixels, source, opacity, selected):
    """Composite a reviewed subset onto empty locations only."""
    if (not selected.any() or (pixels[:, selected, 3] != 0).any()
            or (opacity[:, selected] == 0).any()):
        raise ValueError("Unsupported soft edge")
    pixels[:, selected] = pair.reshape(2, -1, 4)[:, source[selected]]
    pixels[:, selected, 3] = opacity[:, selected]
