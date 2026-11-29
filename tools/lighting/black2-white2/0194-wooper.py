# Wooper: an axolotl-like amphibian. Smooth blue skin under a slimy film ("it covers its body with a poisonous
# film that keeps its skin from dehydrating", Black 2/White 2); the painted art puts a pale wet patch with a
# small hard highlight on the head, so the skin is the wetter Aquatic skin. Dark blue belly stripes, branching
# mauve gills the art paints flat, a small open mouth, black bead eyes.
SOURCE = "sources/black2-white2/0194-wooper.spu"
# Palette: 3 4 5 6 the blue skin (3 is its contour and the belly stripes); 8 9 10 11 the gills (11 their
# contour, and the dark rim of the open mouth); 12 13 the inside of the mouth and the tongue; 14 black;
# 15 white (the eyes' catchlights). 0 1 2 7 are used by nothing.
SKIN = dict(finish=0.5, body=0.08)        # smooth wet skin: Aquatic skin's dials (as Lapras)
BLUE = [3, 4, 5, 6]
GILL = [11, 10, 9, 8]
MATERIALS = [
    dict(name="outline", shades=[14], finish=0.1, body=0),
    # head, body, feet, tail: the dark blue contour is its darkest shade. The front view paints the head in the
    # light blue (6), the back view paints everything in the mid blue (4): the base is the step between
    dict(name="aquatic skin", shades=BLUE, base=2, **SKIN),
    # the three dark stripes on the belly: pigment, painted in one color, so light only tints them
    dict(name="aquatic skin, stripes", shades=[3], base=0, **SKIN),
    # the branching gills: thin soft skin, painted flat in the art with no highlight; the dark purple is
    # their contour and most of each thin branch
    dict(name="frog skin, gills", shades=GILL, base=2, finish=0.3, body=0.1),
    # the open mouth (front view): dark rim, red inside, the tongue lighter
    dict(name="mouth", shades=[11, 12, 13], base=1, finish=0.8, body=0),
    dict(name="eye (line art)", shades=[14, 15], finish=0.9, body=0),
]
def to(name, colors): return {c: name for c in colors}
COLORS = {14: "outline", **to("aquatic skin", BLUE), **to("frog skin, gills", GILL), **to("mouth", [12, 13])}
EYE = to("eye (line art)", [14, 15])
RULES = [
    dict(drawings=["mouth"], colors=to("mouth", [11, 12, 13])),
    # the belly stripes, front view only (the contour down the body's left side is outside this box)
    dict(view="front", drawings=["body"], rect=[6, 4, 4, 6], colors={3: "aquatic skin, stripes"}),
    # the eyes: a black bead with a white catchlight. The mid-blue ring round each is skin.
    dict(view="front", drawings=["head", "head-female"], rect=[26, 7, 2, 2], colors=EYE),
    dict(view="front", drawings=["head", "head-female"], rect=[16, 9, 2, 2], colors=EYE),
    dict(drawings=["head-eyes-open", "head-female-eyes-open"], colors=EYE),
]
