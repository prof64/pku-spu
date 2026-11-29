# Xatu: green plumage (head, body), a black jagged collar and a black strip down the front, a paler face
# patch on the chest with two red eye marks, yellow bars round the lower body, white wings folded like a
# cloak (a red and yellow stripe at the shoulder, a red band and a black hem at the feather tips), two long
# red plumes from the back of the head, a horny beak, bare red legs, white claws. The painted art shades
# every part softly with no highlight: all plumage is matte Feathers.
# Colors: 15 black; 14 13 dark gray, gray; 12 1 light gray, white; 5 4 3 2 the greens; 8 7 6 brown, gold,
# yellow (beak; 7 is also the body's bars); 11 10 9 the reds.
SOURCE = "sources/black2-white2/0178-xatu.spu"
F = dict(finish=-0.2, body=0.05)          # Feathers
MATERIALS = [
    # black; the dark gray lines round the white wings, the claws and the chest's eye marks; the gray and
    # dark red lines between the wings' long feathers; the gray edge the front body is drawn with on its left
    dict(name="outline", shades=[15, 14, 11, 13], finish=0.1, body=0),
    # head and body. The front is painted in the light green (head) and the dark green (body under the wings),
    # the back the other way round: base is the green between them.
    dict(name="feathers", shades=[5, 4, 3, 2], base=2, **F),
    # the paler face patch on the chest
    dict(name="feathers, chest face", shades=[4, 3], base=1, **F),
    # its two red eye marks: pigment, not eyes
    dict(name="feathers, chest eyes", shades=[11, 9], base=1, **F),
    # the gold bars round the lower body (two on a female, three on a male), painted in one color; the brown
    # under it in the palette is the shade it takes when it turns from the light
    dict(name="feathers, bars", shades=[8, 7], base=1, **F),
    # collar, the strip down the front, the wings' black hem: painted flat black (the hem dark gray), so
    # light only tints it
    dict(name="feathers, black", shades=[], **F),
    # the wings: white, light gray on their shadow side, gray as their contour and where the far wing shows
    # its shaded inside from behind. Base is the light gray between the lit far wing and the shaded near one:
    # with white as base the near wing went mid gray in daylight.
    dict(name="feathers, white", shades=[13, 12, 1], base=1, **F),
    # the red band above the hem and the red stripe at the shoulder
    dict(name="feathers, wing band", shades=[11, 10, 9], base=1, **F),
    # the yellow inside the shoulder stripe
    dict(name="feathers, wing stripe", shades=[8, 7, 6], base=1, **F),
    # the two long plumes
    dict(name="feathers, red", shades=[11, 10, 9], base=1, **F),
    dict(name="beak", shades=[8, 7, 6], base=2, finish=0.4, body=0.05),
    dict(name="dry hide, legs", shades=[11, 10, 9], base=1, finish=0.05, body=0.03),
    dict(name="claws and teeth", shades=[13, 12, 1], base=2, finish=0.7, body=0.05),
    # white, grays, pupil, and the dark green lid line
    dict(name="eye (line art)", shades=[15, 14, 5, 13, 12, 1], finish=0.9, body=0),
]
def to(name, colors): return {c: name for c in colors}
LINE, GREEN, FACE, MARKS_, BARS, BLACK, WHITE, BAND, STRIPE, RED, BEAK, LEGS, CLAWS, EYE = (
    "outline", "feathers", "feathers, chest face", "feathers, chest eyes", "feathers, bars", "feathers, black",
    "feathers, white", "feathers, wing band", "feathers, wing stripe", "feathers, red", "beak",
    "dry hide, legs", "claws and teeth", "eye (line art)")
COLORS = {15: LINE, 14: LINE, **to(GREEN, [5, 4, 3, 2]), **to(WHITE, [13, 12, 1]), 7: BARS, 6: BEAK, 8: BEAK,
          **to(RED, [11, 10, 9])}
WING = {**to(BAND, [11, 10, 9]), **to(STRIPE, [8, 7, 6])}
FRONT_BODY = ["body-a", "body-a-female"]
BACK_BODY, BACK_BODY_2 = ["body", "body-female"], ["foot-r1-2", "foot-r1-2-female"]
FAR_WING, NEAR_WING = ["arm-r-a", "arm-r-a-2"], ["arm-l-a", "arm-l-a-2"]
def at(drawings, view, colors, *rects): return [dict(view=view, drawings=drawings, rect=r, colors=colors) for r in rects]
RULES = [
    # ---- wings (front): the red band and the shoulder stripe; the hem's dark gray; the lines between feathers
    dict(drawings=FAR_WING + NEAR_WING + ["image-5", "tuno-l-2", "foot-r2-2"], colors=WING),
    *at(FAR_WING, "front", {14: BLACK}, [3, 26, 9, 3]),
    *at(NEAR_WING, "front", {14: BLACK}, [5, 27, 11, 2]),
    *at(FAR_WING, "front", {13: LINE}, [5, 21, 1, 1], [8, 22, 1, 1]),
    *at(FAR_WING, "front", {11: LINE}, [5, 23, 1, 3], [8, 24, 1, 3]),
    *at(NEAR_WING, "front", {13: LINE}, [8, 22, 1, 1], [12, 22, 1, 1]),
    *at(NEAR_WING, "front", {11: LINE}, [8, 25, 1, 2], [12, 25, 1, 2]),
    # the far wing from behind, spread: its black hem
    *at(["foot-r2-2"], "back", {15: BLACK}, [3, 17, 8, 3]),
    # ---- front body: collar, strip, face patch, eye marks, the gray edge on its left
    dict(view="front", drawings=FRONT_BODY, colors={13: LINE}),
    *at(FRONT_BODY, "front", {15: BLACK}, [14, 5, 13, 4], [15, 9, 9, 1], [22, 10, 2, 1], [15, 17, 6, 17]),
    *at(FRONT_BODY, "front", to(FACE, [4, 3]), [14, 9, 8, 8]),
    *at(FRONT_BODY, "front", to(MARKS_, [11, 9]), [15, 11, 7, 2]),
    # ---- back body: collar; the folded wing down its right side
    *at(BACK_BODY, "back", {15: BLACK}, [8, 5, 12, 7], [11, 12, 1, 1]),
    *at(BACK_BODY_2, "back", {15: BLACK}, [8, 3, 12, 8], [11, 11, 1, 1]),
    *at(BACK_BODY, "back", WING, [19, 14, 6, 8]),
    # ---- head: beak, eyes
    dict(drawings=["head-a", "head-a-eyes-*", "atama", "atama-eyes-*"], colors={7: BEAK}),
    *at(["head-a"], "front", to(EYE, [15, 1, 13, 14, 5]), [16, 12, 7, 4]),
    *at(["head-a-eyes-open"], "front", to(EYE, [15, 1, 13, 14, 5]), [4, 2, 7, 4]),
    *at(["head-a-eyes-closed"], "front", to(EYE, [15, 5]), [4, 4, 6, 2]),
    *at(["atama-eyes-open"], "back", to(EYE, [15, 12, 14]), [5, 5, 5, 4]),
    *at(["atama-eyes-open"], "back", to(EYE, [5]), [6, 5, 1, 1], [6, 7, 1, 1], [7, 8, 1, 1]),
    *at(["atama-eyes-closed"], "back", to(EYE, [15, 5]), [5, 7, 2, 1], [6, 8, 3, 1]),
    # ---- legs and toes: bare skin; the white toe tips are claws
    dict(drawings=["foot-r-a", "foot-l-a", "foot-l1", "foot-r1", "foot-l2", "foot-r2"],
         colors={**to(LEGS, [11, 10, 9]), **to(CLAWS, [13, 12, 1])}),
]
