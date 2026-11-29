# Ho-Oh: red plumage, a white belly and thighs, wing feathers that end in a pale band and green tips, a green
# ring round the neck, a gold crest and a fan of gold tail feathers, a yellow beak, black legs with white talons.
# Ruby/Sapphire: "HO-OH's feathers glow in seven colors depending on the angle at which they are struck by light."
# That is color that changes with the light, not a light of its own (no glow), and the painted art shades every
# feather flat and soft with no highlight: plain matte plumage, as on Articuno and Moltres. (Tried as Pidgeot's
# feathers, 0.3: the sun left gray patches of reflected sky on the tail and the wing tips.)
# Colors: 15 black; 5 4 3 2 the reds (5 the contour, 2 the orange top); 9 8 7 6 the golds; 12 11 10 the greens;
# 14 13 1 dark gray, gray and white (belly, talons, eye).
SOURCE = "sources/black2-white2/0250-ho-oh.spu"
F = dict(finish=-0.2, body=0.05)
MATERIALS = [
    dict(name="outline", shades=[15, 14], finish=0.1, body=0),
    # The plumage is painted in broad flat zones, each color in two or more depths (one wing bright red and the
    # other dark, the belly white and its far half gray, the tail's gold running to pale tips as in the painted
    # art). Each zone is the same plumage with the shade it is painted in as its base. As one row per color,
    # with the darker red as base the bright wings and body went dull brick red under the studio lamp and in the
    # field, and the tail a flat dull gold; with the lighter as base the dark zones turn from the sun and go
    # dark in the field.
    dict(name="feathers", shades=[4, 3, 2], base=1, **F),
    # the darker red, with the dark red contour and the strokes between the wing feathers as its darkest shade
    # (as line, those strokes stayed bright red on wings gone dark with the sun behind)
    dict(name="feathers, shaded", shades=[5, 4, 3], base=1, **F),
    dict(name="feathers, white", shades=[13, 1], base=1, **F),
    dict(name="feathers, white, shaded", shades=[13, 1], base=0, **F),
    # the wing feathers' green tips and the ring round the neck; then the pale band between the tips and the red
    dict(name="feathers, green", shades=[12, 11], base=1, **F),
    dict(name="feathers, green, shaded", shades=[12, 11], base=0, **F),
    dict(name="feathers, pale band", shades=[11, 10], base=1, **F),
    # crest and tail, from the deep gold of the feathers' shafts to their pale tips
    dict(name="feathers, deep gold", shades=[9, 8], base=0, **F),
    dict(name="feathers, gold", shades=[9, 8, 7], base=1, **F),
    dict(name="feathers, yellow", shades=[8, 7, 6], base=1, **F),
    dict(name="feathers, pale yellow", shades=[7, 6], base=1, **F),
    dict(name="beak", shades=[9, 8, 7], base=2, finish=0.4, body=0.05),
    dict(name="beak, seen from behind", shades=[9, 8, 7], base=1, finish=0.4, body=0.05),
    # black skin, gray where lit
    dict(name="dry hide, legs", shades=[15, 14], base=0, finish=0.05, body=0.03),
    dict(name="claws and teeth", shades=[13, 1], base=1, finish=0.7, body=0.05),
    dict(name="mouth", shades=[5, 4, 3], base=1, finish=0.8, body=0),
    dict(name="eye (line art)", shades=[15, 5, 4, 3, 14, 13, 1], finish=0.9, body=0),
]
def to(name, colors): return {c: name for c in colors}
LINE, RED, RED_D, WHITE, WHITE_D, GREEN, GREEN_D, BAND, BEAK, BEAK_B, LEGS, CLAWS, EYE = (
    "outline", "feathers", "feathers, shaded", "feathers, white", "feathers, white, shaded",
    "feathers, green", "feathers, green, shaded", "feathers, pale band", "beak",
    "beak, seen from behind", "dry hide, legs", "claws and teeth", "eye (line art)")
COLORS = {15: LINE, 14: LINE, **to(RED, [3, 2]), **to(RED_D, [5, 4]), 1: WHITE, 13: WHITE_D, 11: GREEN, 12: GREEN_D,
          10: BAND, 9: "feathers, deep gold", 8: "feathers, gold", 7: "feathers, yellow",
          6: "feathers, pale yellow"}
# each zone can still climb to the next one's shade where it turns to the light; the orange is the red's lit top
KEEP_TOP = [RED, RED_D, "feathers, gold", "feathers, yellow"]
WHITES = to(EYE, [1, 13, 14])
RULES = [
    # legs and feet: black skin, gray where lit; a white talon at the end of each toe
    dict(view="front", drawings=["leg-r-a", "foot-*"], colors={**to(LEGS, [15, 14]), **to(CLAWS, [13, 1])}),
    dict(view="back", drawings=["body"], rect=[0, 36, 40, 12], colors=to(LEGS, [15, 14])),
    dict(view="back", drawings=["body"], rect=[0, 37, 40, 11], colors=to(CLAWS, [13, 1])),
    dict(view="front", drawings=["tail-a"], colors={1: "feathers, pale yellow"}),     # one stray white pixel
    # front head: the beak under the crest, the inside of the open beak, the eye
    dict(view="front", drawings=["head-a"], rect=[0, 20, 32, 16], colors=to(BEAK, [9, 8, 7])),
    dict(view="front", drawings=["head-a"], rect=[16, 27, 6, 5], colors=to("mouth", [5, 4, 3])),
    dict(view="front", drawings=["head-a", "head-a-eyes-*"], colors=WHITES),
    dict(view="front", drawings=["head-a"], rect=[22, 21, 1, 2], colors=to(EYE, [4, 3])),
    dict(view="front", drawings=["head-a-eyes-*"], rect=[3, 4, 1, 2], colors=to(EYE, [4, 3])),
    dict(view="front", drawings=["head-a-eyes-*"], rect=[0, 7, 2, 1], colors={8: BEAK}),
    # back head: the beak, the inside of the open beak; the eye is only on the eyes drawing
    dict(view="back", drawings=["atama"], rect=[21, 19, 10, 12], colors=to(BEAK_B, [9, 8, 7])),
    dict(view="back", drawings=["atama"], rect=[24, 26, 2, 3], colors=to("mouth", [5, 4])),
    dict(view="back", drawings=["atama-eyes-*"], colors={**WHITES, **to(BEAK_B, [8, 7])}),
    dict(view="back", drawings=["atama-eyes-*"], rect=[8, 5, 1, 1], colors={5: EYE}),
]
