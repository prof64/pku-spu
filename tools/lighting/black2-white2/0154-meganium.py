SOURCE = "sources/black2-white2/0154-meganium.spu"
# Meganium: a green long-necked animal with a big pink flower round its neck (white frilled edges, yellow
# stamens at its center) and two long yellow antennae. The painted art shades all of it flat and soft: matte.
# Colors: 13 black; 5 4 3 the body's greens, dark to light (5 the contour), 2 the pale patch on the head;
# 10 9 8 the petals' reds, dark to light; 7 1 pale pink and white (the petals' edge; white is also the eye
# white and the glint on a toenail); 14 15 yellow and its darker step (antennae, stamens, iris), 6 the
# antennae's brown contour; 11 12 grays (toenails, the eye white's shadow).
HIDE = dict(finish=0.25, body=0.08)      # plain bare skin, as Chikorita and Bayleef
PETAL = dict(finish=0.2, body=0.25)      # as Venusaur and Vileplume
MATERIALS = [
    # black; the darkest red where it is a line between two petals; the antennae's brown contour (the stalks
    # are one yellow pixel between two brown ones: as their darkest shade the brown took the stalks over)
    dict(name="outline", shades=[13, 10, 6], finish=0.1, body=0),
    # head, neck, body, legs, tail. The front is painted in 3, the back a step darker in 4; counted where it
    # shows, both views together, 4 is the most used (1487 to 700)
    dict(name="hide", shades=[5, 4, 3], base=1, **HIDE),
    # the pale patch on top of the head and on the lower lip (front view): the same skin at its most lit, in
    # its own row so it darkens with the head (as Chikorita's brow)
    dict(name="hide, highlight", shades=[4, 3, 2], base=2, **HIDE),
    # the petals: bright pink in front, a step darker from behind and under the neck
    dict(name="petals", shades=[10, 9, 8], base=2, **PETAL),
    # their frilled white edge; from behind it is painted pale pink
    dict(name="petals, white edge", shades=[7, 1], base=1, **PETAL),
    # the yellow stamens where the neck comes out of the flower (front view)
    dict(name="flower center", shades=[15, 14], base=1, **PETAL),
    # the two long antennae and their knobs
    dict(name="antennae", shades=[15, 14], base=0, **PETAL),
    dict(name="claws and teeth", shades=[12, 11, 1], base=1, finish=0.7, body=0.05),
    # the open mouth and its pale tongue. At the standard 0.8 the mouth broke into specks under the lamp and
    # stayed bright orange in the cave; at 0.5 (as Haunter's mouth, Lickitung's tongue) it is clean and
    # darkens with the head
    dict(name="mouth", shades=[10, 8], base=1, finish=0.5, body=0),
    dict(name="tongue", shades=[8, 7], base=1, finish=0.5, body=0),
    dict(name="eye (line art)", shades=[13, 6, 15, 14, 11, 1], finish=0.9, body=0),
]
def to(name, colors): return {c: name for c in colors}
COLORS = {13: "outline", 6: "outline", **to("hide", [5, 4, 3]), 2: "hide, highlight", **to("petals", [10, 9, 8]),
          **to("petals, white edge", [7, 1]), **to("antennae", [15, 14]), **to("claws and teeth", [12, 11])}
EYE = to("eye (line art)", [13, 6, 15, 14, 11, 1])
RULES = [
    # the petals overlap: the lines between them are creases
    dict(drawings=["hanabira-*", "hana*"], thin_all={10: "outline"}),
    dict(drawings=["hanabira-u-a"], colors=to("flower center", [15, 14])),
    dict(drawings=["foot-*"], colors={1: "claws and teeth"}),
    # the open mouth: red inside, a pale tongue, its dark rim
    dict(drawings=["head-a", "head-a-2"], colors={10: "mouth", 8: "mouth", 7: "tongue"}),
    dict(drawings=["*-eyes-open"], colors=EYE),
]
