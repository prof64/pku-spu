SOURCE = "sources/black2-white2/0165-ledyba.spu"
RED = [5, 4, 3, 2]
MATERIALS = [
    # black, and the gray the arms' lit-side contour is drawn in
    dict(name="outline", shades=[15, 14], finish=0.1, body=0),
    # head and wing cases: one hard red shell; the dark brown contour is its darkest shade
    dict(name="insect shell", shades=RED, base=1, finish=0.45, body=0),
    # the black spots: pigment in the same shell, drawn flat black (three gray pixels of painted sheen on the one
    # the front view shows, which stay as painted). No shades, so light only tints them: with the gray as a shade
    # a lamp put hard gray wedges on the big spots of the back
    dict(name="insect shell, spots", shades=[], finish=0.45, body=0),
    # the thick black antennae, drawn with a gray lit side
    dict(name="insect shell, antennae", shades=[15, 14], base=0, finish=0.45, body=0),
    # the cream underside and face: painted flat. Base is the tan between the pale front and the olive back view
    dict(name="insect body, belly", shades=[9, 8, 7, 6], base=1, finish=0.2, body=0.05),
    # the six white fists: painted flat, soft gray shading
    dict(name="insect body, hands", shades=[14, 13, 12, 1], base=2, finish=0.2, body=0.05),
    # the thin blue-violet arms
    dict(name="insect body, limbs", shades=[11, 10], base=0, finish=0.2, body=0.05),
    dict(name="seams and wrinkles", shades=[], finish=0, body=0),   # the line down the belly: tinted, never a crease
    dict(name="eye (line art)", shades=[15, 14, 13, 12, 1], finish=0.9, body=0),
]
INNER = "seams and wrinkles"
def to(name, colors): return {c: name for c in colors}
EYE = to("eye (line art)", [1, 12, 13, 14])
COLORS = {15: "outline", **to("insect shell", RED), **to("insect body, belly", [9, 8, 7, 6]),
          **to("insect body, hands", [14, 13, 12, 1]), **to("insect body, limbs", [11, 10])}
HEADS = ["head01", "head01-female"]
RULES = [
    # head: the gray rim of the near eye that shows past the eye picture; then the antennae above the head
    dict(view="front", drawings=HEADS, colors=EYE),
    dict(view="front", drawings=HEADS, rect=[0, 0, 32, 13], colors=to("insect shell, antennae", [15, 14])),
    dict(view="back", drawings=HEADS, rect=[0, 0, 32, 12], colors=to("insect shell, antennae", [15, 14])),
    dict(view="back", drawings=HEADS, rect=[20, 12, 2, 1], colors=to("insect shell, antennae", [15, 14])),
    # eyes: white, gray ring, black pupil; seen from behind only a white sliver and its gray rim
    dict(view="front", drawings=["head01*-eyes-open"], colors={**EYE, 15: "eye (line art)"}),
    dict(view="back", drawings=["head01*-eyes-open"], colors=EYE),
    # the spot at the edge of the back, seen from the front; the black along the silhouette stays the outline
    dict(view="front", drawings=["body01"], rect=[22, 4, 1, 2], colors=to("insect shell, spots", [15, 14])),
    dict(view="front", drawings=["body01"], rect=[23, 5, 1, 1], colors=to("insect shell, spots", [15, 14])),
    dict(view="front", drawings=["body01"], rect=[23, 6, 2, 2], colors=to("insect shell, spots", [15, 14])),
    dict(view="front", drawings=["body01"], rect=[24, 7, 2, 3], colors=to("insect shell, spots", [15, 14])),
    dict(view="front", drawings=["body01"], rect=[25, 9, 2, 2], colors=to("insect shell, spots", [15, 14])),
    dict(view="front", drawings=["body01"], rect=[26, 10, 2, 2], colors=to("insect shell, spots", [15, 14])),
    dict(view="front", drawings=["body01"], rect=[28, 12, 1, 1], colors=to("insect shell, spots", [15, 14])),
    # the line down the middle of the belly is a seam on one surface
    dict(view="front", drawings=["body01"], interior={9: ([7, 8], INNER)}),
    # arms: the gray along a blue arm is its drawn contour, not fist
    dict(view="front", drawings=["r-arm02"], rect=[10, 5, 4, 2], colors={14: "outline"}),
    dict(view="front", drawings=["r-arm02"], rect=[9, 8, 1, 1], colors={14: "outline"}),
    dict(view="front", drawings=["l-arm01"], rect=[8, 10, 1, 1], colors={14: "outline"}),
]
FLOODS = [
    dict(view="back", drawing="body01", seeds=[[23, 8], [10, 13], [20, 22]], through=[15], colors={15: "insect shell, spots"}),
]
# the orange on top of the head and the pale middle of the face are the broad lit side the art paints (under 7%
# of each surface): left out of their rows they stayed bright on a body gone dark with the sun behind
KEEP_TOP = ["insect shell", "insect body, belly"]
