"""Native 40 x 40 foreground probabilities for PMD portraits.

A small residual network with a per-expression table of exposed colors. No
resizing, online inference, pickle or run-time PyTorch dependency. The model
sees both palettes only when the drawings agree structurally. It does not see
a species number, filename, existing cutout or list of corrected examples.
"""
from pathlib import Path

import numpy as np

WEIGHTS = Path(__file__).with_name("portrait_model.npz")
DILATIONS = (1, 2, 3, 1)
Y, X = np.indices((40, 40))
FRAME = (X == 0) | (X == 39) | (Y == 0) | (Y == 39)
GEOMETRY = (abs(X - 19.5) / 20, abs(Y - 19.5) / 20, Y / 39, FRAME)
SHIFTS = np.array([16, 8, 0])


def colors(pic):
    red, green, blue = np.moveaxis(pic[..., :3].astype(np.int32), -1, 0)
    return (red << 16) + (green << 8) + blue


def separate(pair):
    """Find disagreements in strong edges, not just palette substitutions."""
    lum = pair[..., :3].mean(-1, dtype=np.float32)
    jumps = np.concatenate([abs(np.diff(lum, axis=a)).reshape(2, -1) for a in (1, 2)], 1)
    edges = jumps > 55
    conflicts = (edges & (jumps[::-1] < 8)).sum(1)
    return bool(conflicts.min() > .10 * (edges.sum(1).min() + 10))


def fit_prior(pictures, foreground, limit=64):
    """Estimate a spatial distribution of sky swatches, sharing sparse rows."""
    pixels = colors(pictures)
    sky = ~foreground
    samples = np.concatenate([np.unique(p[b]) for p, b in zip(pixels, sky)])
    palette, counts = np.unique(samples, return_counts=True)
    indices = np.argsort(-counts, kind="stable")
    palette = palette[indices[counts[indices] >= 3][:limit]]
    if not len(palette):
        raise ValueError("Need exposed background swatches from several species")
    freq = np.stack([(sky & (pixels == c)).sum(0) for c in palette]).astype("f")
    global_mean = freq.sum((1, 2)) / freq.sum()
    rows = freq.sum(2, keepdims=True)
    rows = (rows + 36 * global_mean[:, None, None]) / (rows.sum(0) + 36)
    prob = (freq + 7 * rows + 2 * global_mean[:, None, None]) / (freq.sum(0) + 9)
    return ((palette[:, None] >> SHIFTS) & 255).astype("u1"), np.rint(255 * np.sqrt(prob)).astype("u1")


def _evidence(pic, prior):
    if prior is None:
        return np.zeros((4, 40, 40), dtype="f")
    swatches, probability = prior
    values, inv = np.unique(pic, return_inverse=True)
    points = ((values[:, None] >> SHIFTS) & 255).astype("f")
    delta = ((points[:, None] - swatches[None]) ** 2).sum(-1)
    likelihood = np.exp(-delta[None] / np.array([130, 1850], "f")[:, None, None])
    prior = np.square(probability.reshape(len(swatches), -1).astype("f") / 255)
    maps = likelihood @ prior
    at = inv.ravel()
    return np.sqrt(np.concatenate([maps[:, at, np.arange(1600)],
                                   likelihood.max(2)[:, at]])).reshape(4, 40, 40)


def _statistics(pic, hint):
    """Count color usage on the frame and on each parity of a dither row."""
    values, inv = np.unique(pic, return_inverse=True)
    size = len(values)
    c = inv.reshape(40, 40)

    def count(x):
        return np.bincount(x, minlength=size)[c]

    total, frame = count(c.ravel()), count(c[FRAME])
    row, parity = c + size * Y, c + size * (2 * Y + X % 2)
    along = np.bincount(row.ravel())[row]
    dots = np.bincount(parity.ravel())[parity]
    ends = (pic == pic[:, :1]) | (pic == pic[:, -1:])
    return (np.log1p(total) / 7, np.log1p(frame) / 4, np.minimum(1, frame * 4 / total),
            along / 40, dots / 20, ends, count(c[hint > .50]) / total, count(c[hint > .24]) / total)


def features(pair, prior):
    """HWC bytes. Duplicating an independent input is the single-image case."""
    if pair.shape != (2, 40, 40, 4) or pair.dtype != np.uint8 or not (pair[..., 3] == 255).all():
        raise ValueError("Expected a pair of opaque 40x40 RGBA images from PMD")
    rgb = pair[..., :3].astype("f")
    delta = abs(rgb[0] - rgb[1]).max(-1)
    codes = colors(pair)
    joint = (codes[0].astype(np.int64) << 24) | codes[1]
    hints = [_evidence(plane, prior) for plane in codes]
    channels = [*GEOMETRY, np.minimum(1, delta / 96), delta > 10]
    channels.extend(_statistics(joint, np.minimum(hints[0][1], hints[1][1])))
    for pic, code, signals in zip(rgb, codes, hints):
        channels.extend(np.moveaxis(pic / 255, -1, 0))
        channels.extend(signals)
        stats = _statistics(code, signals[1])
        channels.extend(stats[k] for k in (0, 1, 2, 6))
    return np.rint(np.stack(channels, -1).clip(0, 1) * 255).astype("u1")


def _silu(x):
    return x / (1 + np.exp(-np.clip(x, -60, 60)))


def _convolve(x, w, bias, step):
    """Cross-correlation using a strided window and folded batch norm."""
    b, h, width, channels = x.shape
    data = np.pad(x, ((0, 0), (step, step), (step, step), (0, 0)))
    window = np.lib.stride_tricks.sliding_window_view(data, (2 * step + 1,) * 2, axis=(1, 2))
    patches = window[..., ::step, ::step].transpose(0, 1, 2, 4, 5, 3)
    return (patches.reshape(b * h * width, channels * 9) @ w + bias).reshape(b, h, width, -1)


class Model:
    def __init__(self, path=WEIGHTS):
        with np.load(path, allow_pickle=False) as data:
            self.weights = dict(data)
        if self.weights["format"].item() != 1:
            raise ValueError("Unknown portrait model format")

    def prior(self, emotion):
        p = self.weights
        if "colors_" + emotion not in p:
            return None
        return p["colors_" + emotion], p["map_" + emotion]

    def forward(self, batch):
        p = self.weights
        x = _silu((batch.astype("f") / 127.5 - 1.) @ p["in_w"] + p["in_b"])
        for i, d in enumerate(DILATIONS):
            a, b = f"block{i}_a", f"block{i}_b"
            hidden = _silu(_convolve(x, p[a + "_w"], p[a + "_b"], d))
            x = _silu(x + _convolve(hidden, p[b + "_w"], p[b + "_b"], 1))
        logit = (x @ p["out_w"] + p["out_b"])[..., 0]
        return 1 / (1 + np.exp(-np.clip(logit, -60, 60)))

    def matching_prior(self, pair, emotion):
        """Specials may borrow any emotion's backdrop. Compare only exposed frame colors."""
        prior = self.prior(emotion)
        if prior is not None:
            return prior
        codes = colors(pair)
        winner, best = None, -1.
        for key in self.weights:
            if not key.startswith("colors_"):
                continue
            table = self.prior(key[len("colors_"):])
            hints = np.mean([_evidence(pic, table)[:2] for pic in codes], axis=0)
            strength = (.4 * hints[0] ** 2 + .6 * hints[1] ** 2)[FRAME].mean()
            if strength > best:
                winner, best = table, strength
        return winner

    def predict(self, pair, emotion):
        """Return one probability map per look, with a shared shape if aligned."""
        prior = self.matching_prior(pair, emotion)
        if separate(pair):
            batch = np.stack([features(pair[[i, i]], prior) for i in (0, 1)])
        else:
            batch = features(pair, prior)[None]
        # Reflect the feature maps together with the expression's spatial prior.
        left, right = np.split(self.forward(np.concatenate([batch, batch[:, :, ::-1]])), 2)
        scores = (left + right[:, :, ::-1]) * .5
        return np.broadcast_to(scores, (2, 40, 40))


def classify(pair, scores):
    """Separate a shared highlight from repeated fringes of a sky swatch.

    Do not conflate two foreground paints that are identical in only one
    palette. An independent shiny has no corresponding pixel evidence.
    """
    if scores.shape != (2, 40, 40) or not np.isfinite(scores).all():
        raise ValueError("Expected two finite probability maps")
    codes = colors(pair)
    if separate(pair):
        return np.stack([_select(c, p) for c, p in zip(codes, scores)])
    joint = (codes[0].astype(np.int64) << 24) | codes[1]
    mask = _select(joint, scores[0])
    return np.stack((mask, mask))


def _select(code, p):
    shades, index, counts = np.unique(code, return_inverse=True, return_counts=True)
    idx = index.reshape(40, 40)
    count = counts[idx]
    peak = np.zeros(len(shades), "f")
    np.maximum.at(peak, idx, p)
    outside = np.bincount(idx[p < .15], minlength=len(shades))[idx]
    margin = np.bincount(idx[FRAME & (p < .25)], minlength=len(shades))[idx]
    common = (outside >= 8) & (outside * 3 >= count) & (margin >= 2)
    masks = p >= .5
    # No highly confident foreground use of this particular color pair.
    masks &= ~(common & (peak[idx] < .96))
    air = np.pad((~masks).astype(np.uint8), 1)
    sides = air[1:-1, 2:] + air[1:-1, :-2] + air[2:, 1:-1] + air[:-2, 1:-1]
    exposed = common & (outside * 4 >= count * 3)
    # A streak of uncertain paint can run into the frame (a belly or a fin).
    # Do not erase all of it because the canvas stops there. An isolated
    # sample of the same background color in an opening is less convincing.
    weak = np.pad((p < .9) & (p > .35), 1)
    row = weak[1:-1, 2:] | weak[1:-1, :-2]
    column = weak[2:, 1:-1] | weak[:-2, 1:-1]
    streak = ((row & ((Y == 0) | (Y == 39))) | (column & ((X == 0) | (X == 39))))
    edge = FRAME & ~((sides == 0) & streak)
    masks &= ~(exposed & (p < .78) & ((sides >= 2) | edge))

    # A two-color dither can contain individual flecks of paint that have
    # no relation to the nearby subject. Look for isolated dots and their
    # continuation along an exposed horizontal stripe.
    dust = (p > .25) & (p < .8) & (sides >= 3) & ~FRAME
    adjacent = np.zeros_like(masks)
    for direction in (-1, 1):
        shift = 2 * direction
        other = X + shift
        in_range = (other > 0) & (other < 39)
        sample = (X + direction).clip(0, 39)
        repeat = (other + direction).clip(0, 39)
        adjacent |= (in_range & dust[Y, other.clip(0, 39)] & (p[Y, sample] < .15)
                     & (code[Y, sample] == code[Y, repeat]))
    stripe = np.roll(code, 1, axis=1) == np.roll(code, -1, axis=1)
    masks &= ~((dust & stripe & (sides == 4)) | ((p < .8) & adjacent & (sides >= 2)))
    # A rare edge shade with three solid neighbors can be part of the ink.
    masks |= (p >= .4) & (count < 6) & (sides <= 1) & ~FRAME
    return masks | _clipped_details(masks, code, p)


def _clipped_details(mask, code, p):
    """Keep a short shaded feature where the portrait cuts through it.

    A highlight or belly can reuse sky colors at the bottom edge. Require
    matching end caps, solid backing, and at least two shades in the
    clipped detail. A solid band is often actual sky between two outlines.
    """
    result = np.zeros_like(mask)
    if not np.any(FRAME & ~mask & (p >= .35)):
        return result
    for edge, step in (((0, slice(None)), 40), ((-1, slice(None)), -40),
                       ((slice(None), 0), 1), ((slice(None), -1), -1)):
        if not ((~mask[edge]) & (p[edge] >= .35)).any():
            continue
        anchors = np.flatnonzero(mask[edge] & (p[edge] >= .93))
        for lo, hi in zip(anchors, anchors[1:]):
            if not 4 <= hi - lo <= 9 or code[edge][lo] != code[edge][hi]:
                continue
            cells = (Y[edge] * 40 + X[edge])[lo + 1:hi]
            if mask.flat[cells].all() or np.ptp(code.flat[cells]) == 0:
                continue
            score = p.flat[cells]
            if score.min() < .35 or score.mean() < .5 or score.max() < .7:
                continue
            if mask.flat[cells + step].all() and p.flat[cells + step].min() >= .93:
                result.flat[cells] = True
    return result
