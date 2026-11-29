# Furret: a cream coat banded in brown, which the painted art shades flat and soft with no highlight anywhere
# but the eyes. The entries are about its build ("very slim build ... can slickly squirm through narrow
# spaces", Ruby; "There is no telling where its tail begins", FireRed), not its surface, so every part is set
# from the art: one sleek coat, Short fur, matte, as on Rattata and Pikachu, with the brown in its own row.
# The tail is as smooth-sided as the body and ragged only at the very tip, so it is the same coat. Nothing glows.
SOURCE = "sources/black2-white2/0162-furret.spu"
SHORT = dict(finish=-0.2, body=0.05)
MATERIALS = [
    # black line; the mouth line, the toe lines and the feet's dark upper edge are drawn in the browns.
    # The cream's thin mustard contour is line too: as the cream's darkest shade it turned the shaded
    # throat and belly olive in daylight (the pale-coat rule in docs/materials.md)
    dict(name="outline", shades=[15, 9, 8, 7, 6], finish=0.1, body=0),
    # the cream coat: face, throat, belly, arms, feet, inside of the ears, the pale bands of the tail.
    # The front is painted in 3 and the face a step lighter; the back view a step darker, in 4. Base 3:
    # with 4 the whole front went dull gold in daylight
    dict(name="short fur", shades=[5, 4, 3, 2], base=2, **SHORT),
    # the brown: cap and ears, the stripe down the back, the bands, the paws, the two marks on each cheek
    dict(name="short fur, brown", shades=[9, 8, 7], base=1, **SHORT),
    dict(name="mouth", shades=[11, 12], base=0, finish=0.8, body=0),
    # black, with a white catchlight over a gray one
    dict(name="eye (line art)", shades=[15, 13, 1], finish=0.9, body=0),
]
# the palest cream is the whole face: a shade, not a glint
KEEP_TOP = ["short fur"]
def to(name, colors): return {c: name for c in colors}
EYE = "eye (line art)"
COLORS = {15: "outline", 6: "outline", **to("short fur", [5, 4, 3, 2]), **to("short fur, brown", [9, 8, 7]),
          **to("mouth", [11, 12]), **to(EYE, [13, 1])}
RULES = [
    # the eyes, front and back, open (shut, they are lid lines)
    dict(view="front", drawings=["head-a"], rect=[4, 9, 2, 4], colors={15: EYE}),
    dict(view="front", drawings=["head-a"], rect=[14, 8, 3, 4], colors={15: EYE}),
    dict(view="front", drawings=["head-a-eyes-open"], rect=[1, 2, 2, 4], colors={15: EYE}),
    dict(view="front", drawings=["head-a-eyes-open"], rect=[11, 1, 3, 4], colors={15: EYE}),
    dict(view="back", drawings=["atama"], rect=[25, 9, 3, 4], colors={15: EYE}),
    dict(view="back", drawings=["atama-eyes-open"], rect=[3, 6, 3, 4], colors={15: EYE}),
    dict(view="back", drawings=["atama-eyes-closed"], rect=[3, 7, 1, 1], colors={7: "outline"}),
    # the mouth line
    dict(view="front", drawings=["head-a"], rect=[9, 12, 3, 2], colors={9: "outline"}),
    # the feet are cream: the browns on them are toe lines and their upper edge
    dict(drawings=["foot*", "image-7"], colors=to("outline", [9, 8, 7])),
]
