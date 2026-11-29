# Skarmory: a bird of steel. "A POKeMON that has a body and wings of steel" (Emerald); "Its heavy-looking iron
# body is actually thin and light" (Black 2/White 2); "Its metal body is sturdy, but it does rust rather easily"
# (Moon). Silver head, body and wing blades; darker steel on the ringed neck, the legs and the tail; red blade
# feathers under the near wing; pale talons; a yellow eye; a small open mouth with white teeth.
# Palette: 1 white (talons, teeth); 2 3 4 5 6 the steel blues and 7 their navy contour and deep shadow;
# 8 9 a b the reds of the feathers; c d the eye's yellow; e the mouth's dark red; f black.
SOURCE = "sources/black2-white2/0227-skarmory.spu"
STEEL = [7, 6, 5, 4, 3, 2]
METAL, DARK, TALON, RED = "metal", "metal, neck legs and tail", "metal, talons", "blade feathers"
TEETH, MOUTH, INNER, EYE = "claws and teeth", "mouth", "seams and wrinkles", "eye (line art)"
MATERIALS = [
    dict(name="outline", shades=[15], finish=0.1, body=0),
    # head, crest, body and every silver wing blade: polished steel, as Steelix and Magnemite. The navy (7) is
    # its own darkest shade (contour on the lit side, the broad shadow under the wings). Base is the middle
    # blue (4): the front is painted in the two pale ones, the back a step darker
    dict(name=METAL, shades=STEEL, base=3, finish=0.9, body=-1),
    # the ringed neck, the legs and feet, the hooked tail: the same armor in a darker steel (the painted art
    # and the 3D model both make them a darker blue-gray than the body)
    dict(name=DARK, shades=[7, 6, 5, 4, 3], base=2, finish=0.9, body=-1),
    # the three long toes of each foot are drawn pale, white at the points: blades of the same bright steel
    dict(name=TALON, shades=[5, 4, 3, 2, 1], base=3, finish=0.9, body=-1),
    # the red feathers under the wing: "The feathers that it sheds are very sharp. It is said that people once
    # used the feathers as swords" (Crystal). Hard and solid, but the art paints them a flat red with no light
    # band, so not a mirror: as dull metal they washed out pink under the lamp and went brown in the field
    dict(name=RED, shades=[11, 10, 9, 8], base=1, finish=0.2, body=0),
    dict(name=TEETH, shades=[2, 1], base=1, finish=0.7, body=0.05),
    dict(name=MOUTH, shades=[14], base=0, finish=0.8, body=0),
    dict(name=INNER, shades=[], finish=0, body=0),   # plate seams drawn in black inside one piece of steel
    dict(name=EYE, shades=[15, 13, 12], finish=0.9, body=0),
]
def to(name, colors): return {c: name for c in colors}
def dots(view, drawing, points, colors):
    return [dict(view=view, drawings=[drawing], rect=[x, y, 1, 1], colors=colors) for x, y in points]
COLORS = {15: "outline", **to(METAL, STEEL), **to(RED, [11, 10, 9, 8]), 1: TEETH, 14: MOUTH, **to(EYE, [12, 13])}
RULES = [
    # seams drawn in black wholly inside one piece of steel: lines on it, not creases
    dict(interior={15: (STEEL, INNER)}),
    # the darker steel: neck rings, legs, feet, tail (the pale thigh plate, "leg", is body)
    dict(drawings=["neck-*", "leg-*", "legr1", "foot-*", "tail1"], colors=to(DARK, [7, 6, 5, 4, 3, 2])),
    # the toes: everything pale on a foot, white at the points
    dict(drawings=["foot-*"], colors=to(TALON, [1, 2, 3])),
    # and the blue that edges or shades a toe
    *dots("front", "foot-l1", [(5, 5), (6, 5), (4, 6), (3, 7), (3, 8)], {5: TALON}),
    *dots("front", "foot-r1", [(18, 10), (19, 11), (19, 12)], {5: TALON}),
    *dots("back", "foot-l1", [(7, 9), (4, 10)], {4: TALON}),
    # the tooth seen from behind is painted in the pale blue
    dict(view="back", drawings=["jaw1"], rect=[10, 10, 1, 1], colors={2: TEETH}),
    # the eye: yellow with a black slit; on the head and again on the eyes drawing
    dict(view="front", drawings=["head1"], rect=[16, 20, 1, 2], colors={15: EYE}),
    dict(view="front", drawings=["head1-eyes-open"], rect=[3, 2, 1, 2], colors={15: EYE}),
    dict(view="back", drawings=["head1"], rect=[17, 21, 1, 1], colors={15: EYE}),
    dict(view="back", drawings=["head1-eyes-open"], rect=[5, 4, 1, 1], colors={15: EYE}),
]
