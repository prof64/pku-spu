"""Build a local comparison of proposed or saved portraits on the native grid.

    python3 tools/portrait_gallery.py ../SpriteCollab ../gallery --manifest ../new/manifest.json
    python3 tools/portrait_gallery.py ../SpriteCollab ../gallery --decisions ../plan/decisions.jsonl

    python3 tools/portrait_gallery.py ../SpriteCollab ../gallery --before 529bee22

Use proposals and manifests before landing. After landing, pass the Git revision
holding the original inputs. The viewer is offline and never edits a sprite.
"""
import argparse
import base64
import json
from pathlib import Path

import numpy as np

if __package__:
    from . import portrait_frame as frame, portrait_openings as openings, portrait_review as review
    from .spufile import Sprite, png_write
else:
    import portrait_frame as frame, portrait_openings as openings, portrait_review as review
    from spufile import Sprite, png_write


def raster(rows):
    """One row per expression. Three pairs of regular and shiny source pixels."""
    data = np.asarray(rows)
    if not len(data) or data.dtype != np.uint8 or data.shape[1:] != (3, 2, 40, 40, 4):
        raise ValueError("Expected 40x40 original, previous and candidate RGBA pairs")
    joined = data.transpose(0, 3, 1, 2, 4, 5).copy()
    return png_write(240, 40 * len(data), 6, 8, joined.tobytes())


def small_regions(bits, limit=16):
    """Keep complete four-connected regions up to the given size, including single pixels."""
    result = np.zeros_like(bits)
    remaining = set(np.flatnonzero(bits).tolist())
    while remaining:
        cells = [remaining.pop()]
        for cell in cells:
            # Left and right borders on consecutive rows are unrelated.
            vertical = (cell-40, cell+40)
            left = (cell-1,) if cell % 40 else ()
            right = (cell+1,) if cell % 40 < 39 else ()
            for neighbor in vertical + left + right:
                if neighbor in remaining:
                    cells.append(neighbor)
                    remaining.remove(neighbor)
        if len(cells) <= limit:
            result.flat[cells] = True
    return result


def interrupted_paint(code, mask, enclosed):
    """Small sealed gaps within two pixels of the same source color."""
    hit = np.zeros_like(mask)
    if not enclosed.any():
        return hit
    for shade in np.unique(code[enclosed]):
        ink = mask & (code == shade)
        if ink.any():
            nearby = review.consistency._windows(ink[None], 2)[0] > 0
            hit |= enclosed & (code == shade) & nearby
    return review.matte.flood(enclosed, hit) if hit.any() else hit


def details(code, mask):
    """Inspect the final cut itself. Edits can invalidate the proposal's flags.

    Motion between expressions and the shiny palette help distinguish eye
    highlights and tears from genuine openings. Never auto-fill an opening.
    """
    enclosed = review.enclosed(~mask)
    holes = small_regions(enclosed)
    # A small cut at the border could be the end of a fin or a ribbon.
    edge = small_regions(~mask & ~enclosed, 64) & np.isin(code, np.unique(code[mask]))
    # Count a diagonal attachment as real. Reject short spurs that are still
    # joined to a longer stroke, including the endpoints of a three-pixel line.
    isolated = mask & (review.consistency._windows(mask[None], 1)[0] <= 2)
    flecks = isolated & ~review.matte.around(mask & ~isolated, True)
    diagonal = holes & review.matte.flood(~mask, review.model.FRAME) if holes.any() else holes
    # A cut through a solid color can leave half a gap painted. Require
    # a shared side. Diagonal pairs are often deliberate dither.
    split = np.zeros_like(mask)
    for dy, dx in ((1, 0), (0, 1)):
        a, b = np.s_[dy:, dx:], np.s_[:40-dy, :40-dx]
        seam = (code[a] == code[b]) & (mask[a] != mask[b])
        split[a] |= seam
        split[b] |= seam
    return {"tiny_gaps": holes & ~diagonal, "diagonal_gaps": diagonal, "flat_cuts": split,
            "edge_gaps": edge, "flecks": flecks,
            "interrupted_paint": interrupted_paint(code, mask, holes & ~diagonal),
            "dither": review.consistency.checkerboard(code, mask)}


def corner_cuts(code, alpha):
    """Find solid ends of gaps that match the sky across a corner.

    Follow both diagonals in both directions. A glint or a drop can be
    a real one-pixel detail, so only flag it for review.
    """
    visible, open_air = alpha >= 192, alpha == 0
    hits = np.zeros_like(visible)
    for left, right in ((np.s_[:-1, :-1], np.s_[1:, 1:]),
                        (np.s_[:-1, 1:], np.s_[1:, :-1])):
        same = code[left] == code[right]
        hits[left] |= same & visible[left] & open_air[right]
        hits[right] |= same & visible[right] & open_air[left]
    return hits


def abrupt_rims(code, alpha):
    """Find opaque ends of otherwise softened or cleared source swatches."""
    soft = (alpha > 0) & (alpha < 170)
    solid = alpha >= 221
    hits = np.zeros_like(solid)
    if not soft.any():
        return hits
    shades, counts = np.unique(code[soft], return_counts=True)
    for shade, n in zip(shades, counts):
        if n < 3:
            continue
        same = code == shade
        ends = solid & same
        # Avoid shading inside the body. The shade must be present in
        # the sky or occur at least three times as often on a soft edge.
        if ends.any() and (np.any(same & (alpha == 0)) or n >= 3 * ends.sum()):
            seed = ends & review.matte.around(soft & same, True)
            if seed.any():
                hits |= small_regions(ends, 16) & seed
    return hits


def soft_dither(code, alpha):
    """Spot a bright backdrop band continuing just inside a translucent rim."""
    edge = review.consistency.checkerboard(code, alpha >= 180)
    if not edge.any():
        return edge
    sky = np.isin(code, np.unique(code[alpha == 0]))
    if not (sky & edge).any():
        return np.zeros_like(edge)
    # Require two bright alternating tiles sharing a corner and a color
    # exposed in this look. Single tiles abound on shaded outlines.
    light = ((code >> 16) + 2 * ((code >> 8) & 255) + (code & 255)) >= 400
    a, b = code[:-1, :-1], code[:-1, 1:]
    tiles = (a == code[1:, 1:]) & (b == code[1:, :-1]) & (a != b)
    tiles &= light[:-1, :-1] & light[:-1, 1:] & (sky[:-1, :-1] | sky[:-1, 1:])
    spans = np.zeros_like(code, dtype=np.uint8)
    for dy in (0, 1):
        for dx in (0, 1):
            spans[dy:dy + 39, dx:dx + 39] += tiles
    near = review.consistency._windows((alpha == 0)[None], 2)[0] > 0
    return edge & near & (spans > 1)


def detail_flags(pair, masks, opacity=None):
    """Use paired swatches for aligned looks. Check a redrawn shiny independently."""
    palettes = code = review.model.colors(pair)
    independent = review.model.separate(pair)
    if not independent:
        joint = (code[0].astype(np.int64) << 24) | code[1]
        code = (joint, joint)
    regular = details(code[0], masks[0])
    same = not independent and np.array_equal(masks[0], masks[1])
    shiny = regular if same else details(code[1], masks[1])
    # Sparse coordinates keep the offline gallery small.
    flags = {key: [np.flatnonzero(plane[key]).tolist() for plane in (regular, shiny)]
             for key in regular if regular[key].any() or shiny[key].any()}
    if opacity is not None:
        # A shared mask can still expose a different pattern in the shiny.
        dither = [marks["dither"] | soft_dither(plane, alpha)
                  for plane, alpha, marks in zip(palettes, opacity, (regular, shiny))]
        if any(m.any() for m in dither):
            flags["dither"] = [np.flatnonzero(m).tolist() for m in dither]
        corners = [corner_cuts(plane, alpha) & ~marks["flat_cuts"]
                   for plane, alpha, marks in zip(code, opacity, (regular, shiny))]
        if any(m.any() for m in corners):
            flags["corner_cuts"] = [np.flatnonzero(m).tolist() for m in corners]
        rims = [abrupt_rims(plane, alpha) for plane, alpha in zip(code, opacity)]
        if any(m.any() for m in rims):
            flags["abrupt_rims"] = [np.flatnonzero(m).tolist() for m in rims]
    return flags


def align_pose(marks, i):
    """Coordinates outside the frame are safe to index, never counted as matches."""
    offsets = np.asarray(list(review.consistency._offsets(marks, i)), dtype="i")
    j, dy, dx = (v[:, None, None] for v in offsets.T)
    y, x = review.model.Y + dy, review.model.X + dx
    valid = (0 <= y) & (y < 40) & (0 <= x) & (x < 40)
    return offsets, valid, (j, y.clip(0, 39), x.clip(0, 39))


def enclosed_strokes(offsets, valid, alpha, other, left, right, similar):
    """Catch lost highlights and fills even when the palette changed.

    A yellow sky can share a swatch with a yellow star. When the two
    palettes differ, look for filled copies of the same small region.
    Compare ink around it, without counting the region itself as a change.
    """
    holes = small_regions(review.enclosed(alpha == 0), 32)
    if not holes.any():
        return {}
    boxes = review.consistency._windows
    common = valid & (alpha >= 154) & (other >= 154) & (abs(left - right) < 22)
    dark = boxes(common & (left < 140), 4)
    local = boxes(common, 2)
    shifted = valid & ~holes & ((left < 116) != (right < 116)) & (abs(left - right) > 38)
    wrong = boxes(shifted, 3)
    support = valid & holes & (dark >= 6) & (local >= 5) & (wrong <= 2)
    support &= boxes(common, 1) >= 1
    votes = support & (other >= 204)
    if not votes.any():
        return {}
    starts = np.flatnonzero(np.r_[True, np.diff(offsets[:, 0]) != 0])
    fills = np.logical_or.reduceat(votes, starts, axis=0).sum(0)
    gaps = np.logical_or.reduceat(support & (other == 0), starts, axis=0).sum(0)
    close = (votes & similar & (wrong == 0) & (local >= 9)).any(0)
    check = (fills > gaps) & ((fills >= 2) | close)
    if not check.any():
        return {}
    score = votes * (dark + 2 * local + 10 * similar - 4 * wrong)
    best = score.argmax(0).ravel()
    return {int(p): offsets[best[p]].tolist() for p in np.flatnonzero(check)}


def clipped_strokes(offsets, possible, alpha, color, other, difference):
    """Find missing tips where a stroke runs out of the frame.

    Require the same swatch to continue into solid paint in both poses.
    The swatch can change between poses, so anchor the match with nearby
    strokes of *other* colors. A sky patch by itself cannot be an anchor.
    """
    margin = review.model.FRAME
    kept = alpha >= 180
    sites = margin & possible.any(0) & review.matte.around(alpha != 0, True)
    if not sites.any():
        return {}
    result = {}
    for y, x in zip(*np.where(sites)):
        box = np.s_[max(0, y-4):y+5, max(0, x-4):x+5]
        shade = color[y, x]
        adjacent = (color[box] == shade) & kept[box]
        # A cropped tip may be two pixels deep.
        adjacent &= (abs(review.model.Y[box] - y) <= 2) & (abs(review.model.X[box] - x) <= 2)
        if not adjacent.any():
            continue
        ref = np.flatnonzero(possible[:, y, x] & (difference[:, y, x] <= 44))
        if not len(ref):
            continue
        crop = (ref, *box)
        witness = other[crop]
        matched = (witness[:, adjacent] == other[ref, y, x, None]).any(1)
        anchors = kept[box] & (color[box] != shade)
        agree = (witness[:, anchors] == color[box][anchors]).sum(1)
        wrong = (witness[:, anchors] < 0) | (difference[crop][:, anchors] > 32)
        clash = wrong.sum(1)
        score = np.where(matched & (agree >= 5) & (clash <= 2), agree - 2 * clash, 0)
        if score.max() > 0:
            result[int(40 * y + x)] = offsets[ref[score.argmax()]].tolist()
    return result


def matching_strokes(pictures, opacity):
    """Find cuts through ink that survives in another expression of the same form.

    Return a reference pose and translation for each marked pixel. Look at the
    artist's original color before unmixing. A similar sky alone is inadequate
    evidence, so require nearby matching strokes and reject moving outlines.
    """
    result = [{} for _ in pictures]
    if len(pictures) < 2:
        return result
    boxes = review.consistency._windows
    rgb = pictures[..., :3].astype(np.int16)
    luma = rgb @ np.array([.25, .6, .15], "f")
    marks = list(review.consistency._landmarks(luma))
    codes = review.model.colors(pictures)
    for i, alpha in enumerate(opacity):
        if alpha.all():
            continue
        offsets, valid, src = align_pose(marks, i)
        solid = valid & (opacity[src] >= 192)
        possible = solid & (alpha == 0)
        if not possible.any():
            continue
        difference = np.zeros(valid.shape, dtype=np.int16)
        for c in np.moveaxis(rgb, -1, 0):
            np.maximum(difference, abs(c[i] - c[src]), out=difference)
        a, b = luma[i], luma[src]
        result[i].update(enclosed_strokes(offsets, valid, alpha, opacity[src],
                                          a, b, difference <= 36))
        if (possible & review.model.FRAME).any():
            other = np.where(solid, codes[src], -1)
            result[i].update(clipped_strokes(offsets, possible, alpha, codes[i], other, difference))
        alike = difference <= 13
        possible &= alike
        if not possible.any():
            continue
        common = alike & solid & (alpha >= 144)
        near = boxes(common, 3)
        dark = boxes(common & (a < 135), 4)
        clash = valid & ((a < 112) != (b < 112)) & (abs(a - b) > 42)
        mismatch = boxes(clash, 3)
        strong = (dark >= 4) & (near >= 5) & (mismatch <= 1)
        # A matching block of more than one shade can be meaningful even
        # when the drawing uses a very light outline.
        identical = (boxes(valid & ~alike, 3) == 0) & (near >= 9) & (dark >= 1)
        votes = possible & (strong | identical)
        if votes.any():
            score = votes * (near + 2 * dark + 15 * identical - 6 * mismatch)
            best = score.argmax(0).ravel()
            for p in np.flatnonzero(votes.any(0)):
                result[i][int(p)] = offsets[best[p]].tolist()
    return result


def local_gaps(codes, luma, opacity):
    """Let a small feature move independently from the rest of its pose.

    Compare only dark contours. Each center must be opaque sky paint in
    one drawing and transparent in the other. Keep a reference offset,
    never any paint from the other expression.
    """
    sky = np.zeros_like(codes, bool)
    frequent = sky.copy()
    for i, (plane, alpha) in enumerate(zip(codes, opacity)):
        colors, index = np.unique(plane, return_inverse=True)
        grid = index.reshape(40, 40)
        cut = np.bincount(grid[alpha == 0], minlength=len(colors))
        kept = np.bincount(grid[alpha >= 192], minlength=len(colors))
        sky[i] = (cut >= 2)[grid]
        frequent[i] = (cut / (cut + kept + 1) >= .3)[grid]
    outline = (luma < 139) & (opacity >= 144) & ~sky
    boxes = review.consistency._windows
    near = (boxes(outline, 1) >= 2) & (boxes(outline, 3) >= 6)
    return local_matches(codes, outline, near & sky & frequent & (opacity >= 192),
                         near & (opacity == 0))


def changing_colors(pairs, opacity):
    """Find a spot that stays solid in two poses but changes with the sky.

    Compare only shared colors inside matching contours. Exclude independently
    drawn palettes, large fills and colors common to the other expressions.
    A small bright detail can still be real, especially in an eye.
    """
    codes, other = np.moveaxis(review.model.colors(pairs), 1, 0)
    aligned = np.array([not review.model.separate(pair) for pair in pairs])
    visible = (opacity.min(1) >= 192) & aligned[:, None, None]
    stable = (codes == other) & visible
    rgb = pairs[:, 0, ..., :3].astype("f")
    luma = rgb @ np.array([.25, .6, .15], "f")
    sky = np.zeros_like(stable)
    rare = sky.copy()
    ink = np.concatenate([np.unique(c[m]) for c, m in zip(codes, stable)])
    palette, usage = np.unique(ink, return_counts=True)
    uncommon = np.isin(codes, palette[usage <= 2])
    for i, (plane, alpha) in enumerate(zip(codes, opacity)):
        colors, index = np.unique(plane, return_inverse=True)
        grid = index.reshape(40, 40)
        cut = np.bincount(grid[alpha.max(0) == 0], minlength=len(colors))
        kept = np.bincount(grid[stable[i]], minlength=len(colors))
        sky[i] = (cut >= 2)[grid]
        rare[i] = (kept <= 12)[grid]
    spots = stable & uncommon & rare & (luma > 100)
    outline = visible & ~spots & (luma < 142)
    boxes = review.consistency._windows
    near = (boxes(outline, 1) >= 2) & (boxes(outline, 3) >= 6)
    return local_matches(codes, outline, spots & near, spots & near, sky=sky)


def local_matches(codes, outline, source, target, *, sky=None):
    """Return the best translated reference for each matching contour."""
    result = [{} for _ in codes]
    i, y, x = np.nonzero(source)
    j, v, u = np.nonzero(target)
    if not len(i) or not len(j):
        return result
    lines = np.where(outline, codes, -1)
    padded = np.pad(lines, ((0, 0), (4, 4), (4, 4)), constant_values=-1)
    tiles = np.lib.stride_tricks.sliding_window_view(padded, (9, 9), axis=(1, 2))
    centers = tiles[..., 3:6, 3:6]
    # Avoid materializing the full set of 9x9 patch pairs for large sheets.
    size = max(1, 65536 // len(j))
    best = np.full(len(i), -np.inf)
    for start in range(0, len(i), size):
        part = slice(start, start + size)
        nearby = (i[part, None] != j) & (abs(y[part, None] - v) <= 8) & (abs(x[part, None] - u) <= 8)
        a, b = np.nonzero(nearby)
        a += start
        if sky is not None:
            left = codes[i[a], y[a], x[a]]
            right = codes[j[b], v[b], u[b]]
            shifts = review.model.SHIFTS
            delta = ((left[:, None] >> shifts) & 255) - ((right[:, None] >> shifts) & 255)
            changed = (delta * delta).sum(1) >= 32**2
            backdrop = sky[i[a], y[a], x[a]] | sky[j[b], v[b], u[b]]
            a, b = a[changed & backdrop], b[changed & backdrop]
        left, right = centers[i[a], y[a], x[a]], centers[j[b], v[b], u[b]]
        agree = ((left >= 0) & (left == right)).sum((1, 2)) >= 2
        a, b = a[agree], b[agree]
        for lo in range(0, len(a), 4096):
            s, t = a[lo:lo + 4096], b[lo:lo + 4096]
            left, right = tiles[i[s], y[s], x[s]], tiles[j[t], v[t], u[t]]
            match = (left >= 0) & (left == right)
            wrong = (left != right)
            inner = match[:, 2:7, 2:7].sum((1, 2))
            clash = wrong[:, 2:7, 2:7].sum((1, 2))
            outer, miss = match.sum((1, 2)), wrong.sum((1, 2))
            valid = (inner >= 5) & (clash <= 3) & (outer >= 10) & (2 * miss <= outer + 9)
            dy, dx = v[t] - y[s], u[t] - x[s]
            score = 20 * (inner - clash) + 5 * outer - 4 * miss - 3 * (abs(dx) + abs(dy))
            for k in np.flatnonzero(valid):
                c = s[k]
                if score[k] > best[c]:
                    best[c] = score[k]
                    result[i[c]][int(40 * y[c] + x[c])] = [int(j[t[k]]), int(dy[k]), int(dx[k])]
    return result


def repeated_opening(offsets, valid, alpha, other, left, right, same_color):
    """Look for a hidden background band using at least two other poses.

    Require both a local outline and agreement across the drawing. A
    shifted eye or mouth can match at several offsets in a single pose.
    Count that pose only once. A matching painted pixel votes against a
    gap. Isolated disagreements are too weak unless grouped together.
    """
    boxes = review.consistency._windows
    # align_pose groups candidate translations by the other drawing.
    starts = np.flatnonzero(np.r_[True, np.diff(offsets[:, 0]) != 0])
    if len(starts) < 2:
        return {}
    open_area = valid & (other == 0) & (alpha >= 192) & (left > 85) & ~same_color
    if not open_area.any():
        return {}
    common = valid & (abs(left - right) <= 24) & (alpha >= 154) & (other >= 154)
    ink = common & (left < 130)
    outline = valid & (((left < 130) & (alpha >= 154)) | ((right < 130) & (other >= 154)))
    fraction = ink.sum((1, 2)) / np.maximum(1, outline.sum((1, 2)))
    near, dark = boxes(common, 3), boxes(ink, 4)
    clash = valid & ((left < 105) != (right < 105)) & (abs(left - right) > 44)
    wrong = boxes(clash, 3)
    anchor = (dark >= 5) & (near >= 6) & (wrong <= 1) & (boxes(common, 1) >= 1)
    anchor &= fraction[:, None, None] > .22
    votes = open_area & anchor
    if not votes.any():
        return {}
    keep = common & same_color & anchor
    opened = np.logical_or.reduceat(votes, starts, axis=0).sum(0)
    painted = np.logical_or.reduceat(keep, starts, axis=0).sum(0)
    gaps = (opened >= 2) & (opened > painted)
    gaps &= boxes(gaps[None], 2)[0] >= 3
    if not gaps.any():
        return {}
    score = votes * (near + 2 * dark - 4 * wrong + 16 * fraction[:, None, None])
    best = score.argmax(0).ravel()
    return {int(p): offsets[best[p]].tolist() for p in np.flatnonzero(gaps)}


def matching_gaps(pictures, opacity):
    """Compare retained paint to open areas beside the same strokes."""
    if len(pictures) < 2:
        return [{} for _ in pictures]
    boxes = review.consistency._windows
    codes = review.model.colors(pictures)
    rgb = pictures[..., :3].astype(np.int16)
    luma = rgb @ np.array([.25, .6, .15], "f")
    result = local_gaps(codes, luma, opacity)
    marks = list(review.consistency._landmarks(luma))
    for i, alpha in enumerate(opacity):
        open_colors, n = np.unique(codes[i][alpha == 0], return_counts=True)
        sky = np.isin(codes[i], open_colors[n >= 2])
        inspect = sky & (alpha >= 192)
        offsets, valid, src = align_pose(marks, i)
        other_alpha = opacity[src]
        left, right = luma[i], luma[src]
        if len(pictures) >= 3:
            repeated = repeated_opening(offsets, valid, alpha, other_alpha, left, right,
                                        codes[i] == codes[src])
            for p, reference in repeated.items():
                result[i].setdefault(p, reference)
        sites = inspect & valid & (other_alpha == 0)
        if not sites.any():
            continue
        alike = valid.copy()
        for c in np.moveaxis(rgb, -1, 0):
            alike &= abs(c[i] - c[src]) <= 16
        common = alike & (other_alpha >= 144) & (alpha >= 144) & ~sky
        outlines = common & (left <= 143)
        near = boxes(common, 3)
        ink = boxes(outlines, 4)
        clash = valid & ((left < 112) != (right < 112)) & (abs(left - right) > 44)
        wrong = boxes(clash, 3)
        # Match outlines, rejecting nearby features that move. A droplet
        # beside a matching cheek can also trigger review, so never auto-cut.
        anchor = (near >= 7) & (ink >= 5) & (wrong <= 1) & (boxes(common, 1) >= 2)
        matched = sites & anchor
        if matched.any():
            score = matched * (near + 2 * ink - 5 * wrong + 2 * ~alike)
            best = score.argmax(0).ravel()
            for p in np.flatnonzero(matched.any(0)):
                result[i][int(p)] = offsets[best[p]].tolist()
    return result


def gradient_bands(pairs, opacity):
    """Look for missed gradient steps at the frame, including palette collisions.

    A dither step may differ by a single RGB level in one look. The other
    look can use a neighboring gradient color for the entire band. Avoid
    flagging ink used in many poses or independently drawn shiny art.
    """
    planes = review.model.colors(pairs)
    cut = (opacity == 0).all(axis=1)
    visible = (opacity >= 128).all(axis=1)
    frame = review.model.FRAME
    result = np.zeros_like(visible)
    common = []
    for look in np.moveaxis(planes, 1, 0):
        swatches = np.concatenate([np.unique(c[m]) for c, m in zip(look, visible)])
        colors, usage = np.unique(swatches, return_counts=True)
        common.append(colors[usage > 2])
    for i, (pair, ink) in enumerate(zip(pairs, visible)):
        if not cut[i].any() or not (ink & frame).any() or review.model.separate(pair):
            continue
        code = (planes[i, 0].astype(np.int64) << 24) | planes[i, 1]
        colors, samples, index = np.unique(code, return_index=True, return_inverse=True)
        grid = index.reshape(40, 40)
        counts = np.bincount(grid[cut[i]], minlength=len(colors))
        sky = np.flatnonzero(counts >= 2)
        if not len(sky):
            continue
        table = pair[..., :3].reshape(2, -1, 3)[:, samples].astype(np.int16)
        delta = abs(table[:, :, None] - table[:, None, sky]).max(-1)
        # Exact pairs shared with sky already have other checks.
        near, far = delta.min(0), delta.max(0)
        alias = ((near <= 3) & (far <= 42) & (far > 0)).any(1)
        if not alias.any():
            continue
        tone = table.mean(2).min(0)
        plausible = (tone > 78) & (tone < 246) & (abs(table[0] - table[1]).max(1) <= 48)
        for plane, frequent in zip(planes[i], common):
            plausible &= ~np.isin(plane.ravel()[samples], frequent)
        spots = ink & (alias & plausible)[grid]
        rim = (spots & frame).sum()
        if rim >= 3 or (rim and np.unique(grid[spots]).size >= 2):
            result[i] = spots
    return result


def split_palettes(pairs, opacity):
    """Flag an unusual patch at the frame that missed a recolor.

    The same regular swatch may be armor in one part and sky elsewhere.
    A shiny recolor can reveal that distinction even when the entire
    exposed sky of that color was mistakenly kept.
    """
    planes = review.model.colors(pairs)
    codes = (planes[:, 0].astype(np.int64) << 24) | planes[:, 1]
    solid = (opacity >= 178).all(axis=1)
    uses = np.concatenate([np.unique(c[m]) for c, m in zip(codes, solid)])
    shades, counts = np.unique(uses, return_counts=True)
    common = shades[counts > 3]
    result = np.zeros_like(solid)
    for i, (pair, code, ink) in enumerate(zip(pairs, codes, solid)):
        edge = ink & review.model.FRAME
        if not edge.any() or review.model.separate(pair):
            continue
        values, pos, inv = np.unique(code, return_index=True, return_inverse=True)
        grid = inv.reshape(40, 40)
        colors = pair[..., :3].reshape(2, -1, 3)[:, pos].astype(np.int16)
        delta = abs(colors[0] - colors[1]).max(1)
        size = np.bincount(grid[ink], minlength=len(values))
        dyed = (delta >= 48) & (size >= 4)
        if not dyed.any():
            continue
        looks = np.stack([values >> 24, values & 0xffffff])
        shared = np.any(looks[:, :, None] == looks[:, None, dyed], axis=(0, 2))
        # Quantization can shift the swatch on the rim. Require an
        # unchanged copy of one side of the pair elsewhere in that case.
        unchanged = np.isin(looks, looks[0, delta == 0]).any(axis=0)
        unusual = ~np.isin(values, common) & (colors.mean((0, 2)) > 66)
        possible = shared & unusual & ((delta <= 4) | ((delta <= 44) & unchanged))
        for shade in np.unique(grid[edge & possible[grid]]):
            region = ink & (grid == shade)
            patch = region & ~small_regions(region, 3)
            if (patch & edge).sum() >= 2:
                result[i] |= review.matte.flood(patch, edge & patch)
    return result


def outline_changes(pictures, opacity):
    """Find a large one-sided change between otherwise similar portraits.

    Use the source for alignment and the reviewed alpha for the difference.
    In particular, a shadow can share every shade with the backdrop in a
    recolored pose. Its own colors need not match those of the reference.
    """
    result = [None] * len(pictures)
    luma = pictures[..., :3] @ np.array([.25, .60, .15], "f")
    for i, alpha in enumerate(opacity):
        common = (opacity > 0) & (alpha > 0)
        agree = common & (np.abs(luma - luma[i]) <= 10)
        size = common.sum((1, 2))
        matches = agree.sum((1, 2))
        peers = (size >= 200) & (matches >= .83 * size)
        peers[i] = False
        if not peers.any():
            continue
        lost = (alpha == 0) & (opacity >= 192)
        extra = (alpha >= 192) & (opacity == 0)
        best = 0
        for change, reverse in ((lost, extra), (extra, lost)):
            mass = change.sum((1, 2))
            candidates = peers & (mass >= 6) & (mass >= 8 * reverse.sum((1, 2)))
            if not candidates.any():
                continue
            # A single unusual expression should not flag all its neighbors.
            votes = change[peers].sum(0)
            for j in np.flatnonzero(candidates):
                pixels = change[j] & (2 * votes > peers.sum())
                count = pixels.sum()
                if count < 6 or count * 2 < mass[j]:
                    continue
                rim = common[j] & review.matte.around(pixels, True)
                contact = (rim & agree[j]).sum()
                if contact < min(10, count) or contact < .40 * rim.sum():
                    continue
                score = contact * matches[j] / size[j]
                if score > best:
                    best = score
                    result[i] = (int(j), pixels, change is lost)
    return result


def compare_poses(images, drawings):
    """Evaluate each palette independently, including differently drawn poses."""
    if len(images) == 0:
        return
    grid = np.asarray(images)
    for check in (gradient_bands, split_palettes):
        for row, bits in zip(drawings, check(grid[:, 0], grid[:, 2, ..., 3])):
            if bits.any():
                row["flags"][check.__name__] = [np.flatnonzero(bits).tolist()] * 2
    if len(images) < 2:
        return
    shifts = changing_colors(grid[:, 0], grid[:, 2, ..., 3])
    for drawing, refs in zip(drawings, shifts):
        if refs:
            drawing["flags"]["changing_colors"] = [list(refs), list(refs)]
            drawing["shifts"] = refs
    for k in range(2):
        changes = outline_changes(grid[:, 0, k], grid[:, 2, k, ..., 3])
        for row, match in zip(drawings, changes):
            if match is not None:
                ref, bits, missing = match
                row["flags"].setdefault("outline_changes", [[], []])[k] = np.flatnonzero(bits).tolist()
                row.setdefault("outlines", [None, None])[k] = [ref, bool(missing)]
        for check, flag, field in ((matching_strokes, "matching_strokes", "matches"),
                                   (matching_gaps, "matching_gaps", "openings")):
            found = check(grid[:, 0, k], grid[:, 2, k, ..., 3])
            for row, refs in zip(drawings, found):
                if refs:
                    row["flags"].setdefault(flag, [[], []])[k] = list(refs)
                    row.setdefault(field, [{}, {}])[k] = refs


def candidate(path, record, row, faces, binding):
    """Read the actual Smeargle file and bind all six columns to its receipt."""
    data = path.read_bytes()
    if review.digest(data) != record["sha256"]:
        raise ValueError(f"{row['id']}: candidate changed")
    sprite = Sprite.parse(data)
    receipt = json.loads(sprite.extra(review.editor.RECEIPT) or "{}")
    if receipt.get("version") != review.VERSION:
        raise ValueError(f"{row['id']}: no full receipt")
    items = review.validate_plan(row, faces, binding, receipt, review.checkpoint()["model_sha256"])
    placed = review.inputs._placed(sprite)
    if set(placed) != set(items):
        raise ValueError(f"{row['id']}: missing drawings")
    pixels = {}
    for face in faces:
        key = face["drawing"]
        art = np.stack([placed[key][look] for look in review.LOOKS])
        if (items[key]["rgba_sha256"] != review.rgba_hashes(art)
                or items[key]["source_rgba_sha256"] != review.digest(review.original(face).tobytes())):
            raise ValueError(f"{row['id']} {key}: changed art")
        pixels[key] = art
    return items, pixels


def earlier(row, receipt, commit):
    """Require the original sprite used in Smeargle, even after a later promotion."""
    key = row["id"] + ".spu"
    path = receipt.get("input")
    if receipt.get("version") != review.VERSION or path not in (key, "sources/" + key):
        raise ValueError(f"{row['id']}: missing the original input path")
    data = review.provenance.git("cat-file", "blob", f"{commit}:{path}")
    # A border revision retains the full original review. The comparison
    # may select either exact input, never an arbitrary earlier version.
    binding = review.digest(data)
    while binding != receipt["input_sha256"]:
        receipt = receipt.get("previous_review")
        if not receipt or receipt.get("version") != review.VERSION or receipt["input"] != path:
            raise ValueError(f"{row['id']}: baseline differs from the recorded Smeargle input")
    return review.inputs._placed(Sprite.parse(data))


def form_edges(picture):
    """Compact layout of color changes and stronger outlines, independent of hue."""
    rgb = picture[..., :3].astype(np.int16)
    edges = []
    for axis in (0, 1):
        distance = np.abs(np.diff(rgb, axis=axis)).max(axis=2)
        edges.extend(((distance > 0).ravel(), (distance >= 60).ravel()))
    return int.from_bytes(np.packbits(np.concatenate(edges)).tobytes(), "big")


def compare_forms(entries, groups):
    """Match a drawing to the same expression in structurally similar forms.

    Each group is keyed by species, expression, gender and palette. Report
    only clear disagreements about solid versus empty pixels. A real form
    difference, such as a longer horn, also belongs in the review.
    """
    for (*_, look), group in groups.items():
        if len(group) < 2:
            continue
        links = [[] for _ in group]
        for n, (_, _, left, _) in enumerate(group):
            for k in range(n):
                right = group[k][2]
                common = (left & right).bit_count()
                if common < 100:
                    continue
                score = common / (left | right).bit_count()
                if score >= .84:
                    links[n].append((score, k))
                    links[k].append((score, n))
        for neighbors, (entry_id, index, _, alpha) in zip(links, group):
            if not neighbors:
                continue
            best = max(neighbors)[0]
            peers = [group[j] for s, j in sorted(neighbors, reverse=True) if s >= best - .115]
            ref = np.stack([peer[3] for peer in peers])
            differs = ((alpha == 0) & (ref >= 192)) | ((alpha >= 192) & (ref == 0))
            positions = np.flatnonzero(3 * differs.sum(0) >= 2 * len(peers)).tolist()
            if not positions:
                continue
            drawing = entries[entry_id]["drawings"][index]
            drawing["flags"].setdefault("form_differences", [[], []])[look] = positions
            matches = drawing.setdefault("forms", [{}, {}])[look]
            for p in positions:
                matches[p] = list(peers[differs[:, p].argmax()][:2])


def entry(row, faces, plan, revision, saved, filename, *, baseline=None, form_groups=None, entry_id=None):
    path, binding, sprite, _, previous = review.source(row, revision)
    if baseline:
        before = earlier(row, previous, baseline)
        if set(before) != {f["drawing"] for f in faces}:
            raise ValueError(f"{row['id']}: baseline and saved drawings differ")
        source = dict(row, file=previous["input"])
        items, pixels = candidate(path, dict(sha256=binding), source, faces, previous["input_sha256"])
        faces = [dict(f, **before[f["drawing"]]) for f in faces]
        previous = previous.get("previous_matte", {})
    elif saved:
        items, pixels = candidate(Path(plan["file"]), plan, row, faces, binding)
    else:
        items = review.validate_plan(row, faces, binding, plan, review.checkpoint()["model_sha256"])
        pixels = {f["drawing"]: review.render(f, items[f["drawing"]], previous=previous,
                                            locked=len(sprite.palettes) > 2) for f in faces}
    images, drawings = [], []
    for f in faces:
        key = f["drawing"]
        before = np.stack([f[look] for look in review.LOOKS])
        new = pixels[key]
        images.append([review.original(f), before, new])
        if form_groups is not None:
            for look in (0, 1):
                group = (row["number"], f["expression"], key == "portrait-female", look)
                edges = form_edges(images[-1][0][look])
                alpha = new[look, ..., 3].flatten()
                form_groups.setdefault(group, []).append((entry_id, len(drawings), edges, alpha))
        old_mask, new_mask = (p[..., 3] > 0 for p in (before, new))
        changes = [(~old_mask & new_mask), (old_mask & ~new_mask),
                   (old_mask & new_mask & (new != before).any(-1))]
        flags = {}
        for name, bits in items[key].get("inspection", {}).items():
            if name in ("dither", "glints"):  # Recompute on the final cut, even if all flags disappear.
                continue
            flags[name] = [base64.b64encode(np.packbits(b).tobytes()).decode("ascii")
                           for b in review.unpack(bits)]
        flags.update(detail_flags(images[-1][0], new_mask, new[..., 3]))
        if "frame_ink" in items[key]:
            repaired = review.unpack(items[key]["frame_ink"])
            flags["frame_ink"] = [np.flatnonzero(b).tolist() for b in repaired]
        elif "paint" in f and len(sprite.palettes) == 2:
            proposed = frame.corrections(f, items[key], new)
            border = (proposed != new).any(3)
            if border.any():
                flags["opaque_border"] = [np.flatnonzero(b).tolist() for b in border]
        if "opened_sky" in items[key]:
            opened = review.unpack(items[key]["opened_sky"])
            flags["opened_sky"] = [np.flatnonzero(b).tolist() for b in opened]
        elif "mask_delta" in items[key] and len(sprite.palettes) == 2:
            patch = openings.inspect(f, items[key], new)
            if patch is not None:
                flags["filled_sky"] = [np.flatnonzero(patch).tolist()] * 2
        glints = review.consistency.glints(images[-1][0], new_mask)
        if glints.any():
            flags["glints"] = [np.flatnonzero(b).tolist() for b in glints]
        if "soft_edges" in items[key]:
            flags["soft_edges"] = [np.flatnonzero(b).tolist() for b in review.unpack(items[key]["soft_edges"])]
        drawings.append(dict(key=key, expression=f["expression"], female=key == "portrait-female",
                             counts=np.stack([b.sum((1, 2)) for b in changes], -1).tolist(),
                             selected=bool(previous.get("selection") and key == "portrait"),
                             preserved=bool(items[key]["preserve_selection"]), flags=flags))
    compare_poses(images, drawings)
    filename.write_bytes(raster(images))
    return dict(id=row["id"], name=row["name"], dex=row["number"],
                gen=int(row["id"].split("/")[0][3:]), file=filename.name, drawings=drawings)


def build(checkout, output, records, *, saved, only=None, baseline=None):
    checkout, output = checkout.resolve(), output.resolve()
    if output.is_relative_to(review.ROOT) or output.is_relative_to(checkout):
        raise ValueError("Choose an unused output directory outside the repositories")
    choices = {r["id"]: r for r in records}
    if baseline:
        if not saved or choices:
            raise ValueError("Use a baseline only when reading the saved library")
        baseline = review.provenance.git("rev-parse", "--verify", "--end-of-options",
                                         baseline + "^{commit}").decode().strip()
        selected = set(only) if only else None
    else:
        if not choices or len(records) != len(choices):
            raise ValueError("Expected a nonempty list with one record per sprite")
        selected = set(only) if only else set(choices)
        if not selected <= choices.keys():
            raise ValueError("Unknown ID")
    revision = review.inputs.pmd.revision(checkout, None)
    output.mkdir(parents=True, exist_ok=False)
    images = output / "images"
    images.mkdir()
    entries = []
    form_groups = {}
    for row, faces in review.inputs.load_faces(checkout, review.ROOT, only=selected, include_reviewed=True):
        if not faces:
            continue
        record = choices.get(row["id"])
        entries.append(entry(row, faces, record, revision, saved, images / f"{len(entries)}.png",
                             baseline=baseline, form_groups=form_groups, entry_id=len(entries)))
    compare_forms(entries, form_groups)
    if not entries or (selected and len(entries) != len(selected)):
        raise ValueError("Incomplete gallery")
    data = json.dumps(dict(saved=saved, entries=entries), ensure_ascii=False, separators=(",", ":"))
    template = Path(__file__).with_suffix(".html").read_text()
    index = output / "index.html"
    index.write_text(template.replace("__PORTRAIT_DATA__", data.replace("<", "\\u003c")))
    print(index, len(entries), "sprites,", sum(len(e["drawings"]) for e in entries), "drawings")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("checkout", type=Path)
    parser.add_argument("output", type=Path)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--manifest", type=Path)
    source.add_argument("--decisions", type=Path)
    source.add_argument("--before", help="compare the saved library to its original Git revision")
    parser.add_argument("--only", nargs="+")
    args = parser.parse_args()
    rows = []
    if args.manifest:
        rows = json.loads(args.manifest.read_text())
    elif args.decisions:
        rows = [json.loads(s) for s in args.decisions.read_text().splitlines()]
    build(args.checkout, args.output, rows, saved=not args.decisions, only=args.only, baseline=args.before)


if __name__ == "__main__":
    main()
