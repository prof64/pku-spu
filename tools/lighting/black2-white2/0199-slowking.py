# Slowking: the same plain bare skin as Slowpoke and Slowbro (the official art paints it flat, no highlight
# anywhere), a cream muzzle and ribbed cream belly, a red and white frill round the neck, and the Shellder
# biting its head: "this POKéMON apparently forgets everything it has learned if the SHELLDER on its head
# comes off" (Ruby). The shell is painted dull gray; the red gem set in it is the one polished thing
# (a round red stone with a white catchlight in the art). Nothing gives off light.
SOURCE = "sources/black2-white2/0199-slowking.spu"
# Palette: 1 black; 4 6 5 7 the pink skin, dark to light (4 and 5 are also the gem); 8 9 10 cream (muzzle
# and belly); 13 3 2 the frill's red; 11 12 14 the shell's grays; 14 15 the frill's white; 15 white (eyes,
# teeth, claws, the gem's catchlight); 11 12 14 also shade the claws. The unused first color is a green,
# so no white takes it.
PINK = [4, 6, 5, 7]
CREAM = [8, 9, 10]
RED = [13, 3, 2]
SHELL = [11, 12, 14]
MATERIALS = [
    # black line; one dark gray pixel softens it under the chin
    dict(name="outline", shades=[1, 11], finish=0.1, body=0),
    # body, arms, legs and tail: the dark red contour is its darkest shade; most of it, both views, is 5
    dict(name="hide", shades=PINK, base=2, finish=0.25, body=0.08),
    # the cream muzzle: the same skin, paler. Its upper lip is painted in the lightest cream and the jaw under
    # it in the middle one, which is the base (as on Slowpoke and Slowbro): with the lightest as base the
    # whole muzzle fell to ochre in the field
    dict(name="hide, muzzle", shades=CREAM, base=1, finish=0.25, body=0.08),
    # the cream belly; its ribs are drawn a step darker than the skin around them and stay its own shades
    dict(name="hide, belly", shades=CREAM, base=1, finish=0.25, body=0.08),
    # the frill round the neck: the same skin in red and white sections, each its own row
    dict(name="hide, frill red", shades=RED, base=1, finish=0.25, body=0.08),
    dict(name="hide, frill white", shades=[12, 14, 15], base=1, finish=0.25, body=0.08),
    # the Shellder: a spiral shell with horns and spikes, as on Slowbro. The black lines between its whorls
    # stay outline: each whorl bulges on its own
    dict(name="hard shell", shades=SHELL, base=1, finish=0.2, body=0),
    # the red gem set in the front of the shell: polished (Golduck's row). Its white catchlight is painted and
    # is not one of its shades: with white in the row the whole gem washed out to pale pink under the lamp
    dict(name="gem, red", shades=[4, 5], base=1, finish=1, body=0.6),
    # the two teeth under the upper lip and the claws; their contour is drawn in dark gray
    dict(name="claws and teeth", shades=[11, 12, 14, 15], base=3, finish=0.7, body=0.05),
    dict(name="eye (line art)", shades=[1, 14, 15], finish=0.9, body=0),
]
def to(name, colors): return {c: name for c in colors}
COLORS = {1: "outline", **to("hide", PINK), **to("hide, belly", CREAM), **to("hard shell", SHELL),
          **to("hide, frill red", RED), 15: "claws and teeth"}
EYE = to("eye (line art)", [1, 14, 15])
TOOTH = to("claws and teeth", [11, 15])
CLAW = to("claws and teeth", [11, 12, 14, 15])
RULES = [
    # the head: its cream is the muzzle
    dict(drawings=["head", "head-eyes-*"], colors=to("hide, muzzle", CREAM)),
    # the gem in the shell
    dict(view="front", drawings=["head"], rect=[22, 9, 5, 4], colors=to("gem, red", [4, 5, 15])),
    # Slowking's eyes: whites, their gray edge, the pupils (on the head and on the eye drawings over it)
    dict(view="front", drawings=["head"], rect=[12, 23, 3, 4], colors=EYE),
    dict(view="front", drawings=["head"], rect=[19, 25, 4, 6], colors=EYE),
    dict(view="front", drawings=["head-eyes-open"], rect=[3, 0, 3, 4], colors=EYE),
    dict(view="front", drawings=["head-eyes-open"], rect=[10, 2, 4, 6], colors=EYE),
    # its two teeth, each white with a gray shade
    dict(view="front", drawings=["head"], rect=[9, 31, 1, 2], colors=TOOTH),
    dict(view="front", drawings=["head"], rect=[18, 35, 2, 1], colors=TOOTH),
    dict(view="front", drawings=["head-eyes-*"], rect=[0, 8, 1, 2], colors=TOOTH),
    # under the chin the head's drawing holds one pixel of the frill's white in shadow, and one of soft line
    dict(view="front", drawings=["head"], rect=[15, 37, 2, 1], colors={12: "hide, frill white", 11: "outline"}),
    # the Shellder's eyes, seen from behind: whites, and the pupil of the near one
    dict(view="back", drawings=["head"], rect=[12, 27, 2, 3], colors={15: "eye (line art)"}),
    dict(view="back", drawings=["head"], rect=[20, 28, 4, 3], colors=to("eye (line art)", [1, 15])),
    dict(view="back", drawings=["head-eyes-open"], rect=[2, 2, 2, 3], colors={15: "eye (line art)"}),
    dict(view="back", drawings=["head-eyes-open"], rect=[10, 3, 4, 3], colors=to("eye (line art)", [1, 15])),
    # the frill's white sections
    dict(drawings=["neck"], colors=to("hide, frill white", [14, 15])),
    # claws: one on each foot, and the hand's seen from behind
    dict(drawings=["foot-*", "arm"], colors=CLAW),
]
