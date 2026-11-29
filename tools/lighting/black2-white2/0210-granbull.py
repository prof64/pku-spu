# Granbull: a bulldog in a short lilac coat with a black collar and black wristbands, and the two heavy fangs
# of its lower jaw rising past its face (Silver: "Because its fangs are too heavy, it always keeps its head
# tilted down"). The painted art draws those fangs in the coat's own lilac and shades them, like every other
# part, flat and soft: the only highlights are on the nose, the eyes and the small stud on the collar. So the
# coat, fangs included, is matte Short fur, the black bands its markings. Nothing glows.
SOURCE = "sources/black2-white2/0210-granbull.spu"
SF = dict(finish=-0.2, body=0.05)         # Short fur (Snubbull, Pikachu, Growlithe's coat, Aipom)
LILAC = [2, 3, 4, 5, 6]
MATERIALS = [
    # black: the line, the lips, the lines between the toes
    dict(name="outline", shades=[11], finish=0.1, body=0),
    # the lilac coat: head, ears and their shaded insides, the jaw's two fangs, body, arms, legs, tail. Its dark
    # purple contour (2) is its darkest shade. The back view and the shaded half of the front are painted in 4,
    # the lit half of the front in 6
    dict(name="short fur", shades=LILAC, base=2, **SF),
    # the black collar and the two wristbands: dark slate, gray where the art lights them
    dict(name="short fur, collar and wristbands", shades=[12, 13], base=0, **SF),
    # the small pale studs at the ends of the collar's front (the art outlines one and paints a highlight on it)
    dict(name="collar stud", shades=[13, 14], base=0, finish=0.4, body=0),
    # the dark nose and its one painted glint: light only tints it
    dict(name="nose", shades=[], finish=0.25, body=0.08),
    # the small teeth of the upper jaw: white and its light gray
    dict(name="claws and teeth", shades=[14, 15], base=0, finish=0.7, body=0.05),
    # the inside of the mouth, seen between the lips
    dict(name="mouth", shades=[9, 8], base=1, finish=0.8, body=0),
    # white and its gray, the black pupil
    dict(name="eye (line art)", shades=[11, 14, 15], finish=0.9, body=0),
]
def to(name, colors): return {c: name for c in colors}
BANDS = "short fur, collar and wristbands"
COLORS = {11: "outline", **to("short fur", LILAC), **to(BANDS, [12, 13]), **to("mouth", [9, 8]),
          **to("eye (line art)", [14, 15])}
NOSE = to("nose", [11, 9, 15])
RULES = [
    # the front of the head: the pupils, the nose, and the teeth of the mouth
    dict(view="front", drawings=["head"], rect=[15, 12, 1, 1], colors={11: "eye (line art)"}),
    dict(view="front", drawings=["head"], rect=[24, 12, 1, 1], colors={11: "eye (line art)"}),
    dict(view="front", drawings=["head"], rect=[20, 12, 3, 2], colors=NOSE),
    dict(view="front", drawings=["head"], rect=[11, 16, 17, 3], colors=to("claws and teeth", [14, 15])),
    # the strips that lie over the eyes (closed, the lids are lines in the coat's dark purple)
    dict(drawings=["head-eyes-*"], rect=[4, 4, 1, 1], colors={11: "eye (line art)"}),
    dict(drawings=["head-eyes-*"], rect=[13, 4, 1, 1], colors={11: "eye (line art)"}),
    dict(drawings=["head-eyes-*"], rect=[9, 4, 3, 2], colors=NOSE),
    # the collar's two studs, one at each end of its front: the near one whole, the far one a sliver
    dict(drawings=["body-t"], rect=[11, 5, 2, 3], colors=to("collar stud", [13, 14])),
    dict(drawings=["body-t"], rect=[26, 5, 1, 3], colors=to("collar stud", [13, 14])),
]
