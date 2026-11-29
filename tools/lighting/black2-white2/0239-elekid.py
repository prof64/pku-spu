# Elekid: a yellow coat with black stripes and a black bolt on the belly (Short fur, as Electabuzz), black legs,
# white claws on the fists, two plug-prong horns in the coat's own yellow.
# "Spinning its arms around to generate electricity makes the area between its horns shine light blue"
# (Black 2/White 2): only while it charges, so nothing glows at rest. No entry gives it Electabuzz's glowing body.
SOURCE = "sources/black2-white2/0239-elekid.spu"
SHORT = dict(finish=-0.2, body=0.05)
MATERIALS = [
    # black line; the brown mouth line and the rims of the holes in the horns
    dict(name="outline", shades=[15, 6], finish=0.1, body=0),
    # the yellow coat: its brown contour is its darkest shade. The front is painted in the bright yellow (3), the back
    # in the dark gold (4). With one row and the gold between them (2) as base the front went a dull gold under the
    # lamp, so each view has its own row with its own main shade as base
    dict(name="short fur", shades=[5, 4, 2, 3], base=2, **SHORT),
    dict(name="short fur, seen from behind", shades=[5, 4, 2, 3], base=1, **SHORT),
    # the black stripes, the bolt on the belly and the legs: near-black, black in shade, gray where lit
    dict(name="short fur, stripes", shades=[15, 14, 13], base=1, **SHORT),
    # the white claws on the fists with their gray shades and dark-gray edge
    dict(name="claws and teeth", shades=[13, 12, 11, 1], base=3, finish=0.7, body=0.05),
    dict(name="eye (line art)", shades=[15, 1, 5], finish=0.9, body=0),
]
KEEP_TOP = ["short fur", "short fur, seen from behind", "short fur, stripes"]
def to(name, colors): return {c: name for c in colors}
STRIPES = "short fur, stripes"
COLORS = {15: "outline", 6: "outline", **to("short fur", [5, 4, 2, 3]), **to(STRIPES, [14, 13]), **to("claws and teeth", [12, 11, 1])}
EYE = to("eye (line art)", [15, 1, 5])
CLAW = {13: "claws and teeth"}
RULES = [
    dict(view="back", colors=to("short fur, seen from behind", [6, 5, 4, 2, 3])),
    # the legs are drawn in the line's own black: broad black is the leg, a one-pixel stroke is line
    dict(drawings=["*-leg01"], colors={15: STRIPES}, thin_all={15: "outline"}),
    # the claws' dark-gray edge (the same gray is the stripes' lit side further down the arm)
    dict(view="front", drawings=["r-arm01"], rect=[5, 2, 10, 7], colors=CLAW),
    dict(view="front", drawings=["l-arm01"], rect=[9, 3, 11, 7], colors=CLAW),
    dict(view="back", drawings=["r-arm01"], rect=[12, 4, 10, 4], colors=CLAW),
    dict(view="back", drawings=["l-arm01"], rect=[7, 4, 9, 4], colors=CLAW),
    # the eyes: white, pupil and the dark brow line
    dict(view="front", drawings=["head01"], rect=[8, 19, 4, 3], colors=EYE),
    dict(view="front", drawings=["head01"], rect=[15, 19, 5, 4], colors=EYE),
    dict(drawings=["head01-eyes-open"], rect=[2, 2, 4, 3], colors=EYE),
    dict(drawings=["head01-eyes-open"], rect=[9, 2, 5, 4], colors=EYE),
    # the mouth line
    dict(view="front", drawings=["head01"], rect=[9, 23, 9, 3], colors={6: "outline"}),
    # the holes in the horns: their brown rims
    dict(view="front", drawings=["head01"], rect=[12, 6, 1, 4], colors={6: "outline"}),
    dict(view="front", drawings=["head01"], rect=[20, 6, 1, 4], colors={6: "outline"}),
    dict(view="back", drawings=["head01"], rect=[11, 6, 1, 4], colors={6: "outline"}),
    dict(view="back", drawings=["head01"], rect=[19, 6, 1, 4], colors={6: "outline"}),
]
