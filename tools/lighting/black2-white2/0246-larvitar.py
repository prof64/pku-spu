# Larvitar, the "Rock Skin Pokémon": one rock skin all over (head and horn, body, arms, legs, tail with its
# plates), a red ribbed belly patch, three pale toenails on each foot, a red eye.
SOURCE = "sources/black2-white2/0246-larvitar.spu"
SKIN = [5, 4, 3]
MATERIALS = [
    # black: the silhouette, the lines between the tail's overlapping plates, the hole in the side, the mark
    # under the eye and the lash line
    dict(name="outline", shades=[15], finish=0.1, body=0),
    # the green skin: stone-like, dead matte and solid (the same row as Geodude and Onix). The dark green (5)
    # is its contour on the lit side and the rim of the hole. The front is painted in the light green (3)
    dict(name="rock", shades=SKIN, base=2, finish=0, body=0),
    # the back view is painted a step darker (the mid green, 4): the same skin with that view's main shade as base
    dict(name="rock, seen from behind", shades=SKIN, base=1, finish=0, body=0),
    # the pale streak (2) the art paints down the lit edge of the horn and along the snout: the same skin at
    # its most lit, in its own row so it darkens with the head (as Rhyhorn's edge light and Onix's snout)
    dict(name="rock, edge light", shades=SKIN + [2], base=2, finish=0, body=0),
    dict(name="rock, edge light, seen from behind", shades=SKIN + [2], base=1, finish=0, body=0),
    # the red diamond on the belly, ribbed across: the same skin, red. The dark red (10) is its contour and
    # the lines between the ribs
    dict(name="rock, belly", shades=[10, 9, 8, 7], base=2, finish=0, body=0),
    # the pale toenails; their shade is the skin's light green (the palette has no gray that is used)
    dict(name="claws and teeth", shades=[3, 2], base=1, finish=0.7, body=0.05),
    dict(name="eye (line art)", shades=[10, 9, 8, 7, 1], finish=0.9, body=0),
]
def to(name, colors): return {c: name for c in colors}
COLORS = {15: "outline", **to("rock", SKIN), 2: "rock, edge light", **to("rock, belly", [10, 9, 8, 7]),
          1: "eye (line art)"}
RULES = [
    dict(view="back", colors={**to("rock, seen from behind", SKIN), 2: "rock, edge light, seen from behind"}),
    # the eye: red iris and its white (the only reds and white in the head pictures)
    dict(drawings=["head-a*", "atama*"], colors=to("eye (line art)", [10, 9, 8, 7, 1])),
    # the toenails
    dict(view="front", drawings=["foot-*", "image-5"], colors={2: "claws and teeth"}),
]
