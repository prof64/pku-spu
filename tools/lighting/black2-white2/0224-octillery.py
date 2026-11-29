# Octillery: an octopus. One red skin all over (head, funnel mouth, eight arms), pale yellow suction cups and
# two yellow bumps on the head, a black hole at the tip of the mouth, half-lidded eyes inside a drawn ring.
# The painted art shades the red flat and soft, with broad soft lighter patches and no hard highlight: matte.
# Palette: 15 black; 5 4 3 the red, dark to light (5 its contour and the lines drawn on it); 10 9 8 the cups,
# dark olive contour to pale yellow; 1 white, 14 and 12 grays (the eye).
SOURCE = "sources/black2-white2/0224-octillery.spu"
RED, CUP = [5, 4, 3], [10, 9, 8]
MATERIALS = [
    dict(name="outline", shades=[15], finish=0.1, body=0),
    # head, mouth tube and arms: plain bare skin, as Tentacool's and Tentacruel's tentacles and Omanyte's body.
    # Base is the darker red (4) most of both views is painted in; the lighter red is the lit side.
    dict(name="hide", shades=RED, base=1, finish=0.25, body=0.08),
    # the suction cups and the two bumps on the head: the same skin, yellow
    dict(name="hide, suckers", shades=CUP, base=1, finish=0.25, body=0.08),
    # the black hole at the tip of the mouth: part of the mouth, only tinted by light
    dict(name="mouth, dark inside", shades=[], finish=0.8, body=0),
    # the ring drawn round each eye, the shut eye's line: lines on the one skin, not creases
    dict(name="seams and wrinkles", shades=[], finish=0, body=0),
    dict(name="eye (line art)", shades=[15, 14, 12, 1], finish=0.9, body=0),
]
INNER = "seams and wrinkles"
def to(name, colors): return {c: name for c in colors}
COLORS = {15: "outline", **to("hide", RED), **to("hide, suckers", CUP), **to("eye (line art)", [14, 12, 1])}
EYE = to("eye (line art)", [15, 14, 12, 1])
RULES = [
    dict(drawings=["*"], interior={15: (RED, INNER)}),
    dict(view="front", drawings=["mouth"], rect=[5, 8, 3, 2], colors={15: "mouth, dark inside"}),
    # the eye drawings: every black line is the ring or the lid's line, except the eye itself
    dict(drawings=["*-eyes-*"], colors={15: INNER}),
    dict(view="front", drawings=["*-eyes-open"], rect=[2, 4, 7, 6], colors=EYE),
    dict(view="back", drawings=["*-eyes-open"], rect=[5, 6, 4, 7], colors=EYE),
    # the eye is drawn on the front head itself too (under the eye drawing)
    dict(view="front", drawings=["head", "head-female"], rect=[13, 16, 7, 6], colors=EYE),
]
