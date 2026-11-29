SOURCE = "sources/black2-white2/0220-swinub.spu"
# Swinub: a round body covered in brown hair with dark stripes, a ragged fringe of the same hair along the
# ground, a pink snout and closed eyes drawn as curved lines. The painted art shades all of it flat and
# soft; the snout has a broad paler patch, not a hard highlight. Nothing glows.
# Colors: 3 4 the coat as the front paints it; 5 the stripes in front and the whole coat from behind;
# 6 7 the darkest browns (contour, stripes in shade, the stripes from behind); 8 9 10 pink; 15 black.
FUR = dict(finish=-0.1, body=0.05)        # hair over a whole body (the standard "Fur, large areas")
MATERIALS = [
    # black; the closed eyes and the ring and nostrils of the snout, drawn in the browns; the gaps between
    # the clumps of the fringe
    dict(name="outline", shades=[15, 7, 6, 5], finish=0.1, body=0),
    # the coat, front: painted in the light tan, its lower third and fringe a step darker; the dark browns
    # are its contour
    dict(name="fur", shades=[7, 6, 5, 4, 3], base=4, **FUR),
    # the stripes, front: brown, darkest where the body turns away
    dict(name="fur, stripes", shades=[7, 5], base=1, **FUR),
    # from behind the whole coat is painted two steps darker (in the front's stripe brown), with pale
    # streaks along the top
    dict(name="fur, seen from behind", shades=[5, 4, 3], base=0, **FUR),
    # and its stripes in the darkest browns
    dict(name="fur, stripes, seen from behind", shades=[7, 6], base=0, **FUR),
    # the snout: bare skin, painted flat with a soft paler patch
    dict(name="hide, snout", shades=[10, 9, 8], base=2, finish=0.25, body=0.08),
]
# the pale streaks along the top of the back are few pixels but broad painted patches: shades, not glints
KEEP_TOP = ["fur, seen from behind"]
def to(name, colors): return {c: name for c in colors}
LINE, STRIPES, BACK, BSTRIPES, SNOUT = "outline", "fur, stripes", "fur, seen from behind", "fur, stripes, seen from behind", "hide, snout"
COLORS = {
    "front": {15: LINE, **to("fur", [7, 6, 5, 4, 3]), **to(SNOUT, [10, 9, 8])},
    "back": {15: LINE, 7: LINE, 6: LINE, **to(BACK, [5, 4, 3])},
}
RULES = [
    # front: the stripes, and their shadowed ends on the right
    dict(view="front", drawings=["body"], colors={5: STRIPES}),
    dict(view="front", drawings=["body"], rect=[20, 5, 11, 12], colors={7: STRIPES}),
    # the closed eyes: curved lines drawn in the browns (the far one at the edge of the face, the near one)
    dict(view="front", drawings=["body"], rect=[2, 13, 2, 2], colors={5: LINE, 7: LINE}),
    dict(view="front", drawings=["body"], rect=[7, 14, 5, 3], colors={5: LINE, 7: LINE}),
    dict(view="front", drawings=["body-eyes-*"], colors={5: LINE, 7: LINE}),
    # the snout's brown ring and nostrils
    dict(view="front", drawings=["nose"], colors={5: LINE, 6: LINE}),
    # the fringe: dark strokes between and under its clumps are lines
    dict(view="front", drawings=["fur-a", "fur-b"], thin_all={7: LINE}),
    dict(view="back", drawings=["fur-*"], thin_all={7: LINE}),
    # back: dark brown away from the edge is stripe; along the edge it is the coat's contour
    dict(view="back", drawings=["body"], interior={7: ([3, 4, 5, 6, 15], BSTRIPES), 6: ([3, 4, 5, 7, 15], BSTRIPES)}),
]
