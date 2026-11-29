# Aipom: a monkey in a short purple coat with a cream face, belly and ear insides, and bare cream feet and a bare
# three-fingered hand on the end of its tail (Ruby: "AIPOM's tail ends in a hand-like appendage that can be
# cleverly manipulated"). No entry names any surface, and the painted art shades every part softly with no
# highlight anywhere but the eyes: all of it is matte, nothing glows.
SOURCE = "sources/black2-white2/0190-aipom.spu"
PURPLE = [5, 4, 3, 2]
CREAM = [10, 9, 8, 7]
SF = dict(finish=-0.2, body=0.05)         # Short fur (Mankey's limbs, Meowth's coat)
H = dict(finish=0.25, body=0.08)          # Hide: plain bare skin (Mankey's hands, feet and tail tip)
MATERIALS = [
    # black: the line, the lines between the spikes of the tuft, the closed eyes
    dict(name="outline", shades=[15], finish=0.1, body=0),
    # the purple coat: head, tuft, ear backs and rims, body, arms, legs and the tail's shaft. Its dark purple
    # contour (5) is its darkest shade. All of the back view and the front's body, limbs and ears are painted
    # in 4; the front of the head is painted lighter (2), its lit side
    dict(name="short fur", shades=PURPLE, base=1, **SF),
    # the cream face: flat pale cream with its shading down the right and under the eyes; the brown line of the
    # grin and under the left eye is its darkest shade
    dict(name="short fur, face", shades=CREAM, base=3, **SF),
    # the cream patch on the belly (front view only)
    dict(name="short fur, belly", shades=CREAM, base=3, **SF),
    # the cream inside each ear: the left one is painted in shadow, the right one lit
    dict(name="short fur, ear insides", shades=CREAM, base=2, **SF),
    # feet, and the hand on the tail (palm and three fingers): bare skin, smooth and matte
    dict(name="hide", shades=CREAM, base=2, **H),
    # the teeth of the grin: white with the palette's gray between them
    dict(name="claws and teeth", shades=[13, 1], base=1, finish=0.7, body=0.05),
    # white, the gray ring, the black pupil
    dict(name="eye (line art)", shades=[15, 13, 1], finish=0.9, body=0),
]
def to(name, colors): return {c: name for c in colors}
COLORS = {15: "outline", **to("short fur", PURPLE), **to("hide", CREAM), **to("eye (line art)", [13, 1])}
RULES = [
    # front head: the face, and the teeth (the only white and gray on the head itself)
    dict(view="front", drawings=["head", "head-female"],
         colors={**to("short fur, face", CREAM), **to("claws and teeth", [13, 1])}),
    # the strips that lie over the face: face around the eyes; open, their black is the pupils
    dict(view="front", drawings=["head-eyes-*", "head-female-eyes-*"], colors=to("short fur, face", CREAM)),
    dict(view="front", drawings=["head-eyes-open", "head-female-eyes-open"], colors={15: "eye (line art)"}),
    dict(view="front", drawings=["ear-l", "ear-r"], colors=to("short fur, ear insides", CREAM)),
    dict(view="front", drawings=["body"], colors=to("short fur, belly", CREAM)),
]
