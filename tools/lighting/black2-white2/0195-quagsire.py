# Quagsire: a big salamander. Smooth blue skin that is "always slimy" (Crystal, Shield); the painted art
# puts small hard highlights on the head, the raised hand and the arm, and the sprite paints a white glint
# on the head, so the skin is the wetter Aquatic skin, as Wooper. Purple markings on its back, a dark
# teal fin down the back and across the tail (smaller on the female), bead eyes, the mouth shut.
SOURCE = "sources/black2-white2/0195-quagsire.spu"
# Palette: 1 black; 2 the skin's navy contour; 6 the shadowed sole of a foot (back view only); 7 8 the blue
# skin; 9 its pale lit patches and 10 the white glint in one of them; 11 the purple back markings and 12 the
# soft edge where purple meets blue; 3 4 5 the fin. 0 13 14 15 are used by nothing.
SKIN = dict(finish=0.5, body=0.08)        # smooth wet skin: Aquatic skin's dials (as Lapras, Wooper)
BLUE = [2, 6, 7, 8]
MATERIALS = [
    dict(name="outline", shades=[1], finish=0.1, body=0),
    # head, body, arms, feet, tail: the navy contour is its darkest shade; both views are mostly 7
    dict(name="aquatic skin", shades=BLUE, base=2, **SKIN),
    # the palest blue (under 1%): soft patches on the top of the head and the raised hand, the same skin at
    # its most lit. In their own row so they go dark with the body instead of staying pale as painted glints
    dict(name="aquatic skin, lit patches", shades=BLUE + [9], base=2, **SKIN),
    # the two white pixels in the head's lit patch: the wet glint the art paints there, again in its own
    # row so it darkens with the head (with white in the patches' row a lit hand went white in the cave)
    dict(name="aquatic skin, glint", shades=BLUE + [9, 10], base=2, **SKIN),
    # the purple on its back: pigment in the same skin, painted in one purple, so light mostly tints it; the
    # blue-violet is its soft edge where it meets the blue. (Given the navy contour as a darker shade, half of
    # each marking turned navy in plain daylight.)
    dict(name="aquatic skin, back markings", shades=[11, 12], base=0, **SKIN),
    # the fin down the back and across the tail: thin skin, painted dark and flat; the darkest teal is
    # its contour
    dict(name="fin", shades=[3, 4, 5], base=1, finish=0.3, body=0.15),
    dict(name="eye (line art)", shades=[1], finish=0.9, body=0),
]
def to(name, colors): return {c: name for c in colors}
EYE = "eye (line art)"
COLORS = {1: "outline", **to("aquatic skin", BLUE), 9: "aquatic skin, lit patches",
          10: "aquatic skin, glint",
          **to("aquatic skin, back markings", [11, 12]), **to("fin", [3, 4, 5])}
RULES = [
    # the eyes: one black pixel each (the head's own drawing and the drawing that blinks)
    dict(view="front", drawings=["head01"], rect=[8, 9, 1, 1], colors={1: EYE}),
    dict(view="front", drawings=["head01"], rect=[19, 10, 1, 1], colors={1: EYE}),
    dict(view="front", drawings=["head01-eyes-open"], colors={1: EYE}),
    # from behind one eye shows on the side of the head (that view's head is the drawing "r-arm01")
    dict(view="back", drawings=["r-arm01"], rect=[24, 11, 1, 1], colors={1: EYE}),
    dict(view="back", drawings=["r-arm01-eyes-open"], rect=[8, 3, 1, 1], colors={1: EYE}),
]
