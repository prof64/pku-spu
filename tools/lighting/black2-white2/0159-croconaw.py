# Croconaw: a young crocodile. Blue skin; a yellow lower jaw; a yellow belly that wraps round the body like a
# pelt, with blue patches of the body's own skin in it; a red three-pointed crest on the head, red spines down
# the back and one on the tail; fangs. The Pokédex speaks only of its jaws and fangs; the painted art gives the
# blue skin soft pale patches (thigh, foot, arm) and shades the yellow and the red flat.
# Palette: 0 a green (unused); 1 white; 2 3 4 5 the blues (5 the navy contour); 6 the red iris; 8 9 a b the reds
# (b the crest's dark contour and the pupil's ring); c d e pale yellow, yellow and its olive contour; f black.
SOURCE = "sources/black2-white2/0159-croconaw.spu"
BLUE, RED, YELLOW = [5, 4, 3], [11, 10, 9], [14, 13, 12]
SKIN = dict(finish=0.5, body=0.08)        # smooth skin of a reptile that swims: Squirtle's and Golduck's dials
MATERIALS = [
    dict(name="outline", shades=[15], finish=0.1, body=0),
    dict(name="aquatic skin", shades=BLUE, base=1, **SKIN),
    # the palest blue (2, a few pixels on the snout and one hand): the same skin at its most lit, in its own
    # row so it goes dark with the body (as Totodile's)
    dict(name="aquatic skin, lit patches", shades=BLUE + [2], base=1, **SKIN),
    # the yellow belly and lower jaw: pigment in the same skin; the olive contour is its darkest shade
    dict(name="aquatic skin, belly", shades=YELLOW, base=1, **SKIN),
    dict(name="aquatic skin, jaw", shades=YELLOW, base=1, **SKIN),
    # crest, back spines, tail spine
    dict(name="spines", shades=RED, base=1, finish=0.4, body=0),
    # the pale red streak up each point of the crest: the same spines at their most lit, in their own row so
    # they go dark with the rest
    dict(name="spines, lit edges", shades=RED + [8], base=1, finish=0.4, body=0),
    # the palette has no gray and its first color is a green, so the white's shade is the palest blue
    dict(name="claws and teeth", shades=[2, 1], base=1, finish=0.7, body=0.05),
    dict(name="eye (line art)", shades=[5, 4, 11, 6, 1], finish=0.9, body=0),
]
def to(name, colors): return {c: name for c in colors}
COLORS = {15: "outline", **to("aquatic skin", BLUE), 2: "aquatic skin, lit patches", **to("aquatic skin, belly", YELLOW), **to("spines", RED), 8: "spines, lit edges",
          1: "claws and teeth", 6: "eye (line art)"}
EYE = to("eye (line art)", [1, 4, 6, 11])
RULES = [
    dict(drawings=["head01"], colors=to("aquatic skin, jaw", YELLOW)),
    # the eye: white, its blue shade under the brow, red iris, dark red ring; drawn on the head and again on
    # the eyes drawing
    dict(view="front", drawings=["head01"], rect=[17, 19, 5, 3], colors=EYE),
    dict(view="front", drawings=["head01-eyes-open"], rect=[8, 3, 5, 3], colors=EYE),
    # from behind the white's shade under the brow is one navy pixel
    dict(view="back", drawings=["head01-eyes-open"], rect=[3, 3, 4, 3], colors={**EYE, 5: "eye (line art)"}),
    dict(view="back", drawings=["head01-eyes-open"], rect=[3, 6, 1, 1], colors=EYE),
]
