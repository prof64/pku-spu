# Chinchou: smooth fish skin (as Lanturn), pale thin fins, and the two bulbs on its antennae, which give off light
# (Ultra Sun: "Its two antennae glow softly to lure in prey").
SOURCE = "sources/black2-white2/0170-chinchou.spu"
BLUE, YELLOW = [1, 2, 3, 4, 5], [8, 9, 10, 11, 12, 13]
MATERIALS = [
    # black, and the brown rim of a bulb gone dim (see "light organ, dim")
    dict(name="outline", shades=[14, 8, 9], finish=0.1, body=0),
    # the round blue body and the two small feet: the navy contour is its darkest shade. The art paints one soft
    # pale patch on the brow and no hard highlight: a soft sheen, not wet
    dict(name="fish skin", shades=BLUE, base=2, finish=0.15, body=0.08),
    # the antenna stalks, painted a step lighter than the body
    dict(name="fish skin, antenna", shades=BLUE, base=3, finish=0.4, body=0.08),
    # the pale side fins: thin skin, painted flat and soft, blue only where they join the body
    dict(name="fin", shades=[1, 2, 3, 4, 5, 6], base=5, finish=0.3, body=0.15),
    # the bulb at the end of each antenna, as it rests: yellow with a paler core, brown at its rim
    dict(name="light organ", shades=YELLOW, base=4, finish=0.5, body=0.5),
    # the bulb when it flashes: pale yellow, white at its core
    dict(name="light organ, flash", shades=YELLOW + [15], base=5, finish=0.5, body=0.5),
    # the bulb when it goes dim between flashes: ochre. Its brown rim is drawn line here: as the row's darkest
    # shades it spread over the barely glowing bulb in brown patches in the cave
    dict(name="light organ, dim", shades=[10, 11, 12], base=0, finish=0.5, body=0.5),
    # the small open mouth, one red pixel
    dict(name="mouth", shades=[7], base=0, finish=0.8, body=0),
    # yellow, the black cross of the pupil, the brown rim and lid lines
    dict(name="eye (line art)", shades=[14, 8, 9, 10, 11, 12], finish=0.9, body=0),
]
def to(name, colors): return {c: name for c in colors}
COLORS = {14: "outline", **to("fish skin", BLUE), 6: "fin", 7: "mouth", **to("light organ", YELLOW),
          15: "light organ, flash"}
STALK = to("fish skin, antenna", BLUE)
EYE = to("eye (line art)", [8, 9, 10, 11, 12])
RULES = [
    # the stalks; the brown pixel at a stalk's end is the bulb's rim
    dict(drawings=["syokkaku-*", "tuno-*"], colors=STALK),
    # the three pictures of each bulb (the blue pixel at its top is the stalk's end)
    dict(drawings=["cyouchin-?", "cyo-?"], colors=STALK),
    dict(drawings=["cyo*-2"], colors={**to("light organ, flash", YELLOW + [15]), **STALK}),
    dict(drawings=["cyo*-3"], colors={**to("light organ, dim", [10, 11, 12]), 8: "outline", 9: "outline", **STALK}),
    dict(drawings=["te-?", "hand-?"], colors=to("fin", [1, 2, 3, 4, 5, 6])),
    # the eyes (front only): on the head and again on the blink overlay, open and shut
    dict(view="front", drawings=["atama*"], colors=EYE),
    dict(view="front", drawings=["atama"], rect=[4, 6, 6, 7], colors={14: "eye (line art)"}),
    dict(view="front", drawings=["atama"], rect=[15, 7, 8, 7], colors={14: "eye (line art)"}),
    dict(view="front", drawings=["atama-eyes-*"], colors={14: "eye (line art)"}),
]
# the palest blue is the lit brow and the top of a stalk's arch: shading, not a glint. A bulb's core is the heart
# of the light
KEEP_TOP = ["fish skin", "fish skin, antenna", "light organ", "light organ, flash", "light organ, dim"]

# Ultra Sun: "Its two antennae glow softly to lure in prey". Silver: "its only means of communication is its
# constantly flashing lights." Ultra Moon: "Chinchou blink their shining antennae at one another". Only the bulbs
# glow: softly at rest, brightly on the drawn flash, barely when they go dim.
GLOW = [
    dict(material="light organ", colors=[13], glow=80, intent="the resting bulb's pale core glows softly"),
    dict(material="light organ", colors=[12], glow=55, intent="the resting bulb's yellow"),
    dict(material="light organ", colors=[10, 11], glow=40, intent="the resting bulb's shaded edge"),
    dict(material="light organ", colors=[8, 9], glow=15, intent="the resting bulb's rim shines least"),
    dict(material="light organ, flash", colors=[15], glow=255, intent="the flash's white core is the brightest"),
    dict(material="light organ, flash", colors=[13], glow=220, intent="the flash's pale yellow"),
    dict(material="light organ, flash", colors=[12], glow=170, intent="the flash's yellow"),
    dict(material="light organ, flash", colors=[10, 11], glow=140, intent="the flash's shaded edge"),
    dict(material="light organ, flash", colors=[8, 9], glow=90, intent="the flash's rim shines least"),
    dict(material="light organ, dim", colors=[11, 12], glow=25, intent="the dim bulb's core still shows"),
    dict(material="light organ, dim", colors=[10], glow=15, intent="the dim bulb's ochre"),
]
