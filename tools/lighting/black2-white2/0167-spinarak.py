SOURCE = "sources/black2-white2/0167-spinarak.spu"
SHELL = [6, 5, 4, 3, 2]
MARK = "insect shell, markings"
BAND = "insect shell, limb bands"
MATERIALS = [
    dict(name="outline", shades=[15, 6, 5], finish=0.1, body=0),
    # head and abdomen: one hard green shell; its dark green contour is its darkest shade
    dict(name="insect shell", shades=SHELL, base=3, finish=0.45, body=0),
    # the face on the abdomen and the arc behind it: pigment, drawn in one flat black, so light only tints it
    dict(name=MARK, shades=[], finish=0.45, body=0),
    # legs: the yellow segments, with their brown contour
    dict(name="insect shell, limbs", shades=[9, 8, 7], base=1, finish=0.45, body=0),
    # the dark band on each leg: pigment in the same shell, drawn black with a gray lit side
    dict(name=BAND, shades=[15, 14, 13], base=0, finish=0.45, body=0),
    # the horn on the head
    dict(name="claws and teeth", shades=[14, 13, 1], base=2, finish=0.7, body=0.05),
    # the two red fangs
    dict(name="claws and teeth, fangs", shades=[12, 11, 10], base=2, finish=0.7, body=0.05),
    dict(name="eye (line art)", shades=[15, 14, 13, 1], finish=0.9, body=0),
]
def to(name, colors): return {c: name for c in colors}
EYE = to("eye (line art)", [15, 14, 13, 1])
COLORS = {15: "outline", **to("insect shell", SHELL), **to("insect shell, limbs", [9, 8, 7]),
          **to("claws and teeth", [14, 13, 1]), **to("claws and teeth, fangs", [12, 11, 10])}
def band(view, drawing, x, y, w, h): return dict(view=view, drawings=[drawing], rect=[x, y, w, h], colors=to(BAND, [15, 14, 13]))
RULES = [
    # abdomen: black that does not touch the silhouette is the pattern; the dark green pixels that soften its edge go with it
    dict(drawings=["body01"], interior={15: (SHELL, MARK)}),
    dict(drawings=["body01"], interior={5: ([2, 3, 4, 6, 15], MARK)}),
    # one dark green pixel on the horn's edge: stays as drawn
    dict(view="front", drawings=["head01"], rect=[14, 8, 1, 1], colors={5: "outline"}),
    # eyes: black with a gray ring and a white catchlight
    dict(view="back", drawings=["head01"], rect=[15, 8, 6, 5], colors=EYE),
    dict(drawings=["head01-eyes-open"], colors=EYE),
    # a shut eye is a line drawn on the head
    dict(drawings=["head01-eyes-closed"], interior={5: ([2, 3, 4, 6, 15], "outline"), 6: ([2, 3, 4, 5, 15], "outline")}),
    # the dark band of each leg, with its own contour
    band("front", "l-leg01", 6, 5, 4, 4), band("back", "r-leg03", 5, 6, 4, 4),
    band("front", "r-leg01", 6, 5, 4, 4), band("back", "l-leg03", 6, 6, 4, 4),
    band("front", "l-leg02", 6, 5, 4, 4), band("back", "r-leg02", 5, 4, 4, 5),
    band("front", "r-leg02", 8, 4, 3, 4), band("back", "l-leg02", 7, 5, 3, 4),
    band("front", "l-leg03", 5, 6, 4, 4), band("back", "r-leg01", 5, 6, 4, 4),
    band("front", "r-leg03", 7, 6, 3, 4), band("back", "l-leg01", 7, 6, 2, 3),
]
# the pale green is the broad lit top of the abdomen and of the head in the front view (about 4% of the shell):
# left out of the row it turned into a gray-olive patch under the lamp and stayed pale in the cave
KEEP_TOP = ["insect shell", BAND]
