# Dunsparce: a fat land snake. Yellow scales, a teal underside (jaw, chin prongs, belly) with teal rings round
# the eyes and teal bands across the back, cream bands between them, two small white wings, a drill tail in
# the body's own yellow, and eyes that are always shut (cream lids with a line across). The painted art
# shades all of it softly: matte, as Ekans.
SOURCE = "sources/black2-white2/0206-dunsparce.spu"
YELLOW, TEAL, CREAM, WHITE = [11, 12, 13, 14], [3, 4, 6], [14, 15], [8, 9, 10]
MATERIALS = [
    # black, and the slate gray (7): the lit-side line round the banded back, round the white wings and between
    # their two lobes. Neither the cream, the teal nor the white has a step down to it
    dict(name="outline", shades=[1, 7], finish=0.1, body=0),
    # head, body and the drill tail; the brown is its contour, the ochre its shadow and the drill's grooves
    dict(name="snake scales", shades=YELLOW, base=2, finish=0.15, body=0.05),
    # the same scales in teal: lower jaw, the two chin prongs, belly, the rings round the eyes, the back's bands
    dict(name="snake scales, underside and markings", shades=TEAL, base=1, finish=0.15, body=0.05),
    # the same scales in cream: the bands between the teal ones
    dict(name="snake scales, cream bands", shades=CREAM, base=1, finish=0.15, body=0.05),
    # the two small wings: white, soft, opaque. Base is the light gray: with white as base the far wing, painted
    # a step down, went slate in a field
    dict(name="feathers", shades=WHITE, base=1, finish=-0.2, body=0.05),
    # seen from behind each wing is a white lobe over a gray one
    dict(name="feathers, seen from behind", shades=WHITE, base=0, finish=-0.2, body=0.05),
    # the shut eyelids: the same scales in cream. The far lid's right half is painted a step down; with the
    # cream as base that half went olive in a field, so the base is the step down (it is half of that lid)
    dict(name="snake scales, eyelids", shades=CREAM, base=0, finish=0.15, body=0.05),
    # the line across each shut eye (black with a gray pixel beside it)
    dict(name="eye (line art)", shades=[1, 7], finish=0.9, body=0),
]
def to(name, colors): return {c: name for c in colors}
COLORS = {1: "outline", 7: "outline", **to("snake scales", YELLOW), **to("snake scales, underside and markings", TEAL),
          15: "snake scales, cream bands", **to("feathers", WHITE)}
LID = {**to("snake scales, eyelids", CREAM), **to("eye (line art)", [1, 7])}
NEAR = {15: "snake scales, eyelids", **to("eye (line art)", [1, 7])}
RULES = [
    # front body: the pale yellow there is only the cream bands' shaded ends (the flank below is the mid yellow)
    dict(view="front", drawings=["body"], colors={14: "snake scales, cream bands"}),
    dict(view="back", drawings=["wing-*"], colors=to("feathers, seen from behind", WHITE)),
    # the near lid, then the far one with its shaded half (the head's pale yellow top stops left of the ring)
    dict(view="front", drawings=["head"], rect=[3, 6, 5, 7], colors=NEAR),
    dict(view="front", drawings=["head"], rect=[18, 6, 9, 8], colors=LID),
    dict(drawings=["head-eyes-open", "head-eyes-closed"], rect=[4, 4, 5, 7], colors=NEAR),
    dict(drawings=["head-eyes-open", "head-eyes-closed"], rect=[19, 4, 9, 8], colors=LID),
    # from behind: the edge of the far lid
    dict(view="back", drawings=["head"], rect=[25, 6, 4, 7], colors=NEAR),
]
