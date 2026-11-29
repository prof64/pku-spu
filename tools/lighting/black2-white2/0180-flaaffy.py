# Flaaffy: bare pink skin ("rubbery, nonconductive patches of skin", Black 2/White 2) with white wool left on
# the head and round the neck, black-striped ears and tail, white hoof tips, and a blue ball at the tail's tip.
# The painted art shades skin and wool flat and soft; only the ball has a hard highlight. The ball is not lit
# at rest (Black/White: "If its coat becomes fully charged with electricity, its tail lights up").
SOURCE = "sources/black2-white2/0180-flaaffy.spu"
H = dict(finish=0.25, body=0.08)
MATERIALS = [
    # black line; the wool's gray-violet contour and the lines between its lobes
    dict(name="outline", shades=[15, 5, 4], finish=0.1, body=0),
    # the wool on the head and neck: large-area fur, as on Mareep. Its contour colors are line (white wool with
    # them as shades goes gray). The front is painted white and the back gray, and no one base suits both: with
    # the pale blue-white as base the back went dark gray in daylight, with the gray the front lost its white.
    # So the wool seen from behind is its own row, with the gray it is painted in as base
    dict(name="fur", shades=[3, 2, 1], base=1, finish=-0.1, body=0.05),
    dict(name="fur, from behind", shades=[3, 2, 1], base=0, finish=-0.1, body=0.05),
    # the bare pink skin: its dark red contour is its darkest shade. The back is painted in 8, the front in 7 and 8
    dict(name="hide", shades=[10, 9, 8, 7, 6], base=2, **H),
    # the black bands on the ears and tail, and the thin stalk under the ball: dark gray, paler where lit
    dict(name="hide, black stripes", shades=[5, 4, 3], base=0, **H),
    # the white tips of the feet: hard horn, with the wool's gray-violet as its shade
    dict(name="hooves", shades=[4, 1], base=1, finish=0.7, body=0.05),
    # the ball at the tail's tip, with its painted white highlights
    dict(name="light organ", shades=[13, 12, 11, 1], base=1, finish=0.5, body=0.5),
    dict(name="eye (line art)", shades=[15, 5, 1], finish=0.9, body=0),
]
def to(name, colors): return {c: name for c in colors}
STRIPES = "hide, black stripes"
COLORS = {15: "outline", 5: "outline", 4: "outline", **to("fur", [3, 2, 1]), **to("hide", [10, 9, 8, 7, 6]),
          **to("light organ", [13, 12, 11])}
EYE = to("eye (line art)", [15, 5, 1])
RULES = [
    dict(view="back", colors=to("fur, from behind", [3, 2, 1])),
    # the ears, front view: the black tip and band of the left one, the bands and lit black tip of the right one
    dict(view="front", drawings=["head-a"], rect=[5, 16, 3, 3], colors=to(STRIPES, [5, 4])),
    dict(view="front", drawings=["head-a"], rect=[18, 17, 8, 5], colors=to(STRIPES, [5, 4])),
    dict(view="front", drawings=["head-a"], rect=[24, 19, 1, 1], colors={3: STRIPES}),
    # the same pixels in the eye drawings (they sit 1 right, 11 down of the head's)
    dict(drawings=["head-a-eyes-*"], rect=[4, 5, 3, 3], colors=to(STRIPES, [5, 4])),
    dict(drawings=["head-a-eyes-*"], rect=[17, 8, 3, 3], colors={5: STRIPES}),
    # the eyes: white, black and a dark gray corner pixel
    dict(view="front", drawings=["head-a"], rect=[8, 19, 2, 2], colors=EYE),
    dict(view="front", drawings=["head-a"], rect=[15, 20, 2, 2], colors=EYE),
    dict(drawings=["head-a-eyes-open"], rect=[7, 8, 2, 2], colors=EYE),
    dict(drawings=["head-a-eyes-open"], rect=[14, 9, 2, 2], colors=EYE),
    # the ears seen from behind
    dict(view="back", drawings=["atama"], rect=[4, 9, 3, 3], colors=to(STRIPES, [5, 4])),
    dict(view="back", drawings=["atama"], rect=[20, 10, 8, 5], colors=to(STRIPES, [5, 4])),
    # the tail: its black bands and the stalk under the ball
    dict(drawings=["tail-a", "image-12", "o"], colors=to(STRIPES, [5, 4])),
    # the ball's white highlights
    dict(drawings=["tail-ball-a", "image-12", "tama"], colors={1: "light organ"}),
    # the white tips of the feet and their gray shade
    dict(drawings=["foot-*", "image-13"], colors=to("hooves", [4, 1])),
]
KEEP_TOP = ["light organ"]
