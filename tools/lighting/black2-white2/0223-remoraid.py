# Remoraid: a small pale blue-green fish with two darker stripes on its side (pigment in the same skin), thin
# pale fins, an open mouth with four tiny teeth. The painted art shades all of it flat and soft, with one broad
# soft pale patch on the back and no hard highlight anywhere: matte. No Pokédex entry describes a surface.
# Palette: 15 black; 6 5 4 8 3 2 the body and fins, dark to light (8 is the greenish step between the shadow 4
# and the main 3; 6 and 5 are the stripes too, and 5 4 the eye's ring); 7 the inside of the mouth; 1 white
# (eye, teeth); 12 13 the pupil's grays.
SOURCE = "sources/black2-white2/0223-remoraid.spu"
SKIN = [6, 5, 4, 8, 3, 2]
MATERIALS = [
    dict(name="outline", shades=[15], finish=0.1, body=0),
    # body, head and the two stiff body-colored dorsal spikes. The front view is painted in the main color (3),
    # the back view in the shadow color (4): base is the greenish step between them (8). With 3 the whole back
    # went slate gray in daylight.
    dict(name="fish skin", shades=SKIN, base=3, finish=0.15, body=0.08),
    # the two dark stripes on the side: pigment in the same skin
    dict(name="fish skin, stripes", shades=[6, 5], base=0, finish=0.15, body=0.08),
    # tail lobes, pectoral and belly fins: thin skin, painted flat and pale
    dict(name="fin", shades=SKIN, base=4, finish=0.3, body=0.15),
    # the inside of the open mouth, one flat dark red (given black as a darker shade it broke into specks)
    dict(name="mouth", shades=[7], base=0, finish=0.8, body=0),
    # four one-pixel teeth at the corners of the open mouth; the palette's unused pale gray is their shade
    dict(name="claws and teeth", shades=[11, 1], base=1, finish=0.7, body=0.05),
    dict(name="eye (line art)", shades=[15, 13, 12, 6, 5, 4, 2, 1], finish=0.9, body=0),
]
def to(name, colors): return {c: name for c in colors}
COLORS = {15: "outline", **to("fish skin", SKIN), 7: "mouth", 1: "claws and teeth"}
EYE = to("eye (line art)", [15, 13, 12, 5, 4, 2, 1])
# the eye in the eyes drawings (8 by 8): the ring and all inside it, row by row; the head has it 9 right, 8 down
FRONT_EYE = [[3, 0, 2, 1], [2, 1, 4, 1], [1, 2, 6, 1], [1, 3, 6, 1], [1, 4, 6, 1], [1, 5, 6, 1], [2, 6, 4, 1], [3, 7, 2, 1]]
RULES = [
    dict(drawings=["hire-*", "tail*", "munabire", "harabire"], colors=to("fin", SKIN)),
    dict(view="front", drawings=["body"], rect=[12, 5, 6, 3], colors=to("fish skin, stripes", [6, 5])),
    dict(view="front", drawings=["body"], rect=[14, 9, 6, 3], colors=to("fish skin, stripes", [6, 5])),
    dict(view="back", drawings=["body"], rect=[11, 9, 10, 4], colors=to("fish skin, stripes", [6, 5])),
    dict(view="back", drawings=["body"], rect=[11, 13, 13, 5], colors=to("fish skin, stripes", [6, 5])),
    # seen from behind: the eye bulges at the head's edge
    dict(view="back", drawings=["head"], rect=[15, 11, 3, 4], colors={**EYE, 6: "eye (line art)"}),
    dict(view="back", drawings=["head"], rect=[18, 12, 1, 2], colors=EYE),
] + [dict(view="front", drawings=["head-eyes-*"], rect=r, colors=EYE) for r in FRONT_EYE] \
  + [dict(view="front", drawings=["head"], rect=[r[0] + 9, r[1] + 8, r[2], r[3]], colors=EYE) for r in FRONT_EYE]
# The palest color (2) is the lit top of the head in the front view, a block of pixels and not a glint: left
# out of the row it stayed pale on a head gone dark with the sun behind.
KEEP_TOP = ["fish skin"]
