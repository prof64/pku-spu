# Noctowl: soft brown plumage (matte Feathers) with dark triangles on the chest, darker wings and tail, a cream
# crest whose point runs down between the eyes into pale rings round them, a horn beak, bare legs and feet
# (Dry hide), white claws.
# Colors: 15 black; 10 9 the darkest browns (contours, feather lines, the chest marks); 6 5 4 the body's browns;
# 8 7 the wings' browns (and the crest's contour); 3 2 the crest's creams; 11 the red of the eyes;
# 14 13 1 gray to white (claws; 13 1 also the eyes' white).
SOURCE = "sources/black2-white2/0164-noctowl.spu"
F = dict(finish=-0.2, body=0.05)          # Feathers
MATERIALS = [
    dict(name="outline", shades=[15, 10, 9, 8, 7], finish=0.1, body=0),
    dict(name="feathers", shades=[10, 9, 6, 5, 4], base=3, **F),
    dict(name="feathers, wings", shades=[10, 9, 8, 7], base=2, **F),
    # crest, the band and point between the eyes, the rings round them; its brown contour is line
    dict(name="feathers, cream", shades=[3, 2], base=0, **F),
    dict(name="feathers, chest marks", shades=[10, 9, 6], base=0, **F),
    dict(name="beak", shades=[8, 3], base=1, finish=0.4, body=0.05),
    dict(name="dry hide, legs", shades=[10, 6, 5, 4], base=2, finish=0.05, body=0.03),
    dict(name="claws and teeth", shades=[14, 13, 1], base=2, finish=0.7, body=0.05),
    dict(name="eye (line art)", shades=[15, 10, 9, 8, 11, 5, 4, 13, 3, 1], finish=0.9, body=0),
]
def to(name, colors): return {c: name for c in colors}
WINGS, CREAM, MARKS_, BEAK, LEGS, LINE, EYE = ("feathers, wings", "feathers, cream", "feathers, chest marks", "beak",
                                               "dry hide, legs", "outline", "eye (line art)")
COLORS = {15: LINE, **to("feathers", [4, 5, 6, 9, 10]), **to(WINGS, [7, 8]), **to(CREAM, [2, 3]),
          **to("claws and teeth", [1, 13, 14]), 11: EYE}

def face(rect, colors, looks=("head", "open", "closed")):
    """A rule for a region of the face, in the eye drawings' own pixels; the head has the same face 8 right, 24 down."""
    out = []
    if "head" in looks:
        out.append(dict(view="front", drawings=["head"], rect=[rect[0]+8, rect[1]+24, rect[2], rect[3]], colors=colors))
    for look in ("open", "closed"):
        if look in looks: out.append(dict(view="front", drawings=["head-eyes-" + look], rect=rect, colors=colors))
    return out

EYE_PARTS = to(EYE, [15, 10, 9, 8, 1, 13, 11])
RULES = [
    # wings and tail are layers of feathers: the lines between them are creases
    dict(drawings=["wing-*", "hane-*", "o"], colors=to(WINGS, [9, 10]), thin_all={10: LINE, 9: LINE}),
    # head: the crest's brown contour and the brow lines over the eyes are line
    dict(drawings=["head", "head-eyes-*", "atama"], colors=to(LINE, [7, 8])),
    # the line round the beak, and the knot of the brows above it
    *face([7, 3, 6, 6], {10: LINE}),
    *face([8, 2, 4, 1], {10: LINE}),
    # eyes: ring, white, red, the pale fleck, the shadowed corners; closed, the lids and their lash line
    *face([3, 1, 6, 5], EYE_PARTS),
    *face([11, 1, 8, 5], EYE_PARTS),
    *face([6, 2, 1, 1], {3: EYE}, looks=("head", "open")),
    *face([13, 2, 1, 1], {3: EYE}, looks=("head", "open")),
    *face([3, 2, 6, 3], to(EYE, [4, 5])),
    *face([11, 2, 8, 3], to(EYE, [4, 5])),
    # beak: painted in the crest's cream with a brown shade
    *face([8, 3, 4, 5], to(BEAK, [3, 8])),
    # chest: two rows of dark triangles, with their softened edges
    dict(view="front", drawings=["body"], rect=[3, 11, 16, 8], colors=to(MARKS_, [10, 9, 6])),
    dict(view="front", drawings=["body"], rect=[5, 20, 14, 7], colors=to(MARKS_, [10, 9, 6])),
    # legs and feet: bare skin
    dict(drawings=["foot", "asi"], colors=to(LEGS, [4, 5, 6, 10])),
]
KEEP_TOP = ["feathers, wings"]
