# Celebi: a small pale green fairy with a pointed, bulb-shaped head, two long feelers with blue tips, big
# black-ringed blue eyes and two small clear wings. No Pokédex entry says what its body is made of (they are
# about time travel and forests), and the painted art shades all of it flat and soft with no highlight: plain
# bare skin (Hide, as Chikorita's), matte.
# Colors: f black; 7 6 the dark greens (contours, the green parts); 5 the bright green of the head's tip, the
# lower body and the legs; 4 olive, 3 pale green, 2 cream, 1 white: the skin, dark to light; c b a 9 the blues
# (feeler tips, wings, irises); 8 the wings' and eyes' white; e the slate glints on the eyes' black rings.
SOURCE = "sources/black2-white2/0251-celebi.spu"
HIDE = dict(finish=0.25, body=0.08)      # plain bare skin
MATERIALS = [
    # black line. The dark green contour of the pale skin (7, 6: round the head, the arms, the feelers' stems,
    # the two ridge lines on the head) is drawn line too: cream and olive have no step down to it, and as the
    # skin's darkest shades it turned the shaded cheek dark green in the field and the whole back of the head
    # a darker, greener color than the art
    dict(name="outline", shades=[15, 7, 6], finish=0.1, body=0),
    # head, feelers, arms, chest. The front is painted in the cream (2), the back in the olive (4), and no one
    # base serves both, so each view has its own row with its own main shade as base
    dict(name="hide", shades=[4, 3, 2], base=2, **HIDE),
    dict(name="hide, seen from behind", shades=[4, 3, 2], base=0, **HIDE),
    # the white patch on the brow and cheek (front view): the same skin at its most lit, as its own row so
    # it darkens with the head (as Chikorita's brow)
    dict(name="hide, highlight", shades=[4, 2, 1], base=2, **HIDE),
    # the green of the head's tip (from behind, the whole crown, dithered into the olive), the lower body and
    # the legs: color in the same skin, its dark greens its own shades. The front paints it in 5, the back
    # in 7; 6 is between
    dict(name="hide, green parts", shades=[7, 6, 5], base=1, **HIDE),
    # the blue ends of the two feelers: color in the same skin
    dict(name="hide, feeler tips", shades=[12, 11, 10, 9], base=2, **HIDE),
    # the two small clear wings: white and pale blue with a blue rim, the rim their darkest shade (Insect
    # wing, as Beedrill's and Yanma's)
    dict(name="insect wing", shades=[12, 11, 9, 8], base=2, finish=0.4, body=0.3),
    # the whole eye: the black ring with its slate glints, the blue iris, the white
    dict(name="eye (line art)", shades=[15, 14, 12, 11, 10, 8], finish=0.9, body=0),
]
def to(name, colors): return {c: name for c in colors}
BACK, LIT, GREEN, TIPS, WING, EYE = ("hide, seen from behind", "hide, highlight", "hide, green parts",
                                     "hide, feeler tips", "insect wing", "eye (line art)")
COLORS = {
    "front": {**to("outline", [15, 7, 6]), **to("hide", [4, 3, 2]), 1: LIT, 5: GREEN, **to(TIPS, [12, 11, 10, 9]), **to(EYE, [8, 14])},
    "back": {15: "outline", **to(BACK, [4, 3, 2]), **to(GREEN, [7, 6, 5]), **to(TIPS, [12, 11, 10, 9]), **to(EYE, [8, 14])},
}
EYES = to(EYE, [15, 14, 12, 11, 10, 8])
RULES = [
    # front: the head's green tip (below it the same dark greens are the head's contour and its ridge lines)
    dict(view="front", drawings=["head01"], rect=[20, 2, 9, 9], colors=to(GREEN, [7, 6])),
    dict(view="front", drawings=["head01"], rect=[21, 11, 8, 2], colors=to(GREEN, [7, 6])),
    # back: the dark greens are the crown, except round the feelers' stems, the olive part and the arms
    dict(view="back", drawings=["head01"], rect=[16, 9, 16, 10], colors=to("outline", [7, 6])),
    dict(view="back", drawings=["head01"], rect=[0, 19, 32, 11], colors=to("outline", [7, 6])),
    dict(view="back", drawings=["*-arm01"], colors=to("outline", [7, 6])),
    # eyes: drawn on the head and again on the eye drawings
    dict(view="front", drawings=["head01"], rect=[17, 19, 8, 8], colors=EYES),
    dict(view="back", drawings=["head01"], rect=[19, 19, 4, 7], colors=EYES),
    dict(drawings=["head01-eyes-*"], colors=EYES),
    # lower body and legs are green; the neck and chest are the pale skin
    dict(drawings=["body01*", "*-leg01*"], colors=to(GREEN, [7, 6])),
    dict(view="front", drawings=["body01"], rect=[5, 5, 2, 2], colors={6: "outline"}),
    dict(view="back", drawings=["body01"], rect=[0, 4, 16, 3], colors={6: "outline"}),
    dict(drawings=["parts*"], colors=to(WING, [12, 11, 9, 8])),
]
# the pale patch behind the brow (back view) is few pixels: left out of its row it would stay pale on a head
# gone dark
KEEP_TOP = [BACK]
