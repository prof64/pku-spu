# Ursaring: a brown coat the painted art shades flat and soft, with a ragged fringe on each shoulder. Rows
# follow Snorlax: the big body's coat is fur (Fur for large areas, -0.1: at the short coat's -0.2 the broad
# back turned grainy in the cave), the smooth-edged head a short coat like Teddiursa's. The yellow ring on
# the belly, the yellow muzzle and the yellow ear insides are the same coat in another color, each its own
# row. Long white claws, fangs when the mouth opens. Nothing glows.
# Palette: 15 black; 6 5 4 3 the coat (6 its contour); 9 8 7 yellow; 10 11 the open mouth; 14 13 12 1 claws,
# fangs and the eyes.
SOURCE = "sources/black2-white2/0217-ursaring.spu"
SHORT = dict(finish=-0.2, body=0.05)
LONG = dict(finish=-0.1, body=0.05)
BROWN = [6, 5, 4, 3]
MATERIALS = [
    # black line; and drawn in the coat's dark browns: the brows and the furrow between them, the lid of the
    # shut eye, the nose, the mouth line, the muzzle's contour, and the lines between the tufts of the fringes
    dict(name="outline", shades=[15, 6, 5], finish=0.1, body=0),
    # body, arms, legs, tail and the shoulder fringes. The front view is painted in 4, with 3 on the lit
    # chest and 5 in shade
    dict(name="fur", shades=BROWN, base=2, **LONG),
    # the back view is painted almost wholly in 5, a step darker
    dict(name="fur, seen from behind", shades=[6, 5, 4], base=1, **LONG),
    # the ring on the belly
    dict(name="fur, belly ring", shades=[9, 8, 7], base=1, **LONG),
    # the head and ears
    dict(name="short fur, head", shades=BROWN, base=2, **SHORT),
    dict(name="short fur, head, seen from behind", shades=[6, 5, 4], base=1, **SHORT),
    # the muzzle: mostly the dark yellow, lighter along the top
    dict(name="short fur, muzzle", shades=[9, 8], base=0, **SHORT),
    # inside the ears: three pale yellow pixels each, with the muzzle's yellow as their shade
    dict(name="short fur, ear insides", shades=[8, 7], base=1, **SHORT),
    # claws, their gray contour on the lit side, and the four fangs of the open mouth
    dict(name="claws and teeth", shades=[14, 13, 12, 1], base=3, finish=0.7, body=0.05),
    # the open mouth: dark red, with the tongue
    dict(name="mouth", shades=[10, 11], base=0, finish=0.8, body=0),
    # white, gray and pupil; the left eye is drawn in the muzzle's drawings, in shade
    dict(name="eye (line art)", shades=[15, 14, 13, 12, 1], finish=0.9, body=0),
]
# the lightest brown is the lit chest and forehead: a shade, not a glint
KEEP_TOP = ["fur", "short fur, head"]
def to(name, colors): return {c: name for c in colors}
HEAD, HEAD_B = "short fur, head", "short fur, head, seen from behind"
MUZZLE, EAR, EYE = "short fur, muzzle", "short fur, ear insides", "eye (line art)"
COLORS = {15: "outline", **to("fur", BROWN), **to("fur, belly ring", [9, 8, 7]),
          **to("claws and teeth", [14, 13, 12, 1]), **to("mouth", [10, 11])}
RULES = [
    dict(view="back", colors=to("fur, seen from behind", BROWN)),
    # the dark lines between the tufts of the shoulder fringes are creases
    dict(drawings=["fur-*"], thin_all={6: "outline"}),
    # the head: ear insides, and the furrow between the brows
    dict(view="front", drawings=["head", "head-female", "mouth*", "head*-eyes-*"], colors=to(HEAD, BROWN)),
    dict(view="front", drawings=["head", "head-female"], colors={7: EAR}),
    dict(view="front", drawings=["head", "head-female"], rect=[11, 10, 3, 3], colors={5: "outline"}),
    # from behind, with the muzzle showing past the cheek
    dict(view="back", drawings=["head"], colors={**to(HEAD_B, BROWN), **to(MUZZLE, [9, 8])}),
    # the muzzle: its contour, the nose and the mouth line are drawn in the dark browns
    dict(drawings=["mouth*"], colors={**to(MUZZLE, [9, 8]), 5: "outline", 6: "outline"}),
    # the left eye, at the muzzle's top corner
    dict(drawings=["mouth*"], rect=[3, 1, 4, 3], colors=to(EYE, [15, 13, 14])),
    # the right eye, with its brow and the line under it; shut, it is a drawn line
    dict(drawings=["head*-eyes-*"], colors={5: "outline", 6: "outline", **to(EYE, [12, 15, 1])}),
]
