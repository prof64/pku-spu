# Hitmontop (it stands on its head): bare tan skin (Hide) on the head, arms, legs, tail and chest; the blue torso,
# feet and tail ball are that same skin in another color (spikes grow straight out of them); the point it spins on
# is a horn of keratin; white spikes on the feet and tail ball; white bandage wraps on the wrists and ankles.
SOURCE = "sources/black2-white2/0237-hitmontop.spu"
H = dict(finish=0.25, body=0.08)          # Hide: plain bare skin (the painted art shades it flat, no highlight)
CLOTH = dict(finish=-0.2, body=0)         # woven cloth: matte, a faint soft edge; solid (as Tyrogue's wraps)
SKIN = [5, 4, 3]
BLUE = [9, 8, 7, 6]
WHITE = [14, 13, 12, 1]
MATERIALS = [
    # black, and the dark blue strokes (9) between the turns of an ankle wrap seen from behind
    dict(name="outline", shades=[15, 9], finish=0.1, body=0),
    # the skin: its dark tan contour (5) is its darkest shade
    dict(name="hide", shades=SKIN, base=1, **H),
    # the palest pixels (2) on the brow, the near fist and a knee: the same skin at its most lit. In their own row
    # so they go dark with the body instead of staying pale as painted glints
    dict(name="hide, lit patches", shades=SKIN + [2], base=1, **H),
    # the blue torso, feet and tail ball: the same skin, blue; its slate contour (9) is its darkest shade
    dict(name="hide, blue parts", shades=BLUE, base=2, **H),
    # from behind they are painted a step darker: with the front's base the back went slate in daylight
    dict(name="hide, blue parts, seen from behind", shades=BLUE, base=1, **H),
    # the horn it spins on: "made from the same substance that generally forms fur and claws"
    dict(name="spines", shades=SKIN, base=1, finish=0.4, body=0),
    # the bandage wraps on the wrists and ankles: white with gray turns
    dict(name="cloth, bandages", shades=WHITE, base=2, **CLOTH),
    # the spikes on the feet and the tail ball: their dark gray contour (14) is their darkest shade
    dict(name="claws and teeth", shades=WHITE, base=2, finish=0.7, body=0.05),
    dict(name="eye (line art)", shades=[1], finish=0.9, body=0),
]
def to(name, colors): return {c: name for c in colors}
WRAP = to("cloth, bandages", WHITE)
COLORS = {15: "outline", **to("hide", SKIN), 2: "hide, lit patches", **to("hide, blue parts", BLUE),
          **to("claws and teeth", WHITE)}
RULES = [
    dict(view="back", colors=to("hide, blue parts, seen from behind", BLUE)),
    # the white glint in each eye
    dict(drawings=["head01", "head01-eyes-*"], colors={1: "eye (line art)"}),
    # the horn: the point under the head
    dict(view="front", drawings=["head01"], rect=[0, 22, 48, 8], colors=to("spines", SKIN)),
    dict(view="back", drawings=["head01"], rect=[0, 25, 48, 6], colors=to("spines", SKIN)),
    # the wraps share the spikes' white and grays. Wrists: the arms carry no spikes
    dict(drawings=["*-arm01"], colors=WRAP),
    # ankles: the wrap where the leg meets the foot
    dict(view="front", drawings=["l-leg01"], rect=[18, 11, 5, 5], colors=WRAP),
    dict(view="front", drawings=["r-leg01"], rect=[10, 12, 2, 3], colors=WRAP),
    # seen from behind the turns of the ankle wraps are drawn in the foot's dark blue: lines between the turns
    dict(view="back", drawings=["l-leg01"], rect=[6, 14, 3, 4], colors={**WRAP, 9: "outline"}),
    dict(view="back", drawings=["r-leg01"], rect=[24, 16, 3, 3], colors={**WRAP, 9: "outline"}),
]
