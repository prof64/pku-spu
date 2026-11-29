# Raikou: a sleek yellow coat with dark stripes, long white fur on the cheeks, chest, belly and rump and in the
# crest on the head, a black plate over the forehead, nose and ears, two long fangs, a thin blue tail and the
# blue X of its whiskers, and the purple cloud on its back ("It can fire thunderbolts from the rain clouds on
# its back", Black 2/White 2). The painted art shades every part flat and soft; only the fangs and claws are
# hard and bright. Nothing glows at rest: no entry says it does.
SOURCE = "sources/black2-white2/0243-raikou.spu"
SHORT = dict(finish=-0.2, body=0.05)
MATERIALS = [
    # black line; the dark gray drawn round the blue tail and whiskers, the fangs and between the claws; the
    # dark purple lines between the cloud's puffs
    dict(name="outline", shades=[15, 14, 9], finish=0.1, body=0),
    # the yellow coat: its brown contour is its darkest shade. From the front the near side is painted in 3,
    # the far legs and the back in 4
    dict(name="short fur", shades=[5, 4, 3, 2], base=2, **SHORT),
    # the back view is painted a step darker, almost wholly in 4: with one base for both views the front went
    # dull orange under the lamp
    dict(name="short fur, seen from behind", shades=[5, 4, 3], base=1, **SHORT),
    # the stripes, drawn in one flat dark gray
    dict(name="short fur, stripes", shades=[14], base=0, **SHORT),
    # the thin tail and the X of whiskers: one flat light blue
    dict(name="short fur, tail and whiskers", shades=[11], base=0, **SHORT),
    # cheeks, crest, chest, belly, rump: long white fur, its dark gray contour its darkest shade
    dict(name="fur", shades=[14, 13, 12, 1], base=2, finish=-0.1, body=0.05),
    # the black plate over forehead, nose and ears: hard and dull, dark gray with a lighter gray where lit
    dict(name="plate, face", shades=[14, 13], base=0, finish=0.2, body=0),
    # the cloud on the back: soft and matte
    dict(name="cloud", shades=[9, 8, 7], base=1, finish=-0.1, body=0.05),
    # fangs and claws: white, shaded in two grays
    dict(name="claws and teeth", shades=[13, 12, 1], base=2, finish=0.7, body=0.05),
    # red iris and the white beside it
    dict(name="eye (line art)", shades=[10, 1], finish=0.9, body=0),
]
# the pale yellow is one broad lit patch on the near forepaw, not a glint; the cloud's light purple is its lit top
KEEP_TOP = ["short fur", "short fur, seen from behind", "cloud", "fur"]
def to(name, colors): return {c: name for c in colors}
STRIPES, BLUE, PLATE, TEETH, EYE = "short fur, stripes", "short fur, tail and whiskers", "plate, face", "claws and teeth", "eye (line art)"
COLORS = {15: "outline", **to("short fur", [5, 4, 3, 2]), 14: STRIPES, 11: BLUE, **to("fur", [13, 12, 1]),
          **to("cloud", [9, 8, 7]), 10: EYE}
FUR = to("fur", [14, 13])
RULES = [
    dict(view="back", colors=to("short fur, seen from behind", [5, 4, 3])),
    # the cloud: a dark purple stroke wholly inside it is one puff over the next
    dict(drawings=["parts01", "parts02"], interior={9: ([7, 8, 15], "outline")}),
    # tail: the gray along it is its drawn line
    dict(drawings=["tail01"], colors={14: "outline"}),
    # feet: claws, the dark gray between them a line
    dict(drawings=["*-foot01"], colors={**to(TEETH, [13, 12, 1]), 14: "outline"}),
    # white fur's dark gray contour on the bodies and legs (the rest of that gray there is stripes)
    dict(view="front", drawings=["body01"], rect=[48, 9, 8, 14], colors=FUR),
    dict(view="front", drawings=["body02"], colors=FUR),
    dict(view="back", drawings=["body02"], colors=FUR),
    dict(view="back", drawings=["body01"], rect=[4, 5, 15, 16], colors=FUR),
    dict(view="back", drawings=["body01"], rect=[15, 21, 8, 8], colors=FUR),
    dict(view="back", drawings=["pr-leg01"], rect=[8, 10, 3, 5], colors=FUR),
    dict(view="back", drawings=["pr-leg01-2"], rect=[2, 7, 3, 5], colors=FUR),
    dict(view="back", drawings=["pl-leg01"], rect=[17, 4, 1, 1], colors=FUR),
    # the head from the front: the grays are the plate, except where they are fur
    dict(view="front", drawings=["head01", "head01-eyes-*"], colors=to(PLATE, [14, 13])),
    dict(view="front", drawings=["head01"], rect=[10, 12, 1, 1], colors={1: PLATE}),      # the glint on the nose
    dict(view="front", drawings=["head01"], rect=[13, 2, 13, 5], colors=FUR),             # the crest
    dict(view="front", drawings=["head01"], rect=[25, 11, 6, 4], colors=FUR),             # the cheek
    dict(view="front", drawings=["head01"], rect=[19, 15, 12, 11], colors=FUR),
    dict(view="front", drawings=["head01"], rect=[10, 22, 5, 4], colors={13: "fur"}),     # the chin
    dict(view="front", drawings=["head01"], rect=[10, 25, 3, 1], colors={14: "fur"}),
    # the gray drawn round the whiskers
    dict(view="front", drawings=["head01"], rect=[2, 15, 7, 8], colors={14: "outline"}),
    dict(view="front", drawings=["head01"], rect=[10, 18, 9, 6], colors={14: "outline"}),
    # the fangs
    dict(view="front", drawings=["head01"], rect=[6, 23, 3, 6], colors={**to(TEETH, [12, 1]), 14: "outline"}),
    dict(view="front", drawings=["head01"], rect=[15, 24, 3, 6], colors={**to(TEETH, [12, 1]), 14: "outline"}),
    # the eye: the white beside the red iris (the rest of the white there is cheek fur)
    dict(view="front", drawings=["head01"], rect=[18, 15, 2, 1], colors={1: EYE}),
    dict(view="front", drawings=["head01"], rect=[18, 16, 1, 1], colors={1: EYE}),
    dict(view="front", drawings=["head01-eyes-open"], rect=[10, 3, 2, 2], colors={1: EYE}),
    dict(view="front", drawings=["head01-eyes-*"], rect=[12, 4, 4, 2], colors={14: "fur"}),
    dict(view="front", drawings=["head01-eyes-closed"], rect=[13, 3, 1, 1], colors={13: "fur"}),
    # the head from behind: the grays are fur (crest, cheek, the ruff in shade), the plate shows over the brow
    dict(view="back", drawings=["head01"], colors=FUR),
    dict(view="back", drawings=["head01"], rect=[26, 15, 1, 2], colors=to(PLATE, [14, 13])),
    dict(view="back", drawings=["head01"], rect=[27, 12, 5, 16], colors={14: "outline"}),
    dict(view="back", drawings=["head01"], rect=[18, 27, 3, 3], colors={**to(TEETH, [12]), 14: "outline"}),
    dict(view="back", drawings=["head01"], rect=[24, 25, 3, 5], colors=to(TEETH, [13, 12])),
    dict(view="back", drawings=["head01"], rect=[24, 15, 1, 2], colors={1: EYE}),
    dict(view="back", drawings=["head01-eyes-*"], colors=to(PLATE, [14, 13])),
    dict(view="back", drawings=["head01-eyes-*"], rect=[0, 6, 8, 1], colors={14: "outline"}),
    dict(view="back", drawings=["head01-eyes-open"], colors={1: EYE}),
]
FLOODS = [
    # the plate seen from behind, from a pixel of it outward (black lines bound it)
    dict(view="back", drawing="head01", seeds=[[19, 7]], through=[13, 14], colors=to(PLATE, [14, 13])),
]
