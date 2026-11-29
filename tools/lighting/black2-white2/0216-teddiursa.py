# Teddiursa: an orange coat the painted art shades flat and soft, with a smooth plush outline and no tufts:
# a short coat all over (Short fur, as on Pikachu and Eevee's body). The pale crescent on the forehead and
# the cream muzzle are the same coat in other colors, each its own row. Black ear insides, small pale claws,
# black bead eyes. Nothing glows at rest: the crescent glows only "if it finds honey" (Gold).
# Palette: 15 black; 6 5 4 3 the coat (6 its contour); 2 7 the crescent; 8 7 the muzzle; 14 13 12 1 claws
# (14 is also the nose, 1 the eyes' catchlights).
SOURCE = "sources/black2-white2/0216-teddiursa.spu"
SHORT = dict(finish=-0.2, body=0.05)
MATERIALS = [
    # black line; the gray nose; the mouth (four dark orange pixels behind the raised paw); the shut eyes' lids
    dict(name="outline", shades=[15, 14, 6, 5], finish=0.1, body=0),
    # the coat. The front is painted in 3 on its lit side and 5 in shade: its base is the step between them
    dict(name="short fur", shades=[6, 5, 4, 3], base=2, **SHORT),
    # the back view is painted almost wholly in 5, a step darker: with the front's base a dark band ran down
    # the back in the field
    dict(name="short fur, seen from behind", shades=[6, 5, 4, 3], base=1, **SHORT),
    # the crescent on the forehead: pale cream, its edge a grayer cream
    dict(name="short fur, crescent mark", shades=[2, 7], base=1, **SHORT),
    # the muzzle and chin: cream on top, mostly the deeper yellow
    dict(name="short fur, muzzle", shades=[8, 7], base=0, **SHORT),
    # inside the ears (front view): black with a dark brown edge
    dict(name="short fur, ear insides", shades=[15, 6], base=0, **SHORT),
    # one or two pixels each
    dict(name="claws and teeth", shades=[14, 13, 12, 1], base=2, finish=0.7, body=0.05),
    # black bead, white catchlight, and the brown ring drawn round it
    dict(name="eye (line art)", shades=[15, 1, 6, 5], finish=0.9, body=0),
]
def to(name, colors): return {c: name for c in colors}
MARK, MUZZLE, EAR, EYE = "short fur, crescent mark", "short fur, muzzle", "short fur, ear insides", "eye (line art)"
COLORS = {15: "outline", **to("short fur", [6, 5, 4, 3]), **to(MARK, [2, 7]), **to(MUZZLE, [8, 9]),
          **to("claws and teeth", [14, 13, 12, 1])}
RING = [15, 1, 6, 5]
RULES = [
    dict(view="back", colors=to("short fur, seen from behind", [6, 5, 4, 3])),
    # the muzzle's pale top (the crescent ends above it, between the eyes)
    dict(view="front", drawings=["head"], rect=[0, 12, 24, 12], colors={7: MUZZLE}),
    dict(view="front", drawings=["head-eyes-*"], rect=[0, 5, 16, 3], colors={7: MUZZLE}),
    dict(view="back", drawings=["head"], colors={7: MUZZLE}),
    # the nose
    dict(drawings=["head", "head-eyes-*"], colors={14: "outline"}),
    # the mouth
    dict(view="front", drawings=["head"], rect=[14, 16, 2, 2], colors={5: "outline"}),
    # the eyes, with the ring round each (the head drawing has them too, under the eye drawing)
    dict(view="front", drawings=["head"], rect=[8, 10, 4, 4], colors=to(EYE, RING)),
    dict(view="front", drawings=["head"], rect=[16, 9, 3, 4], colors=to(EYE, RING)),
    dict(view="front", drawings=["head"], rect=[19, 10, 1, 2], colors={6: EYE}),
    dict(view="front", drawings=["head-eyes-open"], rect=[2, 2, 4, 4], colors=to(EYE, RING)),
    dict(view="front", drawings=["head-eyes-open"], rect=[10, 1, 3, 4], colors=to(EYE, RING)),
    dict(view="front", drawings=["head-eyes-open"], rect=[13, 2, 1, 2], colors={6: EYE}),
    # shut, they are drawn lines
    dict(view="front", drawings=["head-eyes-closed"], colors={6: "outline"}),
    # the ear insides
    dict(view="front", drawings=["ear-l"], rect=[6, 7, 3, 4], colors=to(EAR, [15, 6])),
    dict(view="front", drawings=["ear-r"], rect=[7, 8, 3, 3], colors=to(EAR, [15, 6])),
]
