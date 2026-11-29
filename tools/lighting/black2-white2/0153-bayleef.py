SOURCE = "sources/black2-white2/0153-bayleef.spu"
# Bayleef: a yellow long-necked animal with a curved leaf on its head and a ring of curled-up leaves (the
# Pokédex calls them buds) round its neck. The painted art shades all of it flat and soft: matte.
# Colors: 13 black; 6 5 4 3 the body's yellows, dark to light (6 the brown contour), 2 the pale patch on the
# snout; 10 9 8 7 the greens, dark to light (head leaf and neck leaves); 1 white, 11 12 grays (toenails, eye
# white and its shadow); 15 14 the red iris.
HIDE = dict(finish=0.25, body=0.08)      # plain bare skin, as Chikorita
MATERIALS = [
    dict(name="outline", shades=[13], finish=0.1, body=0),
    # head, neck, body, legs, tail. The front is painted in 3, the back a step darker in 4; counted where it
    # shows, both views together, 4 is the most used (1077 to 478)
    dict(name="hide", shades=[6, 5, 4, 3], base=2, **HIDE),
    # the pale patch on the snout (front view): the same skin at its most lit, in its own row so it darkens
    # with the head (as Chikorita's brow)
    dict(name="hide, highlight", shades=[4, 3, 2], base=2, **HIDE),
    # the leaf on the head: light on the near half, dark on the far half and from behind
    dict(name="leaves", shades=[10, 9, 8, 7], base=1, finish=0.15, body=0.35),
    # the curled-up leaves round the neck: thick rolls, so a bud's dials (less light through than a flat leaf)
    dict(name="buds", shades=[10, 9, 7], base=2, finish=0.1, body=0.25),
    dict(name="claws and teeth", shades=[12, 11, 1], base=2, finish=0.7, body=0.05),
    dict(name="seams and wrinkles", shades=[], finish=0, body=0),   # the ribs drawn inside a neck leaf
    dict(name="eye (line art)", shades=[13, 12, 15, 14, 1], finish=0.9, body=0),
]
INNER = "seams and wrinkles"
def to(name, colors): return {c: name for c in colors}
COLORS = {13: "outline", **to("hide", [6, 5, 4, 3]), 2: "hide, highlight", **to("leaves", [10, 9, 8, 7]),
          **to("claws and teeth", [12, 11, 1]), **to("eye (line art)", [15, 14])}
RULES = [
    # the neck leaves are drawn on the body. The mid green is their lit-side contour (stays their shade) and
    # the ribs drawn across each one: one-pixel strokes inside the leaf are lines in one surface
    dict(drawings=["body01"], colors=to("buds", [10, 9, 7]), thin={9: "buds"}),
    # eyes: the white, its gray shadow, the pupil and lashes
    dict(drawings=["head01-eyes-open"], colors=to("eye (line art)", [1, 12, 13, 15, 14])),
]
