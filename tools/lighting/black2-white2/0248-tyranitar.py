# Tyranitar, the "Armor Pokémon": the green rock armor all over (head and crest, body, arms, legs, tail, the
# back's spikes), the blue ribbed belly, white claws and teeth, a small open mouth, the eye.
SOURCE = "sources/black2-white2/0248-tyranitar.spu"
ARMOR = [5, 4, 3]
MATERIALS = [
    # black: the silhouette, the lines where one plate or spike lies over the next, and the black hollows in
    # the chest, the back and the knees
    dict(name="outline", shades=[15], finish=0.1, body=0),
    # the armor: the line's rock skin grown thick (Larvitar's row), dead matte and solid; the art paints it flat
    # and mottled like stone, with no highlight. The dark green (5) is its contour on the lit side, the rims of
    # the hollows and the folds of the limbs. The front is painted in the light green (3)
    dict(name="rock", shades=ARMOR, base=2, finish=0, body=0),
    # the back view is painted a step darker (the mid green, 4): the same armor with that view's main shade as base
    dict(name="rock, seen from behind", shades=ARMOR, base=1, finish=0, body=0),
    # the pale patch (2) on the top of the head and along the lit edge of the first crest spike: the same armor
    # at its most lit, in its own row so it darkens with the head (as Larvitar's, Rhyhorn's edge light)
    dict(name="rock, edge light", shades=ARMOR + [2], base=2, finish=0, body=0),
    # the blue belly, ribbed across, and the blue diamond on the back: the same armor, blue (Larvitar's red patch
    # grown). The dark blue (10) is its contour and the lines between the ribs; the lit left side is the light
    # blue, the rest the mid blue
    dict(name="rock, belly", shades=[10, 9, 8], base=1, finish=0, body=0),
    # white claws and teeth; the grays are their shade and their edge. Base is the white, as on Rhyhorn and
    # Nidoking (with the gray as base they looked the same)
    dict(name="claws and teeth", shades=[14, 13, 1], base=2, finish=0.7, body=0.05),
    # the inside of the open mouth: dark red, the tongue orange
    dict(name="mouth", shades=[12, 11], base=0, finish=0.8, body=0),
    dict(name="eye (line art)", shades=[14, 13, 1], finish=0.9, body=0),
]
def to(name, colors): return {c: name for c in colors}
COLORS = {15: "outline", **to("rock", ARMOR), 2: "rock, edge light", **to("rock, belly", [10, 9, 8]),
          **to("claws and teeth", [14, 13, 1]), **to("mouth", [12, 11])}
RULES = [
    dict(view="back", colors=to("rock, seen from behind", ARMOR)),
    # the eye: its white and grays (everywhere else white and gray are claws, or teeth in the head)
    dict(drawings=["head-eyes-*", "atama-eyes-*"], colors=to("eye (line art)", [14, 13, 1])),
]
