# Entei: a long shaggy brown coat with a cream chest and a white tuft under it, white paws, a dark band round
# each leg, a red plate across the face with a yellow crest above it and a pale gray plate round the mouth,
# gray plates standing out of the back, and the pale cloud that trails from the back like smoke. No Pokédex
# entry says what any of it is made of, and none says anything burns or glows at rest ("It is said that when it
# roars, a volcano erupts somewhere around the globe", Black 2/White 2). The painted art shades every part flat
# and soft; only the leg bands get a pale streak along their top edge.
SOURCE = "sources/black2-white2/0244-entei.spu"
LONG = dict(finish=-0.1, body=0.05)
SHORT = dict(finish=-0.2, body=0.05)
PLATE = dict(finish=0.2, body=0)
BROWN = [5, 4, 3, 2]
GRAY = [14, 13, 12, 1]
MATERIALS = [
    # black line; the dark brown drawn round the face plate and the crest and between tufts of the coat; the
    # dark gray between the lower teeth
    dict(name="outline", shades=[15, 5, 14], finish=0.1, body=0),
    # the coat: long ragged fur, its dark brown contour its darkest shade. From the front most of it is
    # painted in 3
    dict(name="fur", shades=BROWN, base=2, **LONG),
    # the back view is painted a step darker, almost wholly in 4
    dict(name="fur, seen from behind", shades=BROWN, base=1, **LONG),
    # the legs and the side of the mane on the far side (front view), painted flat in the darker brown: the
    # same coat in the body's shadow
    dict(name="fur, far side", shades=[5, 4, 3], base=1, **LONG),
    # the cream patch on the chest, painted in one flat color: the tan round it is its shade
    dict(name="fur, chest", shades=[2, 9], base=1, **LONG),
    # the white tuft under the chest
    dict(name="fur, belly", shades=[14, 13, 12], base=2, **LONG),
    # the paws: white from the front, gray in shade from behind
    dict(name="short fur, paws", shades=GRAY, base=2, **SHORT),
    # the red plate across the face: hard and dull, red with orange where lit
    dict(name="plate, face", shades=[7, 6], base=0, **PLATE),
    # the yellow crest
    dict(name="plate, crest", shades=[11, 10, 9], base=1, **PLATE),
    # the pale plate round the mouth
    dict(name="plate, mouth", shades=GRAY, base=3, **PLATE),
    # the gray plates standing out of the back
    dict(name="plate, back", shades=GRAY, base=2, **PLATE),
    # from behind the near ones are painted light, the lower ones gray and the far ones dark gray: with the
    # front's base the gray ones went near black in daylight
    dict(name="plate, back, seen from behind", shades=GRAY, base=1, **PLATE),
    # the bands round the legs: dark, with a pale streak along the top
    dict(name="leg bands", shades=[14, 13, 12], base=0, finish=0.4, body=0),
    # the cloud on the back: soft and matte
    dict(name="cloud", shades=GRAY, base=2, **LONG),
    # the open mouth: dark inside, a dark red tongue, painted flat
    dict(name="mouth", shades=[5, 8], base=0, finish=0.5, body=0),
    dict(name="claws and teeth", shades=[12, 1], base=1, finish=0.7, body=0.05),
    # orange iris and white
    dict(name="eye (line art)", shades=[6, 1], finish=0.9, body=0),
]
KEEP_TOP = ["fur", "fur, seen from behind", "fur, far side", "short fur, paws", "plate, crest", "plate, back", "plate, back, seen from behind", "cloud"]
def to(name, colors): return {c: name for c in colors}
BACK, FAR, CHEST, BELLY, PAWS = "fur, seen from behind", "fur, far side", "fur, chest", "fur, belly", "short fur, paws"
FACE, CREST, MOUTHPLATE, SPIKES, BANDS, EYE = "plate, face", "plate, crest", "plate, mouth", "plate, back", "leg bands", "eye (line art)"
COLORS = {15: "outline", **to("fur", BROWN), **to(CREST, [11, 10, 9]), **to(FACE, [7, 6]), 8: "mouth", **to("cloud", GRAY)}
# a dark brown stroke wholly inside the coat is one tuft lying over the next
TUFTS = {5: ([2, 3, 4, 9, 15], "outline")}
FUR_DRAWINGS = ["body-a", "hige-*", "foot-*", "image-*", "atama", "atama-k", "hige", "leg-*", "body"]
RULES = [
    dict(view="back", colors=to(BACK, BROWN)),
    dict(view="front", drawings=["hige-r-a", "foot-m-leg-r-a", "foot-b-r-a", "foot-m-r-a", "image-11", "image-23", "image-25"],
         colors=to(FAR, [5, 4, 3])),
    dict(drawings=FUR_DRAWINGS, interior=TUFTS),
    # the plates on the back
    dict(drawings=["wing-*"], colors=to(SPIKES, GRAY)),
    dict(drawings=["hari-*", "ke-4-3"], colors=to(SPIKES + ", seen from behind", GRAY)),
    # paws; the grays above them on a leg are its band
    dict(drawings=["foot-*", "image-22", "image-23", "image-24", "image-25", "asi-*"], colors=to(PAWS, GRAY)),
    dict(drawings=["foot-asi-*"], colors={5: "outline"}),
    dict(drawings=["foot-b-r-a", "image-23", "leg-*"], colors=to(BANDS, GRAY)),
    dict(drawings=["foot-b-l-a"], rect=[0, 2, 24, 9], colors=to(BANDS, GRAY)),
    dict(drawings=["foot-m-l-a"], rect=[0, 6, 24, 6], colors=to(BANDS, GRAY)),
    dict(drawings=["foot-m-r-a"], rect=[0, 6, 32, 10], colors=to(BANDS, GRAY)),
    dict(drawings=["image-22"], rect=[0, 10, 32, 9], colors=to(BANDS, GRAY)),
    dict(drawings=["image-24"], rect=[0, 15, 24, 5], colors=to(BANDS, GRAY)),
    dict(drawings=["image-25"], rect=[0, 7, 32, 11], colors=to(BANDS, GRAY)),
    # chest and the white tuft under it
    dict(drawings=["hige-s-a"], colors={9: CHEST, **to(BELLY, [14, 13, 12])}),
    dict(drawings=["hige-s-a"], rect=[0, 31, 24, 11], colors={5: "outline"}),
    # the head from the front: the grays are the plate round the mouth; the dark brown round the face plate
    # and the crest is their drawn line
    dict(drawings=["head-a", "head-a-eyes-*", "head-kuchi-a"], colors=to(MOUTHPLATE, GRAY)),
    dict(drawings=["head-a"], rect=[6, 13, 12, 4], colors={5: "outline"}),
    dict(drawings=["head-a"], rect=[6, 16, 7, 17], colors={5: "outline"}),
    dict(drawings=["head-a"], rect=[20, 17, 7, 16], colors={5: "outline"}),
    dict(drawings=["head-a"], rect=[30, 19, 4, 4], colors={5: "outline"}),
    dict(drawings=["head-a-eyes-*"], colors={5: "outline"}),
    # the eyes: orange iris and white; shut, the lids are the coat's tan
    dict(drawings=["head-a"], rect=[11, 18, 2, 2], colors=to(EYE, [6, 1])),
    dict(drawings=["head-a"], rect=[19, 17, 3, 2], colors=to(EYE, [6, 1])),
    dict(drawings=["head-a-eyes-open"], rect=[6, 8, 2, 2], colors=to(EYE, [6, 1])),
    dict(drawings=["head-a-eyes-open"], rect=[14, 7, 3, 2], colors=to(EYE, [6, 1])),
    # the open mouth: dark inside, the two lower teeth
    dict(drawings=["head-kuchi-a"], colors={5: "mouth"}),
    dict(drawings=["head-kuchi-a"], rect=[6, 7, 5, 2], colors={12: "claws and teeth", 1: "claws and teeth", 14: "outline"}),
]
