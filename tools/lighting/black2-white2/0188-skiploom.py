SOURCE = "sources/black2-white2/0188-skiploom.spu"
# Skiploom is a plant all over: a round green body with two big leaf-like ears and a flower on its head. The
# official art paints the body flat and soft (a broad paler area on the face, no highlight) and the petals
# flat yellow, so everything is matte. The only hard highlights in the art are the catchlights of the eyes.
# Colors: 1 and 15 black; 2 3 4 5 the greens; 6 7 8 9 10 the flower's brown to yellow; 12 13 its pale center;
# 14 orange (eyes).
BODY = dict(finish=0.1, body=0.15)      # Plant body
PETAL = dict(finish=0.2, body=0.25)     # Petal
MATERIALS = [
    dict(name="outline", shades=[1, 15, 2, 6], finish=0.1, body=0),
    # the round green body, ears, arms, feet and tail
    dict(name="plant body", shades=[2, 3, 4, 5], base=2, **BODY),
    # the yellow petals; the brown along their outer edge is their darkest shade
    dict(name="petals", shades=[6, 7, 8, 9, 10], base=3, **PETAL),
    # the pale disk the petals sit around
    dict(name="flower center", shades=[12, 13], base=1, **PETAL),
    dict(name="seams and wrinkles", shades=[], finish=0, body=0),   # the soft ends of the mouth line and the shut lids
    # orange eyes with a yellow catchlight
    dict(name="eye (line art)", shades=[10, 14], finish=0.9, body=0),
]
INNER = "seams and wrinkles"
def to(name, colors): return {c: name for c in colors}
COLORS = {1: "outline", 15: "outline", **to("plant body", [2, 3, 4, 5]), **to("petals", [6, 7, 8, 9, 10]),
          **to("flower center", [12, 13])}
RULES = [
    # the petals overlap: the brown lines between them are creases
    dict(drawings=["flower-a", "hana"], thin_all={6: "outline"}),
    # the eyes, drawn on the body and again on the eye drawing
    dict(view="front", drawings=["body-a", "body-a-eyes-*"], colors=to("eye (line art)", [10, 14])),
    # the wavy mouth line is drawn in the darkest green and black; its soft ends are a step lighter
    dict(view="front", drawings=["body-a"], rect=[7, 15, 11, 3], colors={2: "outline"}),
    dict(view="front", drawings=["body-a"], rect=[6, 14, 1, 1], colors={3: INNER}),
    dict(view="front", drawings=["body-a"], rect=[17, 15, 1, 2], colors={3: INNER}),
    # the shut eyes are black lines; the green pixels where they fade out
    dict(drawings=["body-a-eyes-closed"], rect=[2, 3, 1, 1], colors={3: INNER}),
    dict(drawings=["body-a-eyes-closed"], rect=[3, 4, 1, 1], colors={2: INNER}),
    dict(drawings=["body-a-eyes-closed"], rect=[11, 4, 1, 1], colors={3: INNER}),
]
