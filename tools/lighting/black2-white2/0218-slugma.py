# Slugma: a slug made of magma all through, with flame-shaped tufts on its head (the same magma, not fire),
# two drips off its chin, bubbles on its spread foot, and big yellow eyes.
# "Its body is made of magma. If it doesn't keep moving, its body will cool and harden" (Black 2/White 2);
# "intensely hot magma circulates throughout this POKéMON's body" (Sapphire).
# Rows and dials are Magcargo's (#219, its evolution), whose palette numbers the magma the same way.
SOURCE = "sources/black2-white2/0218-slugma.spu"
MAGMA = [5, 4, 3, 2]       # dark red contour and bubble rims, the body's red-orange, its lighter flow, the pale face and tuft tips
MATERIALS = [
    dict(name="outline", shades=[15], finish=0.1, body=0),
    # head, tufts, neck, drips and the spread foot: molten. Base is the red-orange (4) most of both views is
    # painted in. The dark arcs on the foot are bubble rims in the magma's own darkest shade; the one pale
    # yellow pixel on a bubble (front) is not a shade and stays as painted: a hot spot.
    dict(name="magma", shades=MAGMA, base=1, finish=0.5, body=0.5),
    # yellow eyeball and its darker lower half, white catchlight, black pupil, and the lid's dark red where it
    # crosses the eyeball in the half-shut look
    dict(name="eye (line art)", shades=[15, 5, 8, 7, 1], finish=0.9, body=0),
]
def to(name, colors): return {c: name for c in colors}
EYE = "eye (line art)"
COLORS = {15: "outline", **to("magma", MAGMA), 7: "magma", **to(EYE, [8, 1])}
RULES = [
    # the eyes are drawn only in the head's two eye pictures (front); from behind none shows
    dict(drawings=["head-eyes-*"], colors=to(EYE, [7, 8, 1])),
    # pupils
    dict(view="front", drawings=["head-eyes-open"], rect=[2, 4, 1, 1], colors={15: EYE}),
    dict(view="front", drawings=["head-eyes-open"], rect=[11, 5, 1, 1], colors={15: EYE}),
    dict(view="front", drawings=["head-eyes-closed"], rect=[1, 5, 1, 1], colors={15: EYE}),
    dict(view="front", drawings=["head-eyes-closed"], rect=[12, 6, 1, 1], colors={15: EYE}),
    # the lid line over the eyeball when half shut
    dict(view="front", drawings=["head-eyes-closed"], rect=[2, 5, 1, 1], colors={5: EYE}),
    dict(view="front", drawings=["head-eyes-closed"], rect=[10, 5, 2, 2], colors={5: EYE}),
]
# The whole body is magma and gives off a dull red heat, hotter where it is painted paler: Magcargo's values.
EYE_GLOW = 70
GLOW = [
    dict(material="magma", colors=[7], glow=34, intent="the hot spot on a bubble"),
    dict(material="magma", colors=[2], glow=34, intent="the body's hottest patches: the face and the tips of the tufts"),
    dict(material="magma", colors=[3], glow=24, intent="the body's lighter flow"),
    dict(material="magma", colors=[4], glow=16, intent="the body is made of magma: a dull red heat"),
    dict(material="magma", colors=[5], glow=8, intent="the body's dark contour and bubble rims"),
    # the eyes sit in the molten head and are drawn as line art, which takes no light of its own: without the
    # body's own heat they went brown in the cave on a face that stayed bright (Magcargo's are lit by its flame)
    dict(material="eye (line art)", glow=EYE_GLOW, intent="the eyes are part of the magma body: the same dull heat, so they keep their yellow in the dark"),
]
