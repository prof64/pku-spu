# Politoed: a frog. Green skin (frog skin, as Poliwag's line); a yellow belly patch with the green swirl in it; a
# yellow throat, hands and toes, which are its own skin; pink cheeks; one long curled blue hair on its head.
# The painted art shades all of it flat and soft, no highlight: the line's faint sheen, not a wet one.
# Colors: 15 black; 9 8 7 6 the greens; 4 3 the yellows and 5 their brown contour; 12 11 10 the cheeks' reds and
# pink (12 also the iris); 2 the hair's blue and 14 its gray shade (14 also the far eye's shaded white);
# 1 13 the eyes' white and gray (1 also two glints on the toes).
SOURCE = "sources/black2-white2/0186-politoed.spu"
SKIN = dict(finish=0.3, body=0.1)
MATERIALS = [
    # black; and the yellow parts' brown contour. The yellows have no step down to that brown: as their darkest
    # shade it turned the throat's and the hands' shaded halves muddy brown in a field
    dict(name="outline", shades=[15, 5], finish=0.1, body=0),
    # the green skin: the dark green contour (9) is its darkest shade. The front is painted in 7, the back almost
    # wholly in 8, and there is no shade between: with 8 the face came out a step dark under a lamp and the back
    # banded dark in the cave; with 7 both views stay as painted
    dict(name="frog skin", shades=[9, 8, 7, 6], base=2, **SKIN),
    # the yellow belly patch, throat, hands and toes: yellow where the art lights them, tan where it shades them,
    # about half each, and tan from behind. The base is the tan: with the yellow, every tan half went dull brown
    # in a field
    dict(name="frog skin, belly", shades=[4, 3], base=0, **SKIN),
    # the green swirl in the belly: color in the belly, never a bump
    dict(name="frog skin, belly swirl", shades=[8, 7], base=1, **SKIN),
    dict(name="frog skin, throat", shades=[4, 3], base=0, **SKIN),
    dict(name="frog skin, hands and toes", shades=[4, 3], base=0, **SKIN),
    # two white pixels painted on the front foot's toes: the same skin, so they darken with it
    dict(name="frog skin, toes, highlight", shades=[4, 3, 1], base=2, **SKIN),
    # the cheek: pink, with its orange and red rim. From behind it is painted mostly in the orange
    dict(name="frog skin, cheeks", shades=[12, 11, 10], base=1, **SKIN),
    # "the curled hair on Politoed's head" (Ruby): one smooth hair, painted flat (the dials of Whiskers)
    dict(name="hair", shades=[14, 2], base=1, finish=0.1, body=0.05),
    dict(name="eye (line art)", shades=[15, 14, 13, 12, 1], finish=0.9, body=0),
]
def to(name, colors): return {c: name for c in colors}
COLORS = {15: "outline", 5: "outline", **to("frog skin", [9, 8, 7, 6]), **to("frog skin, hands and toes", [4, 3]),
          1: "frog skin, toes, highlight", **to("frog skin, cheeks", [12, 11, 10]), **to("hair", [14, 2]),
          13: "eye (line art)"}
EYE = to("eye (line art)", [15, 14, 13, 12, 1])
HEADS = ["head-a", "head-a-female", "foot-l-a", "foot-l-a-female"]     # "foot-l-a" is the head without its throat
RULES = [
    # the belly patch, and its edge seen from behind
    dict(drawings=["body-a", "foot2-r"], colors=to("frog skin, belly", [4, 3])),
    dict(drawings=[*HEADS, "head-a-2", "atama"], colors=to("frog skin, throat", [4, 3])),
    # the eyes: the near one (white, black pupil, red iris, gray glint) and the far one at the head's edge.
    # Shut, the lids are skin
    dict(view="front", drawings=HEADS, rect=[21, 10, 7, 6], colors=EYE),
    dict(view="front", drawings=HEADS, rect=[7, 9, 4, 4], colors=EYE),
    dict(drawings=["*-eyes-open"], colors=EYE),
]
FLOODS = [
    # the swirl: the green inside the yellow patch
    dict(view="front", drawing="body-a", seeds=[[8, 14]], through=[7], colors={7: "frog skin, belly swirl"}),
]
