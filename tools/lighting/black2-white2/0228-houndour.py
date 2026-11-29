SOURCE = "sources/black2-white2/0228-houndour.spu"
# Houndour: a sleek black-gray coat with an orange-brown muzzle and underside, and pale bone-like plates: the
# skull-shaped plate on the forehead, three rib-like ridges on the back and a band round each ankle. The painted
# art shades every part flat and soft (the only highlights are on the nose and in the eye), so all of it is
# matte: the coat is Short fur (as on Umbreon and Growlithe), the plates Bone (as on Cubone). Nothing glows:
# its fire comes out of the mouth only when it attacks.
SHORT = dict(finish=-0.2, body=0.05)
COAT, ORANGE = [4, 3, 2], [9, 8, 7, 6]
MATERIALS = [
    # black line; the near-black softening of the line round the eye (14); the mouth line, drawn on the muzzle
    # in the coat's darkest color (4); the gray line of the shut eye (13)
    dict(name="outline", shades=[15, 4, 14, 13], finish=0.1, body=0),
    # the coat: the back view, the head and the far legs are painted in 3, the lit flank and near legs in 2
    dict(name="short fur", shades=COAT, base=1, **SHORT),
    # the orange-brown muzzle: its dark brown contour is its darkest shade. The front paints its side in 8 and
    # its top in 6, the back in 7 and 6
    dict(name="short fur, muzzle", shades=ORANGE, base=1, **SHORT),
    # the same orange-brown under the chest and belly
    dict(name="short fur, belly", shades=[9, 8, 7], base=1, **SHORT),
    # skull plate, back ridges, ankle bands: white and its one gray, painted flat. Their contour is black, or
    # on the lit side the coat's light gray, which stays with the coat
    dict(name="bone", shades=[13, 1], base=0, finish=0.2, body=0),
    # the nose, drawn in the coat's dark grays: light only tints it
    dict(name="nose", shades=[], finish=0.25, body=0.08),
    # the one fang; the plates' gray is its shade
    dict(name="claws and teeth", shades=[13, 1], base=1, finish=0.7, body=0.05),
    # inside the open mouth of the bark drawing: five pixels of one dark red
    dict(name="mouth", shades=[11], base=0, finish=0.8, body=0),
    dict(name="eye (line art)", shades=[15, 13, 1], finish=0.9, body=0),
]
def to(name, colors): return {c: name for c in colors}
MUZZLE, BELLY, EYE, TOOTH = "short fur, muzzle", "short fur, belly", "eye (line art)", "claws and teeth"
COLORS = {15: "outline", 14: "outline", **to("short fur", COAT), **to(MUZZLE, ORANGE), **to("bone", [13, 1]), 11: "mouth"}
FRONT_HEADS, BACK_HEADS = ["head-a", "head-a-2", "head-a-3"], ["atama1", "atama1-2"]
RULES = [
    # the underside is drawn in the body pictures
    dict(drawings=["body-a", "body"], colors=to(BELLY, [9, 8, 7])),
    # front: the eye under the brow of the skull plate (white, black pupil and lid), on the head and on the
    # strip that lies over it
    dict(view="front", drawings=FRONT_HEADS, rect=[12, 10, 4, 3], colors={15: EYE, 1: EYE}),
    dict(view="front", drawings=["head-a*-eyes-open"], rect=[8, 6, 4, 3], colors={15: EYE, 1: EYE}),
    # the shut eye is a gray line on the black coat
    dict(view="front", drawings=["head-a*-eyes-closed"], rect=[8, 6, 4, 3], colors={13: "outline"}),
    # the nose at the tip of the muzzle (one row higher on the barking head)
    dict(view="front", drawings=["head-a", "head-a-2"], rect=[4, 13, 3, 2], colors=to("nose", [3, 4])),
    dict(view="front", drawings=["head-a-3"], rect=[4, 12, 3, 2], colors=to("nose", [3, 4])),
    # the mouth line across the muzzle, and the fang over it
    dict(view="front", drawings=FRONT_HEADS, rect=[8, 15, 5, 3], colors={4: "outline", 1: TOOTH}),
    # back: the eye seen from behind (white and its gray), beside the edge of the skull plate
    dict(view="back", drawings=BACK_HEADS, rect=[16, 10, 2, 2], colors={1: EYE, 13: EYE}),
    dict(view="back", drawings=["atama1*-eyes-open"], rect=[3, 3, 2, 2], colors={1: EYE, 13: EYE}),
    # the nose tip, and the fang of the barking head
    dict(view="back", drawings=["atama1"], rect=[20, 11, 1, 1], colors={3: "nose"}),
    dict(view="back", drawings=["atama1-2"], rect=[20, 10, 1, 1], colors={3: "nose"}),
    dict(view="back", drawings=["atama1-2"], rect=[19, 15, 1, 1], colors={1: TOOTH}),
]
