SOURCE = "sources/black2-white2/0221-piloswine.spu"
# Piloswine: a hump of long shaggy hair that hangs to the ground ("a thick coat of long hair", Ruby), darker
# in a ragged band along the bottom, a pink snout, two small eyes under the hair and two white tusks. The
# female look has shorter tusks. The painted art shades the coat and the snout flat and soft; the tusks are
# smooth white with a gray underside. Nothing glows.
# Colors: 2 3 7 the tans of the coat, 4 the dark brown of the lower band (and the whole coat from behind),
# 5 6 the darkest browns (contour, lines between clumps); 8 9 10 pink; 1 12 13 white and grays (tusks),
# 14 the tusks' dark gray edge; 15 black.
FUR = dict(finish=-0.1, body=0.05)        # hair over a whole body (the standard "Fur, large areas")
MATERIALS = [
    # black; the lines between clumps of hair, drawn in the darkest brown; the dark gray edge of the tusks
    # and the brown pixels where hair meets them (as a shade the dark gray turned a white tusk dark)
    dict(name="outline", shades=[15, 6, 14, 4, 7], finish=0.1, body=0),
    # the coat, front: the hump, the ears, the tufts over the eyes. Painted in the tan, a broad paler patch
    # on the lit side, a step darker where it nears the lower band; the dark browns are its contour
    dict(name="fur", shades=[6, 4, 7, 3, 2], base=3, **FUR),
    # the darker hair of the lower band and the fringe, front: the same coat, its own color; some tips paler
    dict(name="fur, dark fringe", shades=[6, 4, 7], base=1, **FUR),
    # from behind the whole coat, fringe and all, is painted in the dark brown, the tans only along the top
    dict(name="fur, seen from behind", shades=[6, 5, 4, 3, 2], base=2, **FUR),
    # the snout: bare skin, painted flat with a soft paler patch; the dark pink is its contour and nostrils
    dict(name="hide, snout", shades=[10, 9, 8], base=2, finish=0.25, body=0.08),
    # the tusks: smooth and white, a gray underside
    dict(name="claws and teeth, tusks", shades=[13, 12, 1], base=1, finish=0.7, body=0.05),
    # two small black eyes, each with one dark brown pixel
    dict(name="eye (line art)", shades=[15, 6], finish=0.9, body=0),
]
# the palest tan on the back is few pixels but one broad painted patch on top: a shade, not a glint
KEEP_TOP = ["fur, seen from behind", "fur, dark fringe"]
def to(name, colors): return {c: name for c in colors}
LINE, FRINGE, BACK, SNOUT, TUSK, EYE = "outline", "fur, dark fringe", "fur, seen from behind", "hide, snout", "claws and teeth, tusks", "eye (line art)"
COLORS = {
    "front": {15: LINE, 14: LINE, **to("fur", [6, 4, 7, 3, 2]), **to(SNOUT, [10, 9, 8]), **to(TUSK, [13, 12, 1])},
    "back": {15: LINE, 14: LINE, **to(BACK, [6, 5, 4, 3, 2]), **to(TUSK, [13, 12, 1])},
}
# a dark stroke wholly inside the hair: one clump over the next
CLUMPS = {6: ([2, 3, 4, 7, 15], LINE)}
RULES = [
    # the lower band of the face and the fringe under it
    dict(view="front", drawings=["face", "face-eyes-*"], colors=to(FRINGE, [6, 4])),
    dict(view="front", drawings=["fur-*"], colors=to(FRINGE, [6, 4, 7])),
    dict(drawings=["face", "fur-*", "mayu-*"], interior=CLUMPS),
    # the eyes, on the face and in the drawing laid over it; closed, they are black lines
    dict(view="front", drawings=["face"], rect=[9, 15, 2, 2], colors=to(EYE, [15, 6])),
    dict(view="front", drawings=["face"], rect=[20, 15, 2, 2], colors=to(EYE, [15, 6])),
    dict(view="front", drawings=["face-eyes-open"], rect=[3, 3, 2, 2], colors=to(EYE, [15, 6])),
    dict(view="front", drawings=["face-eyes-open"], rect=[14, 3, 2, 2], colors=to(EYE, [15, 6])),
    # under the snout: two dark brown pixels of the line
    dict(view="front", drawings=["nouse"], colors={6: LINE}),
    # the tusks: brown pixels where the hair meets them
    dict(drawings=["kiba*"], colors=to(LINE, [4, 6, 7])),
]
