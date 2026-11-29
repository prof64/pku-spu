# Corsola: living coral, matte. The pink body and its branches, and the pale blue-white underside and feet.
SOURCE = "sources/black2-white2/0222-corsola.spu"
# Palette: 1 2 3 4 5 6 the pink, dark to light (2 is the front view's contour, 1 and 2 the back view's);
# 7 and 15 black (the front's and the back's outline); 8 9 10 the pale underside; 11 white (the eyes'
# catchlights); 12 the inside of the mouth. The unused first color is a green, so nothing takes it as a shade.
FRONT = [2, 3, 4, 5, 6]
BACK = [3, 5, 6]
PALE = [8, 9, 10]
# The art paints the body flat pink with soft shading and no highlight: matte. A trace of light through, as
# skin (living coral is soft tissue over its skeleton): with none, every pixel painted in the shadow shade
# went dark maroon in the field.
CORAL = dict(finish=0.1, body=0.1)
# "branches glitter very beautifully in seven colors when they catch sunlight" (Ruby): a soft sheen, as
# Pidgeot's glossy feathers; the art paints no highlight on them, so no more than that
BRANCH = dict(finish=0.3, body=0.1)
MATERIALS = [
    # black; the dark pink (2) that ends the smile and the closed-eye lines; and, seen from behind, both
    # contour colors (1 and 2): the back is painted in the mid pink with no step down to them, and as its
    # darkest shades they turned the whole back crimson in the field
    dict(name="outline", shades=[7, 15, 2, 1], finish=0.1, body=0),
    # the front is painted in the light pink (5) with a broad shadow side in the mid pink (3): base is the pink
    # between them (with 5 the shadow side fell off into a hard dark block in the field). The back is painted
    # in the mid pink, so it has its own row.
    dict(name="coral", shades=FRONT, base=2, **CORAL),
    dict(name="coral, seen from behind", shades=BACK, base=0, **CORAL),
    # the branches, front: lit and shadowed sides are level (5 and 3), so the base is the pink between them
    dict(name="coral, branches", shades=FRONT, base=2, **BRANCH),
    dict(name="coral, branches, seen from behind", shades=BACK, base=0, **BRANCH),
    # the pale underside, its flecks up the sides, and the feet: the same coral, another color
    dict(name="coral, underside", shades=PALE, base=1, **CORAL),
    dict(name="mouth", shades=[12], base=0, finish=0.8, body=0),
    dict(name="eye (line art)", shades=[7, 11], finish=0.9, body=0),
]
def to(name, colors): return {c: name for c in colors}
COLORS = {7: "outline", 15: "outline", 1: "outline", **to("coral", FRONT), **to("coral, underside", PALE),
          12: "mouth", 11: "eye (line art)"}
EYE = {7: "eye (line art)", 11: "eye (line art)"}
RULES = [
    dict(view="back", colors={**to("coral, seen from behind", BACK), 2: "outline"}),
    dict(view="front", drawings=["tsuno-*", "tail"], colors=to("coral, branches", FRONT)),
    dict(view="back", drawings=["tsuno-*"], colors=to("coral, branches, seen from behind", BACK)),
    # the eyes: a black oval with a white catchlight on top
    dict(view="front", drawings=["body"], rect=[8, 11, 1, 3], colors=EYE),
    dict(view="front", drawings=["body"], rect=[13, 12, 1, 3], colors=EYE),
    dict(view="front", drawings=["body-eyes-open"], rect=[3, 1, 1, 3], colors=EYE),
    dict(view="front", drawings=["body-eyes-open"], rect=[8, 2, 1, 3], colors=EYE),
    # closed eyes and the smile: black lines that end in dark pink; lines, not dents
    dict(view="front", drawings=["body-eyes-closed"], rect=[3, 3, 1, 1], colors={2: "outline"}),
    dict(view="front", drawings=["body-eyes-closed"], rect=[8, 4, 1, 1], colors={2: "outline"}),
    dict(view="front", drawings=["body"], rect=[8, 15, 2, 2], colors={2: "outline"}),
    dict(view="front", drawings=["mouth", "mouth-2"], rect=[6, 6, 2, 2], colors={2: "outline"}),
]
# The palest pink is the light patch round the face and the lit top of the back and of each branch: real
# shades. Left out of their rows they would stay pale on a body gone dark.
KEEP_TOP = ["coral", "coral, seen from behind", "coral, branches", "coral, branches, seen from behind"]
