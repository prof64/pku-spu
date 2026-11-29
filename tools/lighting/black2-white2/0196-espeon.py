# Espeon: one lilac coat over the whole body, ears, cheek tufts and forked tail; dark blue ear insides; a red
# orb on the forehead. The Pokédex names the coat ("Its fur has the look and feel of velvet", Diamond/Pearl;
# "the fine hair that covers its body", Gold), and the painted art shades all of it flat and soft with no
# highlight: Short fur, the velvety row (as on Eevee and Jolteon). The orb is the one unusual surface: the art
# paints it red with a white catchlight, so it is a polished gem (Golduck's row). It gives off no light at
# rest: "The orb on its forehead glows when it uses psycho-power" (Diamond/Pearl) is about attacking.
SOURCE = "sources/black2-white2/0196-espeon.spu"
SHORT = dict(finish=-0.2, body=0.05)
FUR = [6, 5, 4, 3]
MATERIALS = [
    # black line and the nose; the lid of the shut eye is drawn in the coat's darkest color
    dict(name="outline", shades=[1, 6], finish=0.1, body=0),
    # the coat: its dark contour (6) is its darkest shade. The front view is painted in 4 with the face a
    # step lighter, the back view in 5
    dict(name="short fur", shades=FUR, base=2, **SHORT),
    # the legs on the far side, each painted in one flat dark color: the same coat in the body's shadow
    dict(name="short fur, far legs", shades=[6, 5], base=0, **SHORT),
    # inside the ears: dark navy with a blue streak
    dict(name="short fur, ear insides", shades=[8, 7], base=0, **SHORT),
    # the orb: a polished red stone with a painted white catchlight
    dict(name="gem, red", shades=[11, 10, 14], base=1, finish=1, body=0.6),
    # black pupil and lid, purple iris, gray and white
    dict(name="eye (line art)", shades=[1, 13, 15, 14], finish=0.9, body=0),
]
# the lightest lilac is the whole face and the top of the haunch: a shade, not a glint
KEEP_TOP = ["short fur"]
def to(name, colors): return {c: name for c in colors}
FAR, EAR, GEM, EYE = "short fur, far legs", "short fur, ear insides", "gem, red", "eye (line art)"
COLORS = {1: "outline", **to("short fur", FUR), **to(EAR, [8, 7]), **to(GEM, [11, 10]), **to(EYE, [13, 15, 14])}
RULES = [
    # the orb's catchlight
    dict(view="front", drawings=["head"], rect=[7, 8, 3, 4], colors={14: GEM}),
    # the eyes: the far one at the head's edge, the near one; on the head and on the strip that lies over it
    dict(view="front", drawings=["head"], rect=[4, 10, 2, 4], colors={1: EYE}),
    dict(view="front", drawings=["head"], rect=[10, 12, 5, 4], colors={1: EYE}),
    dict(view="front", drawings=["head-eyes-open"], rect=[2, 1, 2, 4], colors={1: EYE}),
    dict(view="front", drawings=["head-eyes-open"], rect=[8, 3, 5, 4], colors={1: EYE}),
    # shut, the near eye's lid is a drawn line
    dict(view="front", drawings=["head-eyes-closed"], rect=[8, 5, 5, 1], colors={6: "outline"}),
    # the far foreleg seen from behind
    dict(view="back", drawings=["leg-fl", "foot-fl"], colors={6: FAR}),
]
FLOODS = [
    # the far hind leg, and its top under the belly
    dict(view="front", drawing="leg-b", seeds=[[3, 3]], through=[6], colors={6: FAR}),
    dict(view="front", drawing="body", seeds=[[18, 14], [15, 15]], through=[6], colors={6: FAR}),
]
