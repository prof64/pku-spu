SOURCE = "sources/black2-white2/0152-chikorita.spu"
# Chikorita: a small pale green animal with one big leaf on its head and a ring of small buds round its neck.
# The painted art shades all of it flat and soft (one faint paler spot on the brow), so every surface is matte.
# Colors: 1 black; 6 5 4 3 the body's greens, dark to light, 2 the pale patch on the brow; a b c the bright
# greens (the leaf, and the buds on the body), d the leaf's dark edge; 7 8 white and gray (toenails, eye whites);
# 9 a dark purple (eye rims and pupils, the mouth line); e f pink and red (irises, the open mouth).
HIDE = dict(finish=0.25, body=0.08)      # plain bare skin
MATERIALS = [
    # black; the dark purple where it draws the mouth line and the shut eyes; one stray gray pixel
    dict(name="outline", shades=[1, 9, 8], finish=0.1, body=0),
    # head, body, legs, tail: the olive contour colors are its darkest shades. The front is painted in 3, the
    # back a step darker in 4; counted where it shows, both views together, 4 is the most used (480 to 443)
    dict(name="hide", shades=[6, 5, 4, 3], base=2, **HIDE),
    # the pale patch on the brow (front view): the same skin at its most lit. Its color is rare, so in the
    # hide's row the tool would leave it out and it would stay pale on a body gone dark; as its own row it
    # darkens with the head (as Oddish's brow)
    dict(name="hide, highlight", shades=[4, 3, 2], base=2, **HIDE),
    # the leaf on the head and its stalk
    dict(name="leaves", shades=[13, 12, 11, 10], base=2, finish=0.15, body=0.35),
    # the small buds round the neck: each is four pixels, bright on top, dark underneath
    dict(name="buds", shades=[6, 12, 11, 10], base=2, finish=0.1, body=0.25),
    dict(name="claws and teeth", shades=[8, 7], base=0, finish=0.7, body=0.05),
    dict(name="mouth", shades=[15, 14], base=0, finish=0.8, body=0),
    dict(name="seams and wrinkles", shades=[], finish=0, body=0),   # the leaf's midrib: tinted, never a crease
    dict(name="eye (line art)", shades=[9, 15, 14, 8, 7], finish=0.9, body=0),
]
INNER = "seams and wrinkles"
def to(name, colors): return {c: name for c in colors}
COLORS = {1: "outline", 9: "outline", **to("hide", [6, 5, 4, 3]), 2: "hide, highlight",
          **to("buds", [12, 11, 10]), 13: "leaves", **to("claws and teeth", [8, 7]), **to("mouth", [15, 14])}
EYE = to("eye (line art)", [9, 15, 14, 8, 7])
LEAF = ["leaf-a", "tume2-2"]
def bud(view, drawing, x, y):      # the dark pixel under a bud is the bud's, not the body's contour
    return dict(view=view, drawings=[drawing], rect=[x, y, 2, 2], colors={6: "buds"})
RULES = [
    dict(drawings=LEAF, colors=to("leaves", [13, 12, 11, 10])),
    # the midrib, drawn in the dark greens inside the leaf (the same greens along its edge are its shades)
    dict(drawings=LEAF, interior={13: ([10, 11, 12], INNER), 12: ([10, 11], INNER)}),
    # the foot of the leaf's stalk, drawn on the head
    dict(view="front", drawings=["head-a"], colors={12: "leaves"}),
    # eyes: drawn on the head and again on the eye drawings
    dict(view="front", drawings=["head-a"], rect=[0, 10, 24, 7], colors=EYE),
    dict(drawings=["head-a-eyes-open", "ha-eyes-open"], colors=EYE),
    dict(view="back", drawings=["ha"], colors=EYE),
    # a stray gray pixel on the edge of the second body drawing
    dict(view="front", drawings=["body-a-2"], colors={8: "outline"}),
    *[bud("front", "body-a", x, y) for x, y in [(19, 8), (16, 11), (12, 13), (7, 14), (4, 13)]],
    *[bud("front", "body-a-2", x, y) for x, y in [(19, 12), (16, 15), (12, 17), (7, 18), (4, 17)]],
    *[bud("back", "foot2", x, y) for x, y in [(13, 3), (17, 3), (21, 4), (25, 6), (28, 8)]],
]
