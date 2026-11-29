# Sentret: a tan coat the painted art shades flat and soft, with no highlight anywhere (even the eyes are
# two plain black dashes). No Pokédex entry describes the coat; the tail is "supple ... well muscled and
# firm to the touch" (Scarlet), so it is the same sleek coat, not a brush. Everything is Short fur, matte,
# as on Rattata and Pikachu; each marking (dark ears and tail bands, the cream belly ring, the pink inside
# of the ears) is its own row with the coat's dials. Nothing glows.
SOURCE = "sources/black2-white2/0161-sentret.spu"
SHORT = dict(finish=-0.2, body=0.05)
MATERIALS = [
    # black line; the mouth line, the shut eyes' lid lines and one dark pixel under the body
    dict(name="outline", shades=[15, 9, 7, 6], finish=0.1, body=0),
    # the tan coat: head and body (one ball), arms, feet, the light bands of the tail. Its dark-brown
    # contour is its darkest shade. The front is painted in 3, the whole back view in 4: with 4 as the
    # base the broad flat back broke into dark specks in daylight, with 3 both views stay even
    dict(name="short fur", shades=[8, 7, 6, 5, 4, 3, 2], base=5, **SHORT),
    # the dark brown backs of the ears and the dark bands of the tail
    dict(name="short fur, ears and stripes", shades=[8, 7, 6], base=1, **SHORT),
    # the cream ring on the belly: white with a gray shade
    dict(name="short fur, belly ring", shades=[13, 1], base=1, **SHORT),
    # the pink inside of the ears, with its dark upper edge
    dict(name="short fur, ear insides", shades=[9, 11, 10], base=2, **SHORT),
    # the pink pads under the hind feet, seen from behind
    dict(name="hide, paw pads", shades=[10, 12], base=0, finish=0.25, body=0.08),
    dict(name="mouth", shades=[9, 11], base=1, finish=0.8, body=0),
    # two black dashes
    dict(name="eye (line art)", shades=[15], finish=0.9, body=0),
]
# the palest tan is the broad soft light on the top of the head and on each tail band: a shade, not a
# glint (left out of the row it sat gray on the head under the lamp)
KEEP_TOP = ["short fur"]
def to(name, colors): return {c: name for c in colors}
COAT, DARK, EYE = "short fur", "short fur, ears and stripes", "eye (line art)"
COLORS = {15: "outline", **to(COAT, [8, 7, 6, 5, 4, 3, 2]), **to("short fur, belly ring", [13, 1]),
          **to("short fur, ear insides", [9, 11, 10]), 12: "hide, paw pads"}
RULES = [
    # the ears: dark brown outside and around the rim
    dict(drawings=["*-ear01"], colors=to(DARK, [8, 7, 6])),
    # the tail: every dark brown is a band, except where it is plainly the contour of a light band
    dict(drawings=["tail01"], colors=to(DARK, [8, 7, 6])),
    dict(view="back", drawings=["tail01"], rect=[5, 4, 5, 6], colors=to(COAT, [7, 6])),
    dict(view="back", drawings=["tail01"], rect=[25, 23, 1, 1], colors=to(COAT, [7])),
    dict(view="back", drawings=["tail01"], rect=[26, 24, 1, 1], colors=to(COAT, [7])),
    dict(view="back", drawings=["tail01"], rect=[27, 25, 1, 2], colors=to(COAT, [7])),
    dict(view="back", drawings=["tail01"], rect=[11, 33, 1, 1], colors=to(COAT, [7])),
    dict(view="front", drawings=["tail01"], rect=[5, 21, 2, 1], colors=to(COAT, [8, 7])),
    dict(view="front", drawings=["tail01"], rect=[5, 22, 1, 4], colors=to(COAT, [7])),
    dict(view="front", drawings=["tail01"], rect=[6, 27, 1, 1], colors=to(COAT, [7])),
    dict(view="front", drawings=["tail01"], rect=[7, 28, 1, 1], colors=to(COAT, [7])),
    dict(view="front", drawings=["tail01"], rect=[9, 29, 5, 1], colors=to(COAT, [7])),
    dict(view="front", drawings=["tail01"], rect=[26, 13, 1, 1], colors=to(COAT, [6])),
    # the pink pads on the hind feet (back view)
    dict(view="back", drawings=["*-leg01"], colors=to("hide, paw pads", [10, 12])),
    # the head: the dark pixel under the body is line
    dict(view="front", drawings=["head01"], colors={9: "outline"}),
    # the mouth: dark red inside under its darkest pixel; the brown strokes around it are drawn line
    dict(view="front", drawings=["head01"], rect=[13, 9, 4, 3], colors={**to("mouth", [9, 11]), **to("outline", [7, 6])}),
    # the eyes, open (shut, they are lid lines)
    dict(view="front", drawings=["head01"], rect=[13, 7, 6, 2], colors={15: EYE}),
    dict(view="front", drawings=["head01-eyes-open"], rect=[7, 3, 6, 2], colors={15: EYE}),
    dict(view="front", drawings=["head01-eyes-closed"], rect=[6, 4, 8, 1], colors=to("outline", [7, 9])),
]
