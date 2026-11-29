SOURCE = "sources/black2-white2/0204-pineco.spu"
# Pineco: a pinecone-shaped shell of tree bark glued on in layers ("It likes to make its shell thicker by
# adding layers of tree bark", Gold), and two red eyes under the brow scales. Nothing else is drawn.
# Palette: 6 7 the blues of the scales' undersides and of everything in shade, 8 9 10 the teal of their
# lit faces; 11 12 13 15 the eyes (pale gray, red, dark red, white); 1 black.
BARK = [6, 7, 8, 9, 10]
FRONT, BACK, EYE = "bark", "bark, seen from behind", "eye (line art)"
MATERIALS = [
    # black: the outline, and the lines between scales that overlap (each scale is shaped on its own)
    dict(name="outline", shades=[1], finish=0.1, body=0),
    # every scale and the cone under them. Bark, as Exeggutor's trunk: it is the whole body here, and at
    # Bark's -0.45 a whole body went grainy under a lamp; -0.1 keeps it dry and smooth, as the art paints
    # it (flat teal faces, flat blue undersides, no highlight anywhere). Base is the teal (8) the front's
    # lit faces are painted in.
    dict(name=FRONT, shades=BARK, base=2, finish=-0.1, body=0.05),
    # the back is painted a step darker, almost all in the blue (7): with the front's teal as base it went
    # navy in a field. Same bark, same dials, its own view's main shade as base.
    dict(name=BACK, shades=BARK, base=1, finish=-0.1, body=0.05),
    # white, its pale gray edge, the red iris and its dark rim, the black pupil
    dict(name=EYE, shades=[1, 13, 12, 11, 15], finish=0.9, body=0),
]
def to(name, colors): return {c: name for c in colors}
COLORS = {1: "outline", **to(FRONT, BARK), **to(EYE, [11, 12, 13, 15])}
RULES = [
    dict(view="back", colors=to(BACK, BARK)),
    # the pupils: black inside the red (every other black in the face is a line between scales)
    dict(drawings=["head-a-eyes-open"], rect=[12, 7, 1, 2], colors={1: EYE}),
    dict(drawings=["head-a-eyes-open"], rect=[19, 7, 2, 2], colors={1: EYE}),
]
# The palest teal (10) is the light along the scales' top edges and the brow ridge: a real shade of the
# bark. Left out of the rows, it stayed a pale V on a face gone dark with the sun behind it.
KEEP_TOP = [FRONT, BACK]
