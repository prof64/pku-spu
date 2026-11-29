SOURCE = "sources/black2-white2/0182-bellossom.spu"
# Bellossom: all plant, as the Oddish line it comes from. A pale green body with two red flowers on its head and
# a skirt of leaves: green and yellow ones over a dark inner layer. The painted art shades every part flat and
# soft, no highlight anywhere: matte.
# Colors: 15 black; 3 2 the body's greens and 4 its olive contour; 13 12 11 the petals' reds (11 also the cheeks, 12 13 the mouth);
# 7 6 5 the yellows (yellow leaves, the flowers' centers); 10 9 8 the leaves' greens; 1 the eyes' white.
ROOT = dict(finish=0.1, body=0.1)        # as Oddish, Gloom, Vileplume
PETAL = dict(finish=0.2, body=0.25)      # as Vileplume
LEAF = dict(finish=0.15, body=0.35)      # as Gloom's leaves
MATERIALS = [
    # black; the petals' darkest red where it is the line between two petals; and the body's olive contour (4).
    # The body has no step down to that olive: as its darkest shade the whole body went olive in a field,
    # beside its vivid leaves
    dict(name="outline", shades=[15, 13, 4], finish=0.1, body=0),
    dict(name="plant body", shades=[3, 2], base=0, **ROOT),
    # the two orange cheek marks: color in the same body
    dict(name="plant body, cheeks", shades=[11], base=0, **ROOT),
    dict(name="petals", shades=[13, 12, 11], base=1, **PETAL),
    # the yellow ring in the middle of each flower (its hole is drawn black)
    dict(name="flower center", shades=[7, 6, 5], base=2, **PETAL),
    # the skirt: "the leaves ringing its body" (Ruby). Green ones and yellow ones
    dict(name="leaves", shades=[10, 9, 8], base=1, **LEAF),
    dict(name="leaves, yellow", shades=[7, 6, 5], base=1, **LEAF),
    # the dark leaves under them, painted in one flat dark green
    dict(name="leaves, inner layer", shades=[10], base=0, **LEAF),
    dict(name="mouth", shades=[13, 12], base=1, finish=0.8, body=0),
    dict(name="eye (line art)", shades=[15, 1], finish=0.9, body=0),
]
def to(name, colors): return {c: name for c in colors}
COLORS = {15: "outline", 4: "outline", **to("plant body", [3, 2]), **to("petals", [13, 12, 11]), **to("leaves", [10, 9, 8]),
          **to("leaves, yellow", [7, 6, 5]), 1: "eye (line art)"}
EYE = to("eye (line art)", [15, 1])
RULES = [
    # the flowers: the petals overlap, so the lines between them are creases; the yellow there is the center
    dict(drawings=["flower-*", "hana-*"], colors=to("flower center", [7, 6, 5]), thin_all={13: "outline"}),
    # the dark layer of leaves under the skirt
    dict(drawings=["ha-00-a", "kusa1"], colors={10: "leaves, inner layer"}),
    # the face: cheek marks, the small open mouth, the eyes (shut, they are black lines)
    dict(view="front", drawings=["head-a"], colors={11: "plant body, cheeks", 12: "mouth", 13: "mouth"}),
    dict(view="front", drawings=["head-a"], rect=[6, 12, 3, 3], colors=EYE),
    dict(view="front", drawings=["head-a"], rect=[13, 12, 3, 3], colors=EYE),
    dict(drawings=["head-a-eyes-open"], rect=[3, 2, 3, 3], colors=EYE),
    dict(drawings=["head-a-eyes-open"], rect=[10, 2, 3, 3], colors=EYE),
]
