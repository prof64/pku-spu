"""Separate native foreground selection, ink recovery and palette encoding.

No file I/O. Keep the source color of every interior pixel. A contour pixel
may only borrow a color from the same drawing. Never darken a detached bright
detail because an unrelated part of the face has a heavy outline.
"""
import numpy as np

if __package__:
    from .portrait_matte import around, flood, unmix
    from .portrait_model import colors, FRAME, X, Y
else:
    from portrait_matte import around, flood, unmix
    from portrait_model import colors, FRAME, X, Y

PIXELS = Y * 40 + X
TONE = np.array([.25, .60, .15])


def _fringe(codes, mask, lum):
    """Extend the outside rim across a repeated two-pixel band of blended ink."""
    rim = around(~mask) & mask
    adjacent = around(~mask, True) & mask
    values, inv = np.unique(codes, return_inverse=True)
    inv = inv.reshape(40, 40)

    def count(m):
        return np.bincount(inv[m], minlength=len(values))[inv]

    touches, total, exposed = count(adjacent), count(mask), count(rim)
    external = (touches * 5 >= total * 3) & (exposed * 3 >= total) & (touches >= 2)
    same = np.zeros_like(mask)
    for dy, dx in ((0, 1), (0, -1), (1, 0), (-1, 0), (1, 1), (-1, -1), (-1, 1), (1, -1)):
        py, px = (Y + dy).clip(0, 39), (X + dx).clip(0, 39)
        same |= rim[py, px] & (codes == codes[py, px])
    backed = around(mask & (lum < 120), True)
    inside = mask & ~rim
    fringe = inside & external & backed & (adjacent | same) & (lum >= 110)

    # A swatch used for both the eye and the contour may fail the ratio
    # above. Only extend a matching rim into an isolated bright fleck on
    # dark ink. Stop at the first other bright interior color.
    candidates = inside & same & (exposed >= 2) & (5 * exposed >= 2 * total) & (lum >= 126)
    isolated = ~around(inside & ~candidates & (lum >= 105), True)
    fringe |= candidates & isolated & around(inside & (lum <= 90))
    # At a bend the inner band can itself be one step from the next
    # pixel of the same exposed swatch. Require a clear majority outside.
    turn = inside & ~fringe & (lum > 115) & (exposed * 5 >= total * 4)
    turn &= around(fringe, True) & around(inside & (lum < 90))
    turn &= ~around(inside & ~fringe & (lum > 105) & ~turn, True)
    # A saturated fringe can be dark in one palette. At an inside corner
    # look for a continuation of an exposed swatch between darker strokes.
    # Every side in the image must be either that rim or supporting ink.
    corner = inside & adjacent & same & (lum >= 70) & (lum < 130)
    corner &= (exposed >= 2) & (exposed * 3 >= total * 2) & ~fringe
    if corner.any():
        y, x = np.where(corner)
        yy = y[:, None] + [-1, 1, 0, 0]
        xx = x[:, None] + [0, 0, -1, 1]
        valid = (yy >= 0) & (yy < 40) & (xx >= 0) & (xx < 40)
        yy, xx = yy.clip(0, 39), xx.clip(0, 39)
        matching = valid & rim[yy, xx] & (codes[yy, xx] == codes[y, x, None])
        dark = valid & mask[yy, xx] & (lum[yy, xx] <= lum[y, x, None] - 18)
        supported = matching.any(1) & (dark.sum(1) >= 2) & (dark | matching | ~valid).all(1)
        fringe[y[supported], x[supported]] = True
    return fringe | turn


def _effects(codes, mask, lum):
    """Protect bright detached effects and paint far from a supporting stroke."""
    dark = mask & (lum < min(143, np.quantile(lum[mask], .075) + 60))
    backed = around(around(dark, True) | dark, True) | dark
    keep = mask & ~backed & (lum > 115)
    # A single pass per connected foreground, including diagonal strokes.
    from_solid = mask.copy()
    while from_solid.any():
        seed = int(from_solid.argmax())
        component = np.zeros_like(mask)
        component.flat[seed] = True
        while True:
            grown = component | (around(component, True) & mask)
            if np.array_equal(grown, component):
                break
            component = grown
        from_solid &= ~component
        if not dark[component].any():
            keep |= component
        elif component.sum() <= 64 and lum[component].max() >= 198:
            # A dark floating feature in an enclosed opening can have a
            # specular dot. Keep its highlight but still unmix its contour.
            if (component.sum() >= 9 and np.median(lum[component]) < 114
                    and not (flood(~mask | component, FRAME) & component).any()):
                keep |= component & (lum >= 198)
                continue
            keep |= component
            # A hand or tail that re-enters the frame can be detached
            # too. Infer its rim only where it reuses BOTH the outline
            # ink and the exterior shading of the rest of this drawing.
            edge = (X == 0) | (X == 39) | (Y == 0) | (Y == 39)
            if component.sum() < 6 or not np.any(edge & component):
                continue
            other = mask & ~component
            vals, counts = np.unique(codes[other], return_counts=True)
            common = component & (lum <= 95) & np.isin(codes, vals[counts >= 3])
            if common.sum() < 2:
                continue
            rim = around(~mask)
            samples = codes[other & rim]
            shades, n = np.unique(samples, return_counts=True)
            repeated = shades[2 * n >= counts[np.searchsorted(vals, shades)]]
            shade = rim & component & (lum >= 94) & np.isin(codes, repeated)
            keep[shade] = False
    return keep


def _frame_runs(codes, mask, lum, where, alpha):
    """Bridge equal softened endpoints over a flat stroke clipped by the frame."""
    # These pixels have no backing plate sample within the canvas.
    # Both ends must match in both looks, and the complete run must be
    # backed by a darker stroke. Never infer anything past a corner.
    for edge, step in (((0, slice(None)), 40), ((-1, slice(None)), -40),
                       ((slice(None), 0), 1), ((slice(None), -1), -1)):
        ends = np.flatnonzero((alpha[edge] < 245) & mask[edge])
        for left, right in zip(ends, ends[1:]):
            if not 1 < right - left <= 11:
                continue
            run = PIXELS[edge][left:right+1]
            first, last = run[0], run[-1]
            if not mask.flat[run].all() or not np.all(codes.flat[run] == codes.flat[first]):
                continue
            if lum.flat[first] < 108 or not mask.flat[run + step].all():
                continue
            if lum.flat[run + step].max() > min(lum.flat[first] - 32, 123):
                continue
            middle = run[1:-1]
            nearest = np.where(abs(middle - first) <= abs(last - middle), first, last)
            where.flat[middle] = where.flat[nearest]
            alpha.flat[middle] = alpha.flat[nearest]


def _saturated_edges(paint, mask, where, alpha):
    """Handle a quantized fringe as dark as the ink in luminance.

    Some palettes reuse an intense mouth or eye shade to antialias against
    a saturated background. Restrict the correction to repeated exterior
    samples backed by a different stroke. Estimate coverage in RGB so an
    equally bright but differently colored outline can still contribute.
    """
    rgb = paint[..., :3].astype("f")
    rim = mask & around(~mask)
    possible = rim & (where == PIXELS) & (np.ptp(rgb, axis=2) >= 90)
    if possible.sum() < 2:
        return
    shades = colors(paint)
    for shade in np.unique(shades[possible]):
        edge = rim & (shades == shade)
        n = edge.sum()
        if n < 3 or (edge & possible).sum() < 2 or (mask & (shades == shade)).sum() > 3 * n:
            continue
        ink = mask & ~edge & around(edge) & (shades != shade)
        if not ink.any():
            continue
        values, counts = np.unique(shades[ink], return_counts=True)
        backing = values[counts.argmax()]
        base = mask & (shades == backing)
        if (edge & possible & around(base & ~rim, True)).sum() < 2:
            continue
        color = rgb[edge][0]
        line = rgb[base][0]
        if line @ TONE > 175:
            continue
        plate = rgb[~mask & around(edge, True)].mean(0)
        hue = color - color.mean()
        sky = plate - plate.mean()
        if np.ptp(plate) < 86 or hue @ sky < .85 * np.linalg.norm(hue) * np.linalg.norm(sky):
            continue
        if np.linalg.norm(hue - (line - line.mean())) < 77:
            continue
        # An oversaturated swatch can be darker than the real outline.
        # Do not let a previous luminance fit use it as ink next door.
        clipped = FRAME & around(base, True) & ~around((shades == shade) & ~FRAME, True)
        region = mask & (around(~mask, True) | clipped) & (shades == shade) & (where == PIXELS)
        borrowed = mask & (where != PIXELS) & edge.ravel()[where]
        where[borrowed] = int(base.argmax())
        delta = line - plate
        coverage = ((color - plate) @ delta) / max(1., delta @ delta)
        where[region] = int(base.argmax())
        alpha[region] = round(255 * np.clip(coverage, .18, .74))


def ink(pair, mask, accents=None):
    """Return source pixel addresses and alpha bytes for the first palette."""
    if mask.shape != (40, 40) or mask.dtype != bool or not mask.any():
        raise ValueError("Expected a nonempty 40x40 foreground mask")
    paint = pair[0].copy()
    paint[~mask, 3] = 0
    lum = paint[..., :3] @ TONE
    codes = (colors(pair[0]).astype(np.int64) << 24) | colors(pair[1])
    fringe = _fringe(codes, mask, lum)
    face = dict(indices=PIXELS, normal=paint, raw=pair[0])
    where, alpha = unmix(face, ~mask, fringe)
    _frame_runs(codes, mask, lum, where, alpha)
    keep = _effects(codes, mask, lum)
    where[keep], alpha[keep] = PIXELS[keep], 255
    _saturated_edges(paint, mask, where, alpha)
    if accents is not None:
        keep = accents & mask
        where[keep], alpha[keep] = PIXELS[keep], 255
    return where, alpha


def render(pair, masks, accents=None, *, locked=False):
    """Use one source index for multi-look drawings with coupled variant palettes."""
    if locked and not np.array_equal(masks[0], masks[1]):
        raise ValueError("Cannot use two silhouettes on a locked palette set")
    result = np.empty_like(pair)
    for i in (0, 1):
        if not i or not locked:
            hints = accents[i] if accents is not None else None
            where, alpha = ink(pair if not i else pair[::-1], masks[i], hints)
        pixels = pair[i].reshape(-1, 4)[where]
        pixels[..., 3] = alpha
        pixels[alpha == 0] = 0
        result[i] = pixels
    return result


class Palette:
    """Append only missing normal/shiny pairs. Never remap an unrelated pixel."""

    def __init__(self, palettes):
        names = [p["id"] for p in palettes]
        if names[:2] != ["normal", "shiny"]:
            raise ValueError("Expected normal, shiny as the first palettes")
        self.locked = len(names) > 2
        self.original = np.stack([p["colors"] for p in palettes[:2]], axis=1).astype(np.uint8)
        self.lookup = {p.tobytes(): i for i, p in enumerate(self.original)}
        self.extra = []

    def encode(self, old_indices, pixels):
        """Use shared opacity when possible, otherwise put alpha in each palette."""
        indices = old_indices.copy()
        alpha = pixels[..., 3]
        opacity = np.where(alpha[0] == alpha[1], alpha[0], 255).astype(np.uint8)
        desired = pixels.transpose(1, 2, 0, 3).copy()
        desired[..., 3][alpha[0] == alpha[1]] = 255
        different = (desired != self.original[old_indices]).any((2, 3)) & (opacity > 0)
        for y, x in zip(*np.where(different)):
            pair = desired[y, x]
            key = pair.tobytes()
            if key not in self.lookup:
                if self.locked:
                    raise ValueError("No matching palette pair for this multi-look sprite")
                self.lookup[key] = len(self.original) + len(self.extra)
                self.extra.append(pair.copy())
            indices[y, x] = self.lookup[key]
        return indices, opacity
