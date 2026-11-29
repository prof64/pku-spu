# Cyndaquil: a short coat, blue-green on the back and cream below, fire out of the back, gray toe claws.
# Its eyes are always shut: a drawn line. "This Pokémon is fully covered by nonflammable fur" (Quilava, Silver).
SOURCE = "sources/black2-white2/0155-cyndaquil.spu"
SF = dict(finish=-0.2, body=0.05)
MATERIALS = [
    # black line; the shut eyes are drawn in the cream coat's brown, and two brown specks sit under the fire
    dict(name="outline", shades=[15, 9], finish=0.1, body=0),
    # the blue-green back and head top: its navy and dark teal contours are its darkest shades
    dict(name="short fur", shades=[5, 4, 3, 2], base=2, **SF),
    # face, belly and limbs: the same coat in cream, its brown contour its darkest shade. The front is painted
    # in the cream (6), the back view in the tan (8): the base is the shade between them
    dict(name="short fur, cream", shades=[9, 8, 7, 6], base=2, **SF),
    dict(name="claws and teeth", shades=[14, 1], base=1, finish=0.7, body=0.05),
    dict(name="flame", shades=[13, 12, 11, 10], base=1, finish=0, body=0),
]
def to(name, colors): return {c: name for c in colors}
COLORS = {15: "outline", **to("short fur", [5, 4, 3, 2]), **to("short fur, cream", [9, 8, 7, 6]),
          **to("claws and teeth", [14, 1]), **to("flame", [13, 12, 11, 10])}
RULES = [
    # the fire: only its own colors
    dict(drawings=["ef01*"], colors={9: "outline"}),
    # the shut eye, a slanted line in brown and black
    dict(view="front", drawings=["head01"], rect=[20, 17, 4, 5], colors={9: "outline"}),
    dict(view="front", drawings=["head01-eyes-*"], rect=[9, 2, 4, 5], colors={9: "outline"}),
    dict(view="back", drawings=["head01"], rect=[14, 10, 3, 2], colors={9: "outline"}),
]
# The two drawings of the fire are the same size and swap every 3 ticks: one has the yellow core, the other
# does not, so the glow by color already follows the drawn flicker
GLOW = [
    dict(material="flame", colors=[10], glow=245, intent="the fire's yellow core is the brightest"),
    dict(material="flame", colors=[11], glow=220, intent="the fire's orange middle"),
    dict(material="flame", colors=[12], glow=195, intent="the fire's orange-red body"),
    dict(material="flame", colors=[13], glow=180, intent="the fire's red tongues are the dimmest"),
]
