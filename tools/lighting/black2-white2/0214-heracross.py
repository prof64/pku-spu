SOURCE = "sources/black2-white2/0214-heracross.spu"
# Heracross: one hard blue beetle shell all over (horn, antennae, head, body, wing cases, limbs), white claws,
# yellow eyes. "It is completely clad in a steel-hard shell" (Emerald). The painted art gives the horn, head,
# belly plate and limbs soft broad lighter patches and no hard highlight: the standard insect shell, as Pinsir.
SHELL = [5, 4, 3, 2]
CLAW = [14, 13, 12, 1]
EYE = "eye (line art)"
MATERIALS = [
    dict(name="outline", shades=[15, 5], finish=0.1, body=0),
    # the dark blue contour is the shell's darkest shade; base is the mid-dark blue (4) most of both views
    # together is painted in (the front is mostly a step lighter, the back almost all this one)
    dict(name="insect shell", shades=SHELL, base=1, finish=0.45, body=0),
    # the claws of the hands and feet: white, gray shade and contour
    dict(name="claws and teeth", shades=CLAW, base=3, finish=0.7, body=0.05),
    # yellow, its amber ring, the black pupil and its catchlight
    dict(name=EYE, shades=[15, 14, 10, 9, 7, 1], finish=0.9, body=0),
]
def to(name, colors): return {c: name for c in colors}
COLORS = {15: "outline", **to("insect shell", SHELL), **to("claws and teeth", CLAW), **to(EYE, [10, 9, 7])}
HEADS = ["head", "head-female"]
RULES = [
    # the belly plate, the wing cases over the back, the thorax, the horn's prongs and the joints of the limbs
    # overlap: the dark lines between them are creases (as on Pinsir); the same color along the outside stays
    # the shell's darkest shade. The brow and mouth lines are lines too
    dict(interior={5: ([4, 3, 2], "outline")}),
    # eyes: the catchlight and the gray pixel under the pupil; the pupil
    dict(view="front", drawings=HEADS + ["head*-eyes-open"], colors=to(EYE, [1, 14])),
    dict(view="front", drawings=HEADS, rect=[17, 28, 2, 3], colors={15: EYE}),
    dict(view="front", drawings=["head*-eyes-open"], rect=[11, 2, 2, 3], colors={15: EYE}),
]
# the pale blue is the broad lit top of the horn's prongs, the belly plate and the limbs (about 2% of the
# shell): left out of the row it would stay pale on a body gone dark with the sun behind (as Pinsir, Scyther)
KEEP_TOP = ["insect shell"]
