SOURCE = "sources/black2-white2/0192-sunflora.spu"
# Sunflora is a sunflower all over: a ring of yellow petals round a pale face, a round green body on a thin
# neck, two leaves for arms, thin legs with flat feet. The official art paints every part flat and soft (one
# broad pale patch on the body and on each leaf, no small hard highlight anywhere): matte, like Sunkern.
# Colors: 1 black; 3 4 5 6 7 the petals' yellows, brown to bright; 8 9 the face's pale yellows; 10 the mouth's
# red; 12 13 14 the greens.
PETAL = dict(finish=0.2, body=0.25)
MATERIALS = [
    # black; and the brown (3) wherever it is a line one pixel wide: between two petals, round the face, round
    # the mouth
    dict(name="outline", shades=[1, 3], finish=0.1, body=0),
    # the front view is painted in the bright yellows (6, 7), the back almost wholly in the orange (5): the base
    # is the shade between
    dict(name="petals", shades=[3, 4, 5, 6, 7], base=3, **PETAL),
    # the face: the flower's disk, pale and flat
    dict(name="flower center", shades=[8, 9], base=0, **PETAL),
    # the two arms: the dials of Sunkern's leaves
    dict(name="leaf", shades=[12, 13, 14], base=1, finish=0.15, body=0.35),
    # the neck, the legs and the feet: thin green stalks, the dials of Sunkern's sprout
    dict(name="stem", shades=[12, 13, 14], base=1, finish=0.1, body=0.25),
    # the round body and the green cup behind the flower: thick plant flesh, the dials of Sunkern's seed
    dict(name="plant body", shades=[12, 13, 14], base=1, finish=0.1, body=0.15),
    dict(name="mouth", shades=[10], base=0, finish=0.8, body=0),
    # the leaves' midribs, the two curved lines down the face and the shut, smiling eyes: tinted, never a crease
    dict(name="seams and wrinkles", shades=[], finish=0, body=0),
]
INNER = "seams and wrinkles"
def to(name, colors): return {c: name for c in colors}
GREEN = [12, 13, 14]
COLORS = {1: "outline", **to("petals", [3, 4, 5, 6, 7]), **to("flower center", [8, 9]), 10: "mouth",
          **to("plant body", GREEN)}
RULES = [
    # petals overlap: the brown lines between them, and round the face and the mouth, are creases
    dict(drawings=["head", "head-eyes-*"], thin_all={3: "outline"}),
    # the shut eyes are arcs drawn on the face (the sprite has no open eye): lines inside one surface
    dict(view="front", drawings=["head"], rect=[13, 16, 3, 3], colors={1: INNER, 3: INNER}),
    dict(view="front", drawings=["head"], rect=[18, 16, 5, 3], colors={1: INNER}),
    dict(drawings=["head-eyes-*"], rect=[3, 3, 3, 3], colors={1: INNER, 3: INNER}),
    dict(drawings=["head-eyes-*"], rect=[8, 3, 5, 3], colors={1: INNER}),
    # the orange on the eye drawings is the face's two curved lines
    dict(drawings=["head-eyes-*"], colors={5: INNER}),
    # arms: the midrib drawn inside each leaf
    dict(drawings=["hand-*"], colors=to("leaf", GREEN), interior={12: ([13, 14], INNER)}),
    # thin stalks: the neck above the round body, the legs and the feet
    dict(view="front", drawings=["body"], rect=[0, 0, 32, 13], colors=to("stem", GREEN)),
    dict(drawings=["neck-*", "leg-*", "foot-*"], colors=to("stem", GREEN)),
]
FLOODS = [
    # the face: the orange inside it is the two curved lines the art draws down it, not a petal's shade
    dict(view="front", drawing="head", seeds=[[18, 14]], through=[8, 9, 5], colors={5: INNER}),
]
