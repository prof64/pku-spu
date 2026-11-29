# Mantine: a manta ray. Navy-blue back, pale lilac underside (the zigzag between them is pigment in one skin),
# two feelers on the head, a thin pale ribbon of a tail, black ring marks on the back, gill slits on the
# underside. This sprite draws no Remoraid.
# "Its whole body is very coarse" (Crystal): rough skin, and the painted art shades all of it flat and soft
# with no highlight anywhere, so it is matte Fish skin (Goldeen's row), wings included: they are thick and
# painted exactly like the body.
SOURCE = "sources/black2-white2/0226-mantine.spu"
# Palette: 15 black; 4 3 2 the blue (4 its navy contour); 1 a blend pixel where blue meets lilac (back view);
# 12 10 the lilac underside (shadow, light); 7 5 the tail's pale gray-blue and white; 14 a gray for soft lines
# (the tail's contour, the gill slits, the ends of the mouth line, the eye's inside). 6 8 9 11 13 are not used.
SKIN = dict(finish=0.15, body=0.08)
BLUE, LILAC = [4, 3, 2], [12, 10]
MATERIALS = [
    # black; the navy and the gray where they draw the contour of a pale surface (lilac underside, tail): the
    # palette has no step between those pale colors and these dark lines, so as shades they would speckle
    dict(name="outline", shades=[15, 4, 14], finish=0.1, body=0),
    # back, top of the head, feelers, the top of the wings: both views are mostly the mid blue (3)
    dict(name="fish skin", shades=BLUE, base=1, **SKIN),
    # the lilac underside: the wings and belly are painted in its shadow color, the face in its light one
    dict(name="fish skin, underside", shades=LILAC, base=0, **SKIN),
    # the black rings on the back, with a bar or a dot of skin in each: pigment, so light only tints them
    dict(name="fish skin, back rings", shades=[], **SKIN),
    # the tail: a thin flat ribbon, painted pale with a white upper band and no highlight
    dict(name="fin", shades=[7, 5], base=0, finish=0.3, body=0.15),
    dict(name="seams and wrinkles", shades=[], finish=0, body=0),   # gill slits and the soft ends of the mouth line
    # black ring, white catchlight, gray inside; the lid line when shut
    dict(name="eye (line art)", shades=[15, 14, 5], finish=0.9, body=0),
]
INNER = "seams and wrinkles"
def to(name, colors): return {c: name for c in colors}
RING, EYE = "fish skin, back rings", to("eye (line art)", [15, 14, 5])
COLORS = {15: "outline", 14: "outline", **to("fish skin", BLUE + [1]), **to("fish skin, underside", LILAC), **to("fin", [7, 5])}
RULES = [
    # the tail's contour is drawn in gray and, at its root seen from behind, navy
    dict(drawings=["tail-*"], colors={4: "outline"}),
    # on the head the gray is the gill slits and the soft ends of the mouth line: lines on the one skin
    dict(drawings=["head", "head-eyes-*"], colors={14: INNER}),
    # the two eyes, in the head and in its eye pictures (the same places hold the lid lines when shut)
    dict(view="front", drawings=["head"], rect=[15, 10, 4, 4], colors=EYE),
    dict(view="front", drawings=["head"], rect=[5, 19, 4, 4], colors=EYE),
    dict(view="front", drawings=["head-eyes-*"], rect=[11, 1, 4, 4], colors=EYE),
    dict(view="front", drawings=["head-eyes-*"], rect=[1, 10, 4, 4], colors=EYE),
    # the navy line along the lower edge of the lilac underside: contour, not blue skin
    dict(view="front", drawings=["head"], rect=[0, 21, 32, 9], colors={4: "outline"}),
    dict(view="front", drawings=["head-eyes-*"], rect=[0, 12, 1, 1], colors={4: "outline"}),
    dict(view="front", drawings=["body"], rect=[0, 17, 32, 12], colors={4: "outline"}),
    dict(view="front", drawings=["hand-l"], rect=[22, 15, 3, 1], colors={4: "outline"}),
    dict(view="front", drawings=["hand-l"], rect=[8, 18, 5, 1], colors={4: "outline"}),
    dict(view="front", drawings=["arm-l"], rect=[0, 16, 32, 2], colors={4: "outline"}),
    dict(view="front", drawings=["hand-r"], rect=[23, 10, 3, 4], colors={4: "outline"}),
    dict(view="front", drawings=["arm-r"], rect=[20, 23, 2, 2], colors={4: "outline"}),
    # the ring marks seen from behind: one on each wing, two small ones behind the head; the black and the navy
    # that softens its ends
    dict(view="back", drawings=["hand-l"], rect=[11, 10, 7, 6], colors=to(RING, [15, 4])),
    dict(view="back", drawings=["hand-r"], rect=[12, 9, 7, 6], colors=to(RING, [15, 4])),
    dict(view="back", drawings=["body"], rect=[19, 3, 4, 1], colors=to(RING, [15, 4])),
    dict(view="back", drawings=["body"], rect=[18, 4, 6, 1], colors=to(RING, [15, 4])),
    dict(view="back", drawings=["body"], rect=[18, 5, 4, 1], colors=to(RING, [15, 4])),
    dict(view="back", drawings=["body"], rect=[27, 7, 7, 5], colors=to(RING, [15, 4])),
]
