# Totodile: a small crocodile. Blue skin (painted a step lighter in front than behind), a yellow V-shaped patch
# on the chest, red spines (one behind the head, a row down the back, one on the tail), fangs, an open mouth.
# No Pokédex entry describes any surface; the painted art gives the skin soft pale patches (brow, snout, arm),
# the way it paints Squirtle, and shades the chest patch and the spines flat.
# Palette: 0 pale gray (unused); 1 white; 2 3 4 5 the blues (5 the navy contour and the deep shade round the
# eyes); 6 gray (teeth and eye shade); 8 9 a the reds (spines; a also the dark of the mouth); b c the mouth
# pinks (also the iris); d e yellow and its ochre shade; f black.
SOURCE = "sources/black2-white2/0158-totodile.spu"
BLUE = [5, 4, 3]
MATERIALS = [
    dict(name="outline", shades=[15], finish=0.1, body=0),
    # Squirtle's and Golduck's dials: smooth skin of a reptile that swims
    dict(name="aquatic skin", shades=BLUE, base=1, finish=0.5, body=0.08),
    # the palest blue (2, under 3%): the soft patches on the brow, snout tip and hands, the same skin at its
    # most lit. In their own row so they go dark with the body; as painted glints they stayed pale with the
    # sun behind
    dict(name="aquatic skin, lit patches", shades=BLUE + [2], base=1, finish=0.5, body=0.08),
    # the yellow chest patch: pigment in the same skin
    dict(name="aquatic skin, chest", shades=[14, 13], base=1, finish=0.5, body=0.08),
    dict(name="spines", shades=[10, 9], base=1, finish=0.4, body=0),
    # the few pale red pixels on the back spines: the same spines at their most lit, in their own row so they
    # go dark with the rest
    dict(name="spines, lit edges", shades=[10, 9, 8], base=1, finish=0.4, body=0),
    dict(name="claws and teeth", shades=[6, 1], base=1, finish=0.7, body=0.05),
    dict(name="mouth", shades=[10, 12, 11], base=2, finish=0.8, body=0),
    dict(name="eye (line art)", shades=[6, 1, 12, 11], finish=0.9, body=0),
]
def to(name, colors): return {c: name for c in colors}
COLORS = {15: "outline", **to("aquatic skin", BLUE), 2: "aquatic skin, lit patches", **to("aquatic skin, chest", [14, 13]),
          **to("spines", [10, 9]), 8: "spines, lit edges", **to("claws and teeth", [6, 1]), **to("mouth", [12, 11])}
MOUTH = to("mouth", [10, 12, 11])
RULES = [
    # the open mouth: its dark corners are drawn in the spines' dark red
    dict(view="front", drawings=["head-a"], rect=[12, 17, 8, 8], colors=MOUTH),
    dict(view="front", drawings=["body-a-2"], rect=[8, 19, 10, 7], colors=MOUTH),
    # the eyes: white, gray, red iris (the mouth's pinks)
    dict(drawings=["*-eyes-open"], colors=to("eye (line art)", [6, 1, 12, 11])),
]
