# Hoothoot: a round body of brown plumage with a cream belly (matte Feathers), black feather markings (the rings
# and lashes round the eyes, the two clock-hand crests), a horn beak, one bare leg and foot (Dry hide), white claws.
# Colors: 15 black, 14 dark gray (the black feathers' light); 8 7 6 5 4 the browns; 3 2 the creams;
# 10 the red eyes; 12 11 9 red-brown to pink (beak, leg, the eyes' shade); 13 1 gray and white (claws).
SOURCE = "sources/black2-white2/0163-hoothoot.spu"
F = dict(finish=-0.2, body=0.05)          # Feathers
MATERIALS = [
    dict(name="outline", shades=[15, 8], finish=0.1, body=0),
    dict(name="feathers", shades=[8, 7, 6, 5, 4], base=2, **F),
    # the cream belly and the tuft under it: the browns are its contour and the lines between the tuft's feathers
    dict(name="feathers, cream", shades=[3, 2], base=0, **F),
    # black plumage: the rings and lashes round the eyes, the crests
    dict(name="feathers, mask", shades=[15, 14], base=0, **F),
    dict(name="beak", shades=[12, 11, 9], base=2, finish=0.4, body=0.05),
    dict(name="dry hide, legs", shades=[12, 11, 9], base=1, finish=0.05, body=0.03),
    dict(name="claws and teeth", shades=[13, 1], base=1, finish=0.7, body=0.05),
    dict(name="eye (line art)", shades=[15, 14, 12, 11, 10], finish=0.9, body=0),
]
def to(name, colors): return {c: name for c in colors}
CREAM, MASK, BEAK, LINE, EYE = "feathers, cream", "feathers, mask", "beak", "outline", "eye (line art)"
COLORS = {15: LINE, 14: MASK, **to("feathers", [4, 5, 6, 7, 8]), **to(CREAM, [2, 3]), 10: EYE,
          **to("dry hide, legs", [9, 11, 12]), **to("claws and teeth", [1, 13])}

FACE = ["body03-eyes-open", "body03-eyes-closed"]
def face(rect, colors):
    """A rule for a region of the face, given once for the body and for the eye drawings laid over it."""
    return [dict(view="front", drawings=["body03"], rect=rect, colors=colors),
            dict(view="front", drawings=FACE, rect=[rect[0]+1, rect[1]-5, rect[2], rect[3]], colors=colors)]

RULES = [
    # the crests: black feathers; their one-pixel black edge stays the drawn line
    dict(drawings=["*-angl03"], colors=to(MASK, [15, 14]), thin_all={15: LINE}),
    # the face: black rings and lashes, the red eyes with their darker rim
    dict(view="front", drawings=["body03"], rect=[4, 12, 22, 12], colors={**to(MASK, [15, 14]), **to(EYE, [10, 11, 12])}),
    dict(view="front", drawings=FACE, colors={**to(MASK, [15, 14]), **to(EYE, [10, 11, 12])}),
    *face([10, 17, 6, 6], to(BEAK, [9, 11, 12])),
    *face([9, 17, 2, 2], {15: EYE}),                  # pupils
    *face([17, 18, 2, 2], {15: EYE}),
    *face([12, 23, 2, 1], {15: LINE}),                # the line under the beak
    # eyes closed: the lid lines drawn across the red
    dict(view="front", drawings=["body03-eyes-closed"], rect=[9, 12, 1, 1], colors={14: EYE}),
    dict(view="front", drawings=["body03-eyes-closed"], rect=[20, 13, 1, 1], colors={15: EYE}),
    # the belly's lower edge and the tuft under it
    # the leg's softened outline where the belly's shadow falls on it
    dict(view="front", drawings=["leg03"], rect=[5, 5, 1, 1], colors={8: LINE}),
]
KEEP_TOP = ["feathers"]
