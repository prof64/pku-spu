# Smeargle: a dog in a short cream coat (the beret-shaped top of the head is part of it) with brown ears, eye
# ring, collar and bands at the wrists and ankles, and a tail that ends in a brush wet with its own paint
# (Gold: "A special fluid oozes from the tip of its tail."). A comrade's green paw print is on its back
# (Silver: "it has a tendency to let its comrades plant footprints on its back"). The painted art shades all
# of it flat and soft; the only highlight is in the eye. Nothing glows.
# Colors: 2 3 the cream; 4 5 6 the browns (ears and bands, and the cream's contour); 9 10 11 12 the paint's
# greens, light to dark; 7 8 the tongue; 1 13 14 the eye; 15 black.
SOURCE = "sources/black2-white2/0235-smeargle.spu"
CREAM = [3, 2]
BROWN = [6, 5, 4]
GREEN = [12, 11, 10, 9]
SF = dict(finish=-0.2, body=0.05)         # Short fur (Aipom, Meowth, Tauros)
PAINT = dict(finish=0.4, body=0.1)
MATERIALS = [
    # black. The cream coat's brown contour (6, 5, and 4 on the lit side) and its toe lines are line too: the
    # palette has no step between the cream and those browns, and as the coat's darkest shades they speckled
    # the whole front olive in daylight (the pale-coat rule in docs/materials.md; Furret's cream is done the
    # same way). On the front view's brush the dark green strokes are line as well: they are the lines between
    # its tufts, and that part rests turned on its side, so its shadow contour lies along the top, where no
    # light can give that shade back
    dict(name="outline", shades=[15, 6, 5, 4, 12, 11, 10], finish=0.1, body=0),
    # the cream coat, front view: beret, face, body, arms, feet, tail and the base of the brush, painted in
    # the pale cream (2)
    dict(name="short fur", shades=CREAM, base=1, **SF),
    # the same coat from behind, painted a step darker (3)
    dict(name="short fur, seen from behind", shades=CREAM, base=0, **SF),
    # the brown: ears, the ring around the eye, the collar, the two stripes on each wrist, the ankle bands.
    # Its dark contour is its darkest shade
    dict(name="short fur, ears and bands", shades=BROWN, base=1, **SF),
    # the green paw print on the back: paint dried on the coat, drawn in one flat green
    dict(name="short fur, paw print", shades=[11], base=0, **SF),
    # the paint on the brush: fur soaked in the fluid. The art paints it with soft streaks and no hard
    # highlight, so a satin wet look, well short of the polished Sludge row. The front paints it in the light
    # green (9), the back in the dark one (11)
    dict(name="wet paint", shades=GREEN, base=3, **PAINT),
    dict(name="wet paint, seen from behind", shades=GREEN, base=1, **PAINT),
    # the tip of the tongue: five pixels, painted flat in the art (as Seel's)
    dict(name="hide, tongue", shades=[8, 7], base=0, finish=0.25, body=0.08),
    # white, its grays, the pupil; shut, the lid's line
    dict(name="eye (line art)", shades=[15, 14, 13, 1], finish=0.9, body=0),
]
def to(name, colors): return {c: name for c in colors}
BAND, EYE, LINE = "short fur, ears and bands", "eye (line art)", "outline"
COLORS = {**to(LINE, [15, 6, 5, 4]), **to("short fur", CREAM), **to("wet paint", GREEN),
          **to("hide, tongue", [8, 7]), **to(EYE, [14, 13, 1])}
def px(view, drawing, colors, *points):
    return [dict(view=view, drawings=[drawing], rect=[x, y, 1, 1], colors=colors) for x, y in points]
B = to(BAND, BROWN)
STRIPE = {5: BAND}
RULES = [
    dict(view="back", colors={**to("short fur, seen from behind", CREAM), **to("wet paint, seen from behind", GREEN)}),
    # ears
    dict(drawings=["ear-r-a", "ear-l-a", "mimi-l", "mimi-r"], colors=B),
    # the collar
    dict(view="front", drawings=["body-a"], rect=[3, 4, 10, 8], colors=B),
    dict(view="back", drawings=["body"], rect=[7, 1, 14, 5], colors=B),
    # the head: the brown under the beret, the ring around the eye and the near ear that hangs behind it
    dict(view="front", drawings=["head-a"], rect=[7, 4, 13, 3], colors=B),
    dict(view="front", drawings=["head-a"], rect=[10, 7, 11, 1], colors=B),
    dict(view="front", drawings=["head-a"], rect=[11, 8, 11, 7], colors=B),
    dict(view="front", drawings=["head-a"], rect=[13, 15, 3, 1], colors=B),
    dict(view="front", drawings=["head-a-eyes-*"], rect=[6, 1, 10, 7], colors=B),
    # the pupil; shut, the lid's line
    dict(view="front", drawings=["head-a"], rect=[12, 10, 5, 4], colors={15: EYE}),
    dict(view="front", drawings=["head-a-eyes-open"], rect=[7, 3, 5, 4], colors={15: EYE}),
    dict(view="front", drawings=["head-a-eyes-closed"], rect=[6, 4, 7, 3], colors={15: EYE}),
    # ankle bands: from the front the whole leg under the body is the band, painted in the lighter brown
    dict(view="front", drawings=["foot-r-a"], rect=[13, 3, 5, 9], colors=B),
    dict(view="front", drawings=["foot-l-a"], rect=[2, 5, 8, 7], colors=B),
    dict(view="front", drawings=["foot-l-a"], rect=[8, 12, 2, 2], colors={4: BAND}),
    dict(view="back", drawings=["foot-l"], rect=[7, 7, 3, 3], colors=B),
    dict(view="back", drawings=["foot-r"], rect=[3, 7, 6, 3], colors=B),
    # the two stripes on each wrist (the other 5s on the arms are the cream's contour)
    *px("front", "image-7", STRIPE, (14, 8), (14, 9), (16, 8), (16, 9)),
    *px("front", "image-16", STRIPE, (22, 20), (22, 21), (24, 20), (24, 21)),
    *px("front", "image-9", STRIPE, (15, 8), (15, 9), (16, 9), (16, 10), (13, 9), (13, 10), (13, 11), (14, 11), (14, 12)),
    *px("front", "image-17", STRIPE, (16, 9), (16, 10), (17, 10), (17, 11), (14, 10), (14, 11), (14, 12), (15, 12), (15, 13)),
    *px("front", "hand-2-a", STRIPE, (13, 8), (13, 9), (15, 8), (15, 9), (23, 11), (23, 12), (24, 12), (24, 13),
        (21, 12), (21, 13), (21, 14), (22, 14), (22, 15)),
    # from behind, the band of the wrist that holds the brush
    *px("back", "hand-l", {4: BAND}, (12, 10), (12, 11), (13, 11), (14, 11), (13, 12), (14, 12)),
    # the front view's brush: its darkest green contour, the thin strokes between its tufts, and the three
    # softening pixels along that contour
    dict(view="front", drawings=["tail-fude-a", "image-16"], colors={12: LINE}, thin_all={11: LINE}),
    dict(view="front", drawings=["tail-fude-a"], rect=[6, 12, 3, 4], colors={10: LINE}),
    dict(view="front", drawings=["image-16"], rect=[5, 14, 3, 4], colors={10: LINE}),
    # the paw print
    dict(view="back", drawings=["body"], colors={11: "short fur, paw print"}),
]
