# Marill: a round mouse in water-repellent fur (Crystal: "The fur on its body naturally repels water."), a white
# belly, red insides to the ears, and a thin black zigzag tail ending in an oil-filled ball. The painted art
# shades all of it softly, with broad pale patches and no hard highlight anywhere, so nothing is wet or
# polished. Nothing glows.
SOURCE = "sources/black2-white2/0183-marill.spu"
SHORT = dict(finish=-0.2, body=0.05)
MATERIALS = [
    # black line; the nose, the mouth line and the shut eyes' lashes are drawn in the coat's navy. The lighter
    # blues that soften those lines stay coat: as line they stayed pale on a face gone dark (sun behind)
    dict(name="outline", shades=[5, 9], finish=0.1, body=0),
    # the blue coat (head and body in one, ears, arms, feet, the ball of the tail): its navy contour is its
    # darkest shade. The front is painted in 6, the back in 8: the base is the blue between them. 15 is the
    # pale patch on the ears and the ball of the tail
    dict(name="short fur", shades=[9, 8, 7, 6, 15], base=2, **SHORT),
    # the white belly: the same coat, white, with the palette's gray as its shade
    dict(name="short fur, belly", shades=[3, 1], base=1, **SHORT),
    # the pale blue pixels blending the belly's rim into the coat: the belly's rim, which goes to the belly's gray
    # in shade (only tinted, they stayed pale dots on a belly gone gray with the sun behind)
    dict(name="short fur, belly edge", shades=[3, 11], base=1, **SHORT),
    # the red insides of the ears: bare skin (Azumarill, Silver: it "rolls up its elongated ears to prevent
    # their insides from getting wet", so they are not the water-repellent coat)
    dict(name="hide, ear insides", shades=[14, 13, 12], base=1, finish=0.25, body=0.08),
    # the thin black zigzag of the tail, with gray where its corners catch the light
    dict(name="short fur, tail cord", shades=[5, 4], base=0, **SHORT),
    # black, the navy reflection in its lower half, the white catchlight
    dict(name="eye (line art)", shades=[5, 9, 1], finish=0.9, body=0),
]
def to(name, colors): return {c: name for c in colors}
LINE, EYE, CORD = "outline", "eye (line art)", "short fur, tail cord"
COLORS = {5: LINE, **to("short fur", [9, 8, 7, 6, 15]), **to("short fur, belly", [3, 1]), 11: "short fur, belly edge",
          **to("hide, ear insides", [14, 13, 12]), 4: CORD}
RULES = [
    # the tail's cord is drawn in the outline's black; the navy softens it where it meets the body (back view)
    dict(drawings=["tail02", "image-11"], colors={5: CORD, 4: CORD, 9: LINE}),
    # the face: each eye is black with a navy lower half and a white catchlight (its blue corner pixels are coat)
    dict(view="front", drawings=["head02"], rect=[7, 9, 3, 4], colors=to(EYE, [5, 1, 9])),
    dict(view="front", drawings=["head02"], rect=[16, 9, 3, 4], colors=to(EYE, [5, 1, 9])),
    # the one-pixel nose and the smile
    dict(view="front", drawings=["head02"], rect=[11, 11, 1, 1], colors={9: LINE}),
    dict(view="front", drawings=["head02"], rect=[9, 13, 6, 1], colors={9: LINE}),
    # the same on the two drawings laid over the face; shut, the eyes are drawn lines
    dict(drawings=["head02-eyes-open"], rect=[2, 1, 3, 4], colors=to(EYE, [5, 1, 9])),
    dict(drawings=["head02-eyes-open"], rect=[11, 1, 3, 4], colors=to(EYE, [5, 1, 9])),
    dict(drawings=["head02-eyes-closed"], rect=[2, 2, 3, 3], colors={9: LINE}),
    dict(drawings=["head02-eyes-closed"], rect=[11, 2, 3, 2], colors={9: LINE}),
    dict(drawings=["head02-eyes-*"], rect=[6, 3, 1, 1], colors={9: LINE}),
    dict(drawings=["head02-eyes-*"], rect=[4, 5, 6, 1], colors={9: LINE}),
]
# the pale patch on the ears and the ball is few pixels: left out of the coat's shades it stayed pale on a body
# gone dark with the sun behind
KEEP_TOP = ["short fur"]
