# Sneasel: a weasel-cat in a short dark teal coat (the art shades it flat and soft, no highlight: Short fur,
# as on Meowth and Umbreon), a red feather for its left ear and three for a tail (matte Feathers), a yellow
# oval on the forehead and one on the chest (pigment in the coat: the art paints them flat, no highlight),
# and big white hooked claws (Black 2/White 2: "it makes its opponents flinch by suddenly showing the claws
# hidden in its paws"). No mouth inside is drawn; nothing glows.
# Colors: 1 black; 6 navy (the coat's contour, the mouth's line); 5 4 3 the teals; 2 a pale blue (two pixels
# of the eye); a 9 8 the feathers' reds; c b the ovals; f e d dark gray, gray, white (claws, eye).
SOURCE = "sources/black2-white2/0215-sneasel.spu"
SHORT = dict(finish=-0.2, body=0.05)
COAT = [6, 5, 4, 3]
MATERIALS = [
    # black; and, from behind, the navy contour (see the back view's coat)
    dict(name="outline", shades=[1, 6], finish=0.1, body=0),
    # the coat: the front view paints head, body and hands in the light teal (3), arms, legs and the far ear
    # in the dark teal (5). The shade between them is the base: with the light teal the legs went near black
    # in the field
    dict(name="short fur", shades=COAT, base=2, **SHORT),
    # the back view is painted a step darker, nearly all of it in the dark teal (5): the same coat with that
    # view's main shade as its base. There the navy is only the contour line; as the coat's darkest shade the
    # whole back of the head fell to navy in the field and under a lamp
    dict(name="short fur, seen from behind", shades=[5, 4, 3], base=0, **SHORT),
    # the yellow ovals on the forehead and chest: their gold edge is their darker shade
    dict(name="short fur, ovals", shades=[12, 11], base=1, **SHORT),
    # the ear feather and the three tail feathers; the dark red is their contour and the lines of the barbs
    dict(name="feathers", shades=[10, 9, 8], base=1, finish=-0.2, body=0.05),
    dict(name="claws and teeth", shades=[15, 14, 13], base=2, finish=0.7, body=0.05),
    # white, its gray and pale blue, the red iris, the black lashes and pupil, the navy at the lashes' ends
    # (closed: the lid's lines)
    dict(name="eye (line art)", shades=[1, 6, 9, 8, 14, 13, 2], finish=0.9, body=0),
]
def to(name, colors): return {c: name for c in colors}
EYE = "eye (line art)"
COLORS = {1: "outline", **to("short fur", COAT), **to("short fur, ovals", [12, 11]), **to("feathers", [10, 9, 8]),
          **to("claws and teeth", [15, 14, 13]), 2: EYE}
RULES = [
    dict(view="back", colors={**to("short fur, seen from behind", [5, 4, 3]), 6: "outline"}),
    # the far eye, on the head's edge: a lash, gray, the red iris, white
    dict(view="front", drawings=["head"], rect=[6, 11, 2, 3], colors=to(EYE, [1, 14, 9, 13])),
    dict(view="front", drawings=["head-eyes-*"], rect=[2, 3, 2, 3], colors=to(EYE, [1, 14, 9, 13])),
    # the near eye
    dict(view="front", drawings=["head"], rect=[14, 10, 8, 6], colors=to(EYE, [1, 6, 14, 13, 9, 8, 2])),
    dict(view="front", drawings=["head-eyes-*"], rect=[10, 2, 8, 6], colors=to(EYE, [1, 6, 14, 13, 9, 8, 2])),
    # from behind: the one eye in profile, on the strip that lies over the head
    dict(view="back", drawings=["head-eyes-*"], rect=[1, 3, 6, 7], colors=to(EYE, [1, 14, 13, 9])),
]
