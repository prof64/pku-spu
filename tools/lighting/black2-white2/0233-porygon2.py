# Porygon2: Porygon rebuilt smooth and rounded, in the same two colors ("This upgraded version of PORYGON",
# Gold). No entry says what it is made of. Unlike Porygon's flat washes, the painted art puts a pale
# highlight patch on every part (head, chest, beak, both feet, the tail) and the sprite paints a small white
# glint on each, so Porygon's solid body gets a soft sheen here: finish 0.3 instead of 0.1, still below
# polished, with Porygon's trace of light through. Nothing glows.
SOURCE = "sources/black2-white2/0233-porygon2.spu"
BODY = dict(finish=0.1, body=0.05)
PINK = [4, 3, 2, 1]
BLUE = [10, 9, 8, 1]
BEHIND = ", seen from behind"
MATERIALS = [
    # black, and the softened line in dark maroon (5) and navy (11). As on Porygon those two are never a
    # fill: they draw the contour on the lit side. As the body's darkest shades the whole head sank to
    # dark maroon in a field
    dict(name="outline", shades=[15, 5, 11], finish=0.1, body=0),
    # head, neck and chest. The front is painted in the red-pink (3) with its shadow in 4; the back view
    # almost wholly in 4. No one base serves both: with 4 the front went dull maroon under the lamp, with
    # 3 the back came out a step too pale. So the back has its own row, same dials
    dict(name="solid body, pink", shades=PINK, base=1, **BODY),
    dict(name="solid body, pink" + BEHIND, shades=PINK, base=0, **BODY),
    # beak, the two feet, the belly band and the tail: the front in 9, the back in 10
    dict(name="solid body, blue", shades=BLUE, base=1, **BODY),
    dict(name="solid body, blue" + BEHIND, shades=[10, 9], base=0, **BODY),
    # the round eye: its white is drawn in pale gray (12), with a gray edge, the pupil and a catchlight;
    # the three gray pixels at the head's left edge are the far eye
    dict(name="eye (line art)", shades=[15, 14, 12, 1], finish=0.9, body=0),
]
def to(name, colors): return {c: name for c in colors}
EYE = "eye (line art)"
COLORS = {**to("outline", [15, 5, 11]), **to("solid body, pink", PINK), **to("solid body, blue", [10, 9, 8]),
          **to(EYE, [12, 14])}
RULES = [
    dict(view="back", colors={**to("solid body, pink" + BEHIND, PINK), **to("solid body, blue" + BEHIND, [10, 9])}),
    # the white glints on beak, feet and tail are the blue surface
    dict(view="front", drawings=["kuchi", "hand-*", "tail-a"], colors={1: "solid body, blue"}),
    dict(view="front", drawings=["head-a"], rect=[11, 14, 2, 1], colors={1: "solid body, blue"}),
    # the eye: pupil and catchlight
    dict(view="front", drawings=["head-a"], rect=[19, 10, 5, 6], colors=to(EYE, [15, 1])),
    dict(view="back", drawings=["atama"], rect=[15, 8, 4, 5], colors=to(EYE, [15, 1])),
    dict(drawings=["head-a-eyes-*", "atama-eyes-*"], colors=to(EYE, [15, 1])),
]
# the white glints stayed bright on a body gone dark (cave, sun behind) when left out of their rows
KEEP_TOP = ["solid body, pink", "solid body, pink" + BEHIND, "solid body, blue"]
