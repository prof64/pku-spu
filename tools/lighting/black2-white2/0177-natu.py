# Natu: a small round bird. Green plumage all over the ball of a body, a yellow patch at the root of each
# stubby wing, the wing itself black with red bars, a red crest feather and red tail feathers (all matte
# Feathers: the painted art shades every one of them softly, with no highlight), a horny yellow beak,
# bare red legs, white claws.
# Colors: 15 black; 5 4 3 2 the greens; 8 7 6 the yellows (beak, and the wing's root); 11 10 9 the reds
# (crest, tail, wing bars, legs); 12 1 light gray and white (claws, eyes).
SOURCE = "sources/black2-white2/0177-natu.spu"
F = dict(finish=-0.2, body=0.05)          # Feathers
MATERIALS = [
    dict(name="outline", shades=[15], finish=0.1, body=0),
    # the green ball. Its dark green contour is its darkest shade; most of it, both views, is the mid green (3).
    dict(name="feathers", shades=[5, 4, 3, 2], base=2, **F),
    # the yellow patch at the root of the wing
    dict(name="feathers, yellow", shades=[8, 7, 6], base=1, **F),
    # crest feather, tail feathers and the red bars of the wing: one red
    dict(name="feathers, red", shades=[11, 10, 9], base=1, **F),
    # the black of the wing between the red bars: pigment in the plumage, drawn black, so light only tints it
    dict(name="feathers, black bars", shades=[], **F),
    dict(name="beak", shades=[8, 7, 6], base=1, finish=0.4, body=0.05),
    dict(name="dry hide, legs", shades=[11, 10, 9], base=1, finish=0.05, body=0.03),
    dict(name="claws and teeth", shades=[12, 1], base=1, finish=0.7, body=0.05),
    # white, gray catchlight, pupil, and the dark green lid line drawn round the eye
    dict(name="eye (line art)", shades=[15, 5, 12, 1], finish=0.9, body=0),
]
def to(name, colors): return {c: name for c in colors}
LINE, RED, YELLOW, BARS, BEAK, LEGS, CLAWS, EYE = (
    "outline", "feathers, red", "feathers, yellow", "feathers, black bars", "beak", "dry hide, legs",
    "claws and teeth", "eye (line art)")
COLORS = {15: LINE, **to("feathers", [5, 4, 3, 2]), **to(BEAK, [8, 7, 6]), **to(RED, [11, 10, 9]),
          **to(CLAWS, [12, 1])}

def eye(rect, colors, dx=5, dy=8):
    """A rule for the front head, given once for the head and for the eye drawings laid over it."""
    return [dict(view="front", drawings=["head01"], rect=rect, colors=to(EYE, colors)),
            dict(view="front", drawings=["head01-eyes-open"], rect=[rect[0]-dx, rect[1]-dy, rect[2], rect[3]], colors=to(EYE, colors))]

RULES = [
    # the wing: yellow at its root, then black with red bars. Black wholly inside the wing is the bars' pigment.
    dict(drawings=["l-arm01"], colors=to(YELLOW, [8, 7, 6]), interior={15: ([6, 7, 8, 9, 10, 11], BARS)}),
    # legs and toes: bare skin
    dict(drawings=["*-foot01"], colors=to(LEGS, [11, 10, 9])),
    # the far eye at the head's left edge, and the near eye: lid line, white, pupil, catchlight
    *eye([6, 9, 2, 3], [1, 15, 5]),
    *eye([12, 11, 8, 3], [5, 1, 15, 12]),
    *eye([15, 14, 2, 1], [15]),
    # eyes closed: the lids are black lines with dark green ends
    dict(view="front", drawings=["head01-eyes-closed"], rect=[0, 1, 1, 2], colors=to(EYE, [15])),
    dict(view="front", drawings=["head01-eyes-closed"], rect=[1, 3, 2, 1], colors=to(EYE, [15, 5])),
    dict(view="front", drawings=["head01-eyes-closed"], rect=[7, 4, 8, 3], colors=to(EYE, [15, 5])),
]
