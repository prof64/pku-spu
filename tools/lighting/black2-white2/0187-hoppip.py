SOURCE = "sources/black2-white2/0187-hoppip.spu"
# Hoppip is a plant all over: a round pink body with two long leaves. The official art paints the body flat
# and soft (one broad paler area on the brow, no highlight) and the leaves flat, so everything is matte.
# Colors: 1 and 12 black; 2 3 4 5 the pinks; 6 7 yellow (eyes, soles); 8 9 10 11 the greens.
BODY = dict(finish=0.1, body=0.15)      # Plant body
MATERIALS = [
    dict(name="outline", shades=[1, 12], finish=0.1, body=0),
    # the round pink body, ears, arm stubs, feet and tail
    dict(name="plant body", shades=[2, 3, 4], base=2, **BODY),
    # the pale area on the brow and ears (front view), the same body. Its color is rare, so in the body's row
    # the tool would leave it out and it would stay pale on a body gone dark; as its own row it darkens with it
    dict(name="plant body, highlight", shades=[3, 4, 5], base=2, **BODY),
    # the yellow spot under each foot (back view): color in the same body. The palette has no darker yellow,
    # so as a shaded row the spots stayed bright under a body gone dark in the cave; with no shades light only tints them
    dict(name="plant body, soles", shades=[], **BODY),
    dict(name="leaf", shades=[8, 9, 10, 11], base=2, finish=0.15, body=0.35),
    dict(name="seams and wrinkles", shades=[], finish=0, body=0),   # the leaves' midribs, the soft ends of the mouth line and lids
    dict(name="eye (line art)", shades=[6, 7], finish=0.9, body=0),
]
INNER = "seams and wrinkles"
def to(name, colors): return {c: name for c in colors}
COLORS = {1: "outline", 12: "outline", **to("plant body", [2, 3, 4]), 5: "plant body, highlight",
          **to("plant body, soles", [6, 7]), **to("leaf", [8, 9, 10, 11])}
EYE = to("eye (line art)", [6, 7])
RULES = [
    # the yellow eyes, drawn on the head and again on the eye drawing
    dict(view="front", drawings=["head03", "head03-eyes-*"], colors=EYE),
    # the dark pink pixel where the mouth line and each shut lid fade out
    dict(view="front", drawings=["head03"], rect=[8, 16, 1, 1], colors={2: INNER}),
    dict(view="front", drawings=["head03"], rect=[9, 17, 1, 1], colors={2: INNER}),
    dict(drawings=["head03-eyes-*"], rect=[2, 4, 1, 1], colors={2: INNER}),
    dict(drawings=["head03-eyes-*"], rect=[3, 5, 1, 1], colors={2: INNER}),
    dict(drawings=["head03-eyes-closed"], rect=[1, 1, 1, 1], colors={2: INNER}),
    dict(drawings=["head03-eyes-closed"], rect=[8, 4, 1, 1], colors={2: INNER}),
    # the midrib drawn inside each leaf: a step darker than the leaf around it
    dict(drawings=["parts0*"], interior={9: ([10], INNER)}),
    dict(view="front", drawings=["parts01"], rect=[0, 0, 24, 19], interior={10: ([11], INNER)}),
]
