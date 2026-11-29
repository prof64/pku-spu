SOURCE = "sources/black2-white2/0168-ariados.spu"
SHELL = [6, 5, 4, 3, 2]
STRIPE = "insect shell, stripes"
MATERIALS = [
    dict(name="outline", shades=[15, 14, 9, 5], finish=0.1, body=0),
    # head and abdomen: one hard red shell; its dark red contour colors are its darkest shades
    dict(name="insect shell", shades=SHELL, base=3, finish=0.45, body=0),
    # the black band round the abdomen and the spots behind it: pigment in the same shell, drawn black
    # with a gray sheen on its lit top
    dict(name=STRIPE, shades=[15, 14], base=0, finish=0.45, body=0),
    # legs and the two legs on the back: the yellow segments, with their brown contour
    dict(name="insect shell, limbs", shades=[9, 8, 7], base=1, finish=0.45, body=0),
    # the purple bands of the legs: pigment in the same shell
    dict(name="insect shell, limb bands", shades=[12, 11, 10], base=1, finish=0.45, body=0),
    # the horn and the two fangs
    dict(name="claws and teeth", shades=[14, 13, 1], base=1, finish=0.7, body=0.05),
    dict(name="eye (line art)", shades=[15, 12, 11, 10, 1], finish=0.9, body=0),
]
def to(name, colors): return {c: name for c in colors}
EYE = to("eye (line art)", [15, 12, 11, 10, 1])
COLORS = {15: "outline", **to("insect shell", SHELL), **to("insect shell, limbs", [9, 8, 7]),
          **to("insect shell, limb bands", [12, 11, 10]), **to("claws and teeth", [14, 13, 1])}
RULES = [
    # abdomen: black that touches neither the silhouette nor a leg is the band; its gray lit top goes with it
    dict(drawings=["body"], colors={14: STRIPE}, interior={15: (SHELL + [14], STRIPE)}),
    # eyes: purple with a black pupil and a white catchlight; from behind only the purple edge of one shows
    dict(drawings=["head-eyes-open"], rect=[5, 6, 4, 6], colors=EYE),
    dict(drawings=["head-eyes-open"], rect=[14, 7, 5, 5], colors=EYE),
    dict(view="back", drawings=["atama"], rect=[18, 7, 1, 2], colors=EYE),
    dict(drawings=["atama-eyes-open"], colors=EYE),
    # the dark line round the eye that faces the viewer (the lid's edge when it is shut)
    dict(drawings=["head-eyes-open", "head-eyes-closed"], rect=[13, 6, 6, 6], colors={5: "outline"}),
    # stray pixels: stay as drawn
    dict(view="front", drawings=["head"], rect=[10, 7, 1, 1], colors={9: "outline"}),
    dict(drawings=["syokkaku-moto"], colors={14: "outline"}),
]
