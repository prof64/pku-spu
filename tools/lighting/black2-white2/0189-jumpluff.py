SOURCE = "sources/black2-white2/0189-jumpluff.spu"
# Jumpluff is a plant all over: a round blue body, three big balls of cotton and two small leaves. The
# official art paints the body flat and soft (a broad paler area up left, no highlight) and the cotton flat
# cream with a tan shadow and stray fibers, so everything is matte. The only hard highlights are the eyes'.
# Colors: 1 black; 2 3 4 5 the blues; 6 7 8 9 10 11 the cotton's brown to cream (11 also the eyes' catchlight);
# 12 13 red (eyes, mouth); 14 15 the greens.
BODY = dict(finish=0.1, body=0.15)      # Plant body
MATERIALS = [
    # black; and the body's darkest blue where it draws the mouth's upper lip and two bits of a leaf's edge
    dict(name="outline", shades=[1, 2], finish=0.1, body=0),
    # the round blue body, arms, feet and tail
    dict(name="plant body", shades=[2, 3, 4, 5], base=2, **BODY),
    # the three balls of cotton ("cotton-puff spores"). The brown and tan dotted along their edge, and the loose
    # fibers around them, are the cotton's darkest shades. Fluff's standard finish (-1) is for tufts: on balls this
    # big it broke into khaki speckle under a lamp and lost their roundness; -0.1 keeps them soft and round
    dict(name="fluff", shades=[6, 7, 8, 9, 10, 11], base=4, finish=-0.1, body=0.2),
    # the two small leaves under the top ball
    dict(name="leaf", shades=[14, 15], base=1, finish=0.15, body=0.35),
    dict(name="mouth", shades=[12, 13], base=0, finish=0.8, body=0),
    dict(name="seams and wrinkles", shades=[], finish=0, body=0),   # the soft blue rim of the mouth and of a shut lid
    # red eyes, their white catchlight and the darker blue ring drawn around each
    dict(name="eye (line art)", shades=[3, 11, 12, 13], finish=0.9, body=0),
]
INNER = "seams and wrinkles"
def to(name, colors): return {c: name for c in colors}
COLORS = {1: "outline", **to("plant body", [2, 3, 4, 5]), **to("fluff", [6, 7, 8, 9, 10, 11]),
          **to("leaf", [14, 15])}
EYE = to("eye (line art)", [3, 11, 12, 13])
RULES = [
    # the eyes, drawn on the head and again on the eye drawing (which sits 4 right, 7 down of the head's corner)
    dict(view="front", drawings=["head01"], rect=[6, 8, 4, 4], colors=EYE),
    dict(view="front", drawings=["head01"], rect=[15, 10, 4, 4], colors=EYE),
    dict(drawings=["head01-eyes-open"], rect=[2, 1, 4, 4], colors=EYE),
    dict(drawings=["head01-eyes-open"], rect=[11, 3, 4, 4], colors=EYE),
    # shut, the eyes are black lines; the blue pixel where one fades out
    dict(drawings=["head01-eyes-closed"], rect=[11, 5, 1, 1], colors={3: INNER}),
    # the open mouth: its upper lip is a drawn line, the red is the inside, the blue around it its soft rim
    dict(view="front", drawings=["head01"], rect=[9, 12, 5, 4], colors={2: "outline", 3: INNER, **to("mouth", [12, 13])}),
    # the leaves' dark edge is drawn in the body's darkest blue in two places (back view)
    dict(drawings=["parts02"], colors={2: "outline"}),
]
