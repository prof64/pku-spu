# Smoochum: a pink face and lower body and cream arms, chest and feet of bare matte skin (Hide, as Jynx's face
# and hands), pale lips, and a bob of straight blonde hair with a tuft on top (Jynx's hair row).
# No Pokédex entry names any surface except the lips ("kept moist by its daily application of tree sap", Ultra Moon);
# the art paints everything flat, the lips too, so they stay Jynx's matte lips.
# The sprite's drawing name for the pink lower body is "omutu" (diaper); the art paints it the face's own pink: skin.
SOURCE = "sources/black2-white2/0238-smoochum.spu"
H = dict(finish=0.25, body=0.08)          # Hide: plain bare skin
MATERIALS = [
    # black; stray dark-pink contour pixels on the chest and one hand
    dict(name="outline", shades=[15, 4], finish=0.1, body=0),
    # the hair: a big mass, so the big-coat fur value; its olive contour and the lines between locks are its darkest shade
    dict(name="fur, hair", shades=[8, 7, 6, 5], base=2, finish=-0.1, body=0.05),
    # the pink face and lower body
    dict(name="hide", shades=[4, 3, 2], base=1, **H),
    # the cream chest, arms and feet
    dict(name="hide, cream", shades=[12, 11, 10], base=1, **H),
    # the lips: one pale color, shaded with the face's pink that is painted inside them
    dict(name="hide, lips", shades=[3, 9], base=1, **H),
    dict(name="mouth", shades=[4], base=0, finish=0.8, body=0),
    dict(name="eye (line art)", shades=[15, 1, 13, 14], finish=0.9, body=0),
]
def to(name, colors): return {c: name for c in colors}
COLORS = {15: "outline", **to("fur, hair", [8, 7, 6, 5]), **to("hide", [4, 3, 2]), **to("hide, cream", [12, 11, 10])}
EYE = to("eye (line art)", [15, 1, 13, 14])
LIPS = {9: "hide, lips", 3: "hide, lips"}
RULES = [
    dict(drawings=["body-a", "hand-l-a"], colors={4: "outline"}),
    # the lips and the mouth's one dark pixel
    dict(drawings=["head-a"], rect=[15, 19, 5, 4], colors=LIPS),
    dict(drawings=["head-a"], rect=[17, 21, 1, 1], colors={4: "mouth"}),
    dict(drawings=["head-a-eyes-*"], rect=[7, 5, 5, 3], colors=LIPS),
    # the eyes: white, gray shade, pupil
    dict(drawings=["head-a"], rect=[10, 17, 5, 4], colors=EYE),
    dict(drawings=["head-a"], rect=[18, 15, 5, 4], colors=EYE),
    dict(drawings=["head-a-eyes-open"], rect=[2, 3, 5, 4], colors=EYE),
    dict(drawings=["head-a-eyes-open"], rect=[10, 1, 5, 4], colors=EYE),
]
