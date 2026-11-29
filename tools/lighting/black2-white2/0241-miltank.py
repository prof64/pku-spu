# Miltank: a cow in a short pink coat with a black hood over the head and neck, black ears and black patches
# on the back; a bare cream udder with four pink teats; black hooves on all four limbs; two small white
# horns; a thin yellow tail ending in a black ball. Every entry is about its milk ("Its milk is packed with
# nutrition", Gold) or its strength; none describes a surface. The painted art shades all of it flat and
# soft: the only highlights are the catchlight in the eye and one white spot on the nose. Nothing glows.
# Colors: 5 4 3 2 the pink, dark to light; 1 the pale muzzle and the teats' light spot; 8 7 6 the udder's
# creams (7 8 9 the tail, 8 the ear's inside); 10 white, 11 pale gray; 12 13 the black parts' two grays;
# 14 black; 15 the blue of the eye.
SOURCE = "sources/black2-white2/0241-miltank.spu"
PINK = [5, 4, 3, 2]
BLACK = [13, 12]
SF = dict(finish=-0.2, body=0.05)         # Short fur (Tauros's coat, Chansey)
H = dict(finish=0.25, body=0.08)          # Hide: plain bare skin
MATERIALS = [
    # black: the line, most of the near hind hoof, the shut eyes' lids; the smile and the brow, which are
    # drawn in the coat's dark pinks
    dict(name="outline", shades=[14, 5, 4], finish=0.1, body=0),
    # the pink coat. Its dark contour (5) is its darkest shade; both views are mostly painted in 3
    dict(name="short fur", shades=PINK, base=2, **SF),
    # the pale front of the muzzle (and the lids of the shut eyes): the same coat, a step paler
    dict(name="short fur, muzzle", shades=[2, 1], base=1, **SF),
    # the black hood, the ears and the patches on the back: the same coat in black, with its gray light
    dict(name="short fur, black patches", shades=BLACK, base=0, **SF),
    # single dark pink pixels that soften the edge of a patch on the back: light only tints them
    dict(name="short fur, patch edges", shades=[], **SF),
    # the yellow inside of the far ear, in one flat color
    dict(name="short fur, ear insides", shades=[8], base=0, **SF),
    # the thin tail: an even yellow cord (as Tauros's tails)
    dict(name="short fur, tail", shades=[9, 8, 7], base=1, **SF),
    # the black ball at the end of the tail: a tuft of longer fur (as Tauros's tail tufts)
    dict(name="fur, tail tuft", shades=[13, 12, 11], base=0, finish=-0.1, body=0.05),
    # the udder: bare skin, painted flat cream. From behind its edge shows in the darker cream
    dict(name="hide, udder", shades=[8, 7, 6], base=2, **H),
    # the four teats: bare pink skin, each with its dark contour and one pale spot
    dict(name="hide, teats", shades=[5, 4, 3, 2, 1], base=3, **H),
    # the nose: two dark gray pixels around a white glint; light only tints it (as Arcanine's)
    dict(name="nose", shades=[], **H),
    # the two small white horns, with their gray shade and dark gray lit-side contour
    dict(name="claw and tooth, horns", shades=[12, 11, 10], base=2, finish=0.7, body=0.05),
    # hooves: hard horn, painted flat with no highlight (Tauros's row)
    dict(name="hooves", shades=BLACK, base=0, finish=0.4, body=0),
    # white, the blue iris, the black pupil
    dict(name="eye (line art)", shades=[14, 15, 10], finish=0.9, body=0),
]
def to(name, colors): return {c: name for c in colors}
def px(view, drawing, colors, *points):
    return [dict(view=view, drawings=[drawing], rect=[x, y, 1, 1], colors=colors) for x, y in points]
LINE, EYE, HORN, TEAT = "outline", "eye (line art)", "claw and tooth, horns", "hide, teats"
COLORS = {14: LINE, **to("short fur", PINK), 1: "short fur, muzzle", **to("short fur, black patches", BLACK),
          **to("hide, udder", [8, 7, 6]), **to(EYE, [15, 10]), 11: HORN, 9: "short fur, tail"}
T = to(TEAT, [5, 4, 3, 2, 1])
RULES = [
    # limbs: the hooves
    dict(drawings=["r-arm01", "l-arm01", "r-leg01", "l-leg01"], colors=to("hooves", BLACK)),
    # the tail: its cord and the ball
    dict(drawings=["tail01"], colors={**to("short fur, tail", [9, 8, 7]), **to("fur, tail tuft", [13, 12, 11])}),
    # the far ear's inside
    dict(view="front", drawings=["r-ear01"], colors={8: "short fur, ear insides"}),
    # horns
    dict(view="front", drawings=["head01"], rect=[8, 4, 4, 4], colors=to(HORN, [12, 11, 10])),
    dict(view="front", drawings=["head01"], rect=[16, 4, 5, 4], colors=to(HORN, [12, 11, 10])),
    dict(view="back", drawings=["head01"], rect=[11, 2, 11, 3], colors=to(HORN, [12, 11, 10])),
    # the eyes' pupils (their white and blue are the eye wherever they are)
    dict(view="front", drawings=["head01"], rect=[7, 13, 1, 4], colors={14: EYE}),
    dict(view="front", drawings=["head01"], rect=[14, 13, 4, 4], colors={14: EYE}),
    dict(view="front", drawings=["head01-eyes-open"], rect=[3, 3, 1, 4], colors={14: EYE}),
    dict(view="front", drawings=["head01-eyes-open"], rect=[10, 3, 4, 4], colors={14: EYE}),
    # the nose
    dict(view="front", drawings=["head01"], rect=[6, 17, 3, 1], colors={12: "nose", 10: "nose"}),
    # the smile and the brow line
    dict(view="front", drawings=["head01"], rect=[7, 20, 7, 2], colors={5: LINE, 4: LINE}),
    dict(view="front", drawings=["head01"], rect=[15, 12, 3, 1], colors={5: LINE, 4: LINE}),
    dict(view="front", drawings=["head01-eyes-open"], rect=[11, 2, 3, 1], colors={5: LINE, 4: LINE}),
    # the four teats on the udder
    dict(view="front", drawings=["body01"], rect=[1, 15, 5, 4], colors=T),
    dict(view="front", drawings=["body01"], rect=[11, 16, 5, 4], colors=T),
    *px("front", "body01", T, (5, 22), (6, 22), (4, 23), (5, 23), (6, 23), (3, 24), (4, 24), (5, 24), (6, 24), (7, 24),
        (3, 25), (4, 25), (5, 25), (6, 25), (4, 26), (5, 26)),
    *px("front", "body01", T, (13, 23), (15, 23), (12, 24), (13, 24), (14, 24), (15, 24), (11, 25), (12, 25), (13, 25),
        (14, 25), (15, 25), (11, 26), (12, 26), (13, 26), (14, 26), (12, 27), (13, 27)),
    # the soft edges of the patches on the back
    *px("back", "body01", {5: "short fur, patch edges"}, (13, 17), (7, 18), (12, 18), (11, 19), (16, 19), (8, 20),
        (10, 20), (14, 20), (17, 20), (20, 20), (13, 21), (18, 21), (5, 22), (12, 22), (11, 24), (8, 25), (4, 26),
        (18, 26), (7, 29), (15, 29), (19, 29), (18, 30)),
]
