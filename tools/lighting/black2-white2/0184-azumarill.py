# Azumarill: the same water-repellent coat as Marill, grown into an egg-shaped rabbit: a white belly with a wavy
# top and white bubble spots above it (Crystal: "The bubble-like pattern on its stomach helps it camouflage
# itself when it's in the water."), long ears with red insides, a black zigzag tail ending in a blue ball. The
# painted art shades all of it flat and soft with no hard highlight, so nothing is wet or polished. Nothing glows.
SOURCE = "sources/black2-white2/0184-azumarill.spu"
SHORT = dict(finish=-0.2, body=0.05)
MATERIALS = [
    # black line; the mouth line and the shut eyes' lashes are drawn in the coat's navy. The lighter blue that
    # softens those lines, and the one-pixel nose drawn in it, stay coat (as on Marill)
    dict(name="outline", shades=[5, 9], finish=0.1, body=0),
    # the blue coat (body, ears, arms, feet, the ball of the tail): its navy contour is its darkest shade. The
    # front is painted in 6, the back in 8: the base is the blue between them. 10 is the pale patch on the ball
    # of the tail (one pixel here; Marill's coat has the same pale blue on its ears and ball)
    dict(name="short fur", shades=[9, 8, 7, 6, 10], base=2, **SHORT),
    # the white belly: the same coat, white; nearly all of it is painted in the gray, its wavy top in white
    dict(name="short fur, belly", shades=[3, 2, 1], base=0, **SHORT),
    # the bubble spots: white from the front, the belly's gray from behind
    dict(name="short fur, spots", shades=[3, 1], base=0, **SHORT),
    # the pale blue pixels blending a spot or the belly's rim into the coat: only tinted
    dict(name="short fur, belly and spot edges", shades=[], **SHORT),
    # the red insides of the ears: bare skin (Silver: it "rolls up its elongated ears to prevent their insides
    # from getting wet", so they are not the water-repellent coat)
    dict(name="hide, ear insides", shades=[14, 13, 12], base=0, finish=0.25, body=0.08),
    # the black zigzag of the tail
    dict(name="short fur, tail cord", shades=[5, 4], base=0, **SHORT),
    # the open mouth: dark red inside, the lighter tongue
    dict(name="mouth", shades=[14, 13, 12], base=0, finish=0.8, body=0),
    # black, a navy reflection, the white catchlight
    dict(name="eye (line art)", shades=[5, 9, 1], finish=0.9, body=0),
]
def to(name, colors): return {c: name for c in colors}
LINE, EYE, CORD, EDGE = "outline", "eye (line art)", "short fur, tail cord", "short fur, belly and spot edges"
COLORS = {5: LINE, **to("short fur", [9, 8, 7, 6, 10]), **to("short fur, belly", [3, 2]), 1: "short fur, spots",
          15: EDGE, **to("hide, ear insides", [14, 13, 12]), 4: CORD}
RULES = [
    # the three pieces of the tail's zigzag are drawn in the outline's black
    dict(drawings=["o1*", "o2*", "o3*"], colors={5: CORD, 4: CORD}),
    # front: the pale blue round each spot; the white of the belly's wavy top
    dict(view="front", drawings=["body-a"], colors={10: EDGE}),
    dict(view="front", drawings=["body-a"], rect=[8, 26, 13, 3], colors={1: "short fur, belly"}),
    # back: the spots are painted in the belly's gray; the belly starts under them
    dict(view="back", drawings=["body"], rect=[0, 19, 40, 7], colors={3: "short fur, spots"}),
    # the face: each eye is black with a navy reflection and a white catchlight (its blue corner pixels are coat)
    dict(view="front", drawings=["body-a"], rect=[13, 7, 3, 4], colors=to(EYE, [5, 1, 9])),
    dict(view="front", drawings=["body-a"], rect=[22, 8, 3, 4], colors=to(EYE, [5, 1, 9])),
    # the open mouth and the line drawn round it
    dict(view="front", drawings=["body-a"], rect=[14, 12, 8, 4], colors={9: LINE}),
    dict(view="front", drawings=["body-a"], rect=[16, 13, 4, 3], colors=to("mouth", [14, 13, 12])),
    # the same eyes on the two drawings laid over the face; shut, they are drawn lines
    dict(drawings=["body-a-eyes-open"], rect=[2, 2, 2, 4], colors=to(EYE, [5, 1, 9])),
    dict(drawings=["body-a-eyes-open"], rect=[11, 3, 3, 4], colors=to(EYE, [5, 1, 9])),
    dict(drawings=["body-a-eyes-closed"], rect=[10, 5, 4, 2], colors={9: LINE}),
]
# the belly's white top is few pixels but it is the belly's own lit color: it must darken with the belly
KEEP_TOP = ["short fur, belly", "short fur"]
