# Mareep: a sheep in a full fleece of cream wool ("fluffy coat of wool", Ruby/Sapphire), bare blue skin on the
# face and legs, black-and-yellow striped ears and tail, and the bulb at the tail's tip, which gives off a
# little light (Black 2/White 2: "the tip of its tail glows slightly"; Emerald: "the lightbulb at the tip of
# its tail"). The painted art shades wool, skin, ears and tail flat and soft; only the bulb has a hard highlight.
SOURCE = "sources/black2-white2/0179-mareep.spu"
H = dict(finish=0.25, body=0.08)
MATERIALS = [
    # black line; the wool's brown contour and the lines between its lobes; the tan and brown rim drawn round the bulb
    dict(name="outline", shades=[15, 5, 4], finish=0.1, body=0),
    # the fleece: a whole coat, so the soft large-area fur. Its brown contour is line, not its darkest shade (the
    # palette has no step between the tan and that brown). Base is the tan the underside and most of the back
    # view are painted in: with the cream as base the whole underside went olive in daylight and black in the cave
    dict(name="fur", shades=[4, 3, 2], base=0, finish=-0.1, body=0.05),
    # the bare blue face and legs
    dict(name="hide", shades=[9, 8, 7, 6], base=1, **H),
    # ears and tail: black bands (drawn dark gray, a paler gray where the art lights them) and yellow bands
    dict(name="hide, black stripes", shades=[14, 13], base=0, **H),
    dict(name="hide, yellow stripes", shades=[12, 11, 10], base=1, **H),
    # the bulb at the tail's tip, with its painted white highlight
    dict(name="light organ", shades=[11, 10, 1], base=0, finish=0.5, body=0.5),
    dict(name="eye (line art)", shades=[15, 14, 1], finish=0.9, body=0),
]
def to(name, colors): return {c: name for c in colors}
COLORS = {15: "outline", 5: "outline", **to("fur", [4, 3, 2]), **to("hide", [9, 8, 7, 6]),
          **to("hide, black stripes", [14, 13]), **to("hide, yellow stripes", [12, 11, 10]), 1: "eye (line art)"}
EYE = to("eye (line art)", [15, 14, 1])
RULES = [
    # the bulb (top of the tail drawing) and the rim drawn round it in the wool's tan and brown
    dict(drawings=["tail01"], rect=[0, 0, 16, 11], colors={**to("light organ", [11, 10, 1]), **to("outline", [5, 4])}),
    # one tan pixel on the tail's edge and two at its foot (back view)
    dict(view="back", drawings=["tail01"], rect=[0, 11, 16, 21], colors=to("outline", [5, 4])),
    # the eyes: black, a white catchlight and a gray pixel
    dict(view="front", drawings=["head01"], rect=[8, 14, 2, 2], colors=EYE),
    dict(view="front", drawings=["head01"], rect=[15, 14, 3, 2], colors=EYE),
    dict(drawings=["head01-eyes-open"], rect=[3, 2, 2, 2], colors=EYE),
    dict(drawings=["head01-eyes-open"], rect=[10, 2, 3, 2], colors=EYE),
]
KEEP_TOP = ["light organ"]
# The bulb glows slightly at rest; brightest at its white core.
GLOW = [
    dict(material="light organ", colors=[1], glow=40, intent="the bulb glows slightly: its white core"),
    dict(material="light organ", colors=[10], glow=25, intent="the bulb's yellow"),
    dict(material="light organ", colors=[11], glow=15, intent="the bulb's amber edge shines least"),
]
