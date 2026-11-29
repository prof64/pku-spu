SOURCE = "sources/black2-white2/0229-houndoom.spu"
# Houndoom: Houndour's sleek black-gray coat and orange-brown muzzle and underside, with gray-white horns, a
# collar with a small skull at the throat, rib-like ridges on the back, two bands round each ankle, white
# claws, and a thin tail ending in an arrowhead. The painted art shades all of it flat and soft: broad pale
# streaks along the horns and legs are their shape catching light, and the only small hard highlights are on
# the nose, the eye and the claws. So the coat is Short fur and the horns, collar, ridges and bands Bone, as
# on Houndour; the claws are Claw and tooth. Nothing glows: its fire comes out of the mouth when it is angry.
SHORT = dict(finish=-0.2, body=0.05)
COAT, ORANGE, PALE = [6, 5, 4], [10, 8, 7], [3, 2, 1, 13]
MATERIALS = [
    # black line and the thin black tail; the horn's edge and the mouth's corner drawn in the coat's dark
    # colors (6, 5); the mouth line of the shut muzzle seen from behind (10)
    dict(name="outline", shades=[15, 6, 5, 10], finish=0.1, body=0),
    # the coat: both views are painted in 5; head, neck and near legs of the front view in the lighter 4
    dict(name="short fur", shades=COAT, base=1, **SHORT),
    # the orange-brown muzzle and lower jaw: its dark brown contour is its darkest shade
    dict(name="short fur, muzzle", shades=ORANGE, base=1, **SHORT),
    # the same orange-brown under the chest and belly
    dict(name="short fur, belly", shades=[10, 8], base=1, **SHORT),
    # horns, collar and its skull, back ridges, ankle bands: the mid gray (3) is their contour on the lit side
    # and their darkest shade; most of them is painted in the pale gray (1), white on top
    dict(name="bone", shades=PALE, base=2, finish=0.2, body=0),
    # the black nose at the tip of the muzzle: light only tints it
    dict(name="nose", shades=[], finish=0.25, body=0.08),
    # claws (white in front, gray from behind) and the fangs of the lower jaw
    dict(name="claws and teeth", shades=PALE, base=2, finish=0.7, body=0.05),
    # inside the open mouth: a few pixels of one red
    dict(name="mouth", shades=[11], base=0, finish=0.8, body=0),
    # dark red iris, white and its gray
    dict(name="eye (line art)", shades=[9, 2, 13], finish=0.9, body=0),
]
def to(name, colors): return {c: name for c in colors}
MUZZLE, BELLY, EYE, TOOTH = "short fur, muzzle", "short fur, belly", "eye (line art)", "claws and teeth"
COLORS = {15: "outline", **to("short fur", COAT), **to(MUZZLE, ORANGE), **to("bone", PALE), 11: "mouth", 9: EYE}
RULES = [
    # the underside is drawn in the body pictures, and behind the near hind leg of the back view
    dict(drawings=["body-f1", "body-b1", "body-a", "body-b", "leg-bl"], colors=to(BELLY, [10, 8])),
    # every pale pixel of a foot is a claw; of the jaw, a fang
    dict(drawings=["foot-*"], colors=to(TOOTH, PALE)),
    dict(drawings=["jaw1*", "mouth-2"], colors=to(TOOTH, [2, 1])),
    # front: the near eye's white and its gray (the red iris, and the far eye's one red pixel, are color 9)
    dict(view="front", drawings=["head1", "head1-female"], rect=[13, 18, 2, 3], colors=to(EYE, [13, 2])),
    dict(view="front", drawings=["head1*-eyes-open"], rect=[8, 3, 2, 3], colors=to(EYE, [13, 2])),
    # the nose
    dict(view="front", drawings=["head1", "head1-female"], rect=[3, 22, 3, 2], colors={15: "nose"}),
    # back: the eye seen from behind
    dict(view="back", drawings=["head", "head-female"], rect=[26, 16, 1, 3], colors=to(EYE, [13, 2])),
    dict(view="back", drawings=["head*-eyes-open"], rect=[3, 2, 1, 3], colors=to(EYE, [13, 2])),
    # the near horn's outer edge is a line drawn in the coat's darkest color
    dict(view="back", drawings=["head", "head-female"], rect=[23, 5, 5, 9], colors={6: "outline"}),
    # the shut muzzle seen from behind: its mouth line, and the dark corner of the mouth
    dict(view="back", drawings=["mouth"], colors={5: "outline"}, interior={10: ([8, 7], "outline")}),
]
