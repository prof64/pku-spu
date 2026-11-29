# Magby: matte red hide (as Magmar), a flame-shaped yellow belly patch, a yellow bill, white claws and arm
# spikes, a black band round the neck. The sprite draws no fire, and no entry says its body glows at rest
# ("Embers escape its mouth and nose when it breathes", Black 2/White 2, are not drawn), so nothing glows.
SOURCE = "sources/black2-white2/0240-magby.spu"
HIDE = dict(finish=0.25, body=0.08)
MATERIALS = [
    # black line; the dark red lines between the lumps of the head
    dict(name="outline", shades=[15, 5], finish=0.1, body=0),
    # the red hide: its dark red contour is its darkest shade. Both views are painted mostly in the red (4)
    dict(name="hide", shades=[5, 4, 3], base=1, **HIDE),
    # the belly patch: the same hide in yellow, its brown edge (seen from behind) its darkest shade
    dict(name="hide, yellow", shades=[10, 9, 8], base=2, **HIDE),
    dict(name="beak", shades=[10, 9, 8, 7], base=2, finish=0.4, body=0.05),
    dict(name="claws and teeth", shades=[14, 13, 1], base=2, finish=0.7, body=0.05),
    # the black band round the neck with its painted gray glint: light only tints it
    dict(name="neck band", shades=[], finish=0.2, body=0),
    dict(name="mouth", shades=[5, 4], base=0, finish=0.8, body=0),
    dict(name="eye (line art)", shades=[15, 1, 13], finish=0.9, body=0),
]
def to(name, colors): return {c: name for c in colors}
COLORS = {15: "outline", **to("hide", [5, 4, 3]), **to("hide, yellow", [10, 9, 8]), **to("claws and teeth", [14, 13, 1])}
BAND = to("neck band", [15, 14])
EYE = to("eye (line art)", [15, 1, 13])
RULES = [
    # the bill, front and (its tip) from behind
    dict(drawings=["head-a*", "atama"], colors=to("beak", [10, 9, 8, 7])),
    # the hole at the bill's tip
    dict(drawings=["head-a"], rect=[13, 22, 2, 2], colors=to("mouth", [5, 4])),
    dict(drawings=["head-a-eyes-*"], rect=[4, 6, 2, 1], colors=to("mouth", [5, 4])),
    # the neck band
    dict(drawings=["body-a"], rect=[7, 5, 7, 4], colors=BAND),
    dict(drawings=["body"], rect=[5, 2, 7, 2], colors=BAND),
    # the eyes: white, gray lid and pupil
    dict(drawings=["head-a"], rect=[11, 17, 3, 4], colors=EYE),
    dict(drawings=["head-a"], rect=[17, 17, 3, 4], colors=EYE),
    dict(drawings=["head-a-eyes-open"], rect=[2, 1, 3, 4], colors=EYE),
    dict(drawings=["head-a-eyes-open"], rect=[8, 1, 3, 4], colors=EYE),
    # the lines between the lumps of the head: one lump over the next
    dict(drawings=["head-a", "atama"], interior={5: ([3, 4], "outline")}),
]
