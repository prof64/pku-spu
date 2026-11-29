# Crobat: bare skin all over (Hide, as Zubat and Golbat), four wings with a thin teal membrane on purple arms,
# purple on their outer side, a row of teeth, yellow eyes.
SOURCE = "sources/black2-white2/0169-crobat.spu"
PURPLE, TEAL = [5, 4, 3, 2], [10, 9]
MATERIALS = [
    # black, and the dark teal where it is a line one pixel wide across the pale part of a membrane: the fingers
    # under the skin. The wing is panels of skin stretched between them, so they are creases.
    dict(name="outline", shades=[15, 10], finish=0.1, body=0),
    # body, ears, feet, and the wing's arm and fingers along the teal membrane
    dict(name="hide", shades=PURPLE, base=1, finish=0.25, body=0.08),
    # the teal inner side of the wings
    dict(name="wing membrane", shades=TEAL, base=1, finish=0.3, body=0.3),
    # a wing seen from its purple outer side (the pictures with no teal in them): arm and membrane are drawn as
    # one purple sheet. Less light through than the teal side, as on Aerodactyl
    dict(name="wing membrane, outer side", shades=PURPLE, base=1, finish=0.3, body=0.2),
    # the teeth: white, and the two grays the gaps between them are drawn in
    dict(name="claws and teeth", shades=[14, 13, 1], base=2, finish=0.7, body=0.05),
    # yellow, its ochre corner and the red pupil
    dict(name="eye (line art)", shades=[7, 12, 11], finish=0.9, body=0),
]
def to(name, colors): return {c: name for c in colors}
COLORS = {15: "outline", **to("hide", PURPLE), **to("wing membrane", TEAL), **to("claws and teeth", [14, 13, 1]),
          **to("eye (line art)", [7, 12, 11])}
OUTER = to("wing membrane, outer side", PURPLE)
RULES = [
    dict(view="front", drawings=["tl-wings01-3", "tl-wings01-4", "br-wings01", "bl-wings01"], colors=OUTER),
    dict(view="back", drawings=["tr-wings01", "tr-wings01-3", "tr-wings01-4", "tl-wings01", "tl-wings01-2",
                                "image-15", "image-18"], colors=OUTER),
    # the finger lines drawn across the pale membrane
    dict(view="front", drawings=["tl-wings01", "tl-wings01-2"], thin_all={10: "outline"}),
    dict(view="back", drawings=["tr-wings01-2", "tl-wings01-4"], thin_all={10: "outline"}),
]
# the palest purple is the lit brow and the top of the wing arms: shading, not a glint (as on Golbat)
KEEP_TOP = ["hide"]
