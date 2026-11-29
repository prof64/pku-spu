# Delibird: a penguin in red plumage (crown, body, flippers) with a white face, a white spiky crest at each
# side of the head, a white beard down the chest, a white spot on the belly and a white tail rolled up into
# a sack (Diamond/Black: "It carries food rolled up in its tail."). A yellow horn beak and bare yellow feet.
# The painted art shades every part flat and soft, with no highlight anywhere: matte Feathers.
# Colors: f black; e dark gray (the softened line round the white parts and between the beard's tufts);
# d c b 1 gray to white; 4 3 2 the reds, 5 their dark brown contour; a 9 8 brown, orange, yellow (beak, feet).
SOURCE = "sources/black2-white2/0225-delibird.spu"
F = dict(finish=-0.2, body=0.05)          # Feathers
RED, WHITE = [4, 3, 2], [13, 12, 11, 1]
MATERIALS = [
    # black and the dark gray line; and the red's dark brown contour: as the red's darkest shade the underside
    # went brown in the field and the back got brown patches under the lamp and in the cave
    dict(name="outline", shades=[15, 14, 5], finish=0.1, body=0),
    # red plumage: the front view paints it in the light red (2), its right side a step down (3), its
    # underside two (4). The middle red is the base: with the light red the whole underside and the far
    # flipper fell to dark brown in the field
    dict(name="feathers", shades=RED, base=1, **F),
    # the back view is painted two steps darker (4) with a light patch on the shoulders: the same plumage with
    # that view's main shade as its base
    dict(name="feathers, seen from behind", shades=RED, base=0, **F),
    # white plumage: face, crests, beard, belly spot, tail sack. White in front
    dict(name="feathers, white", shades=WHITE, base=3, **F),
    # from behind it is painted in the light gray (b), white only along the lit edges
    dict(name="feathers, white, seen from behind", shades=WHITE, base=2, **F),
    dict(name="beak", shades=[10, 9, 8], base=2, finish=0.4, body=0.05),
    dict(name="dry hide, feet", shades=[10, 9, 8], base=1, finish=0.05, body=0.03),
    # the white eye, its black pupil and the thick black ring round it with its gray edge (closed: the ring
    # filled black)
    dict(name="eye (line art)", shades=[15, 14, 13, 12, 1], finish=0.9, body=0),
]
def to(name, colors): return {c: name for c in colors}
LINE, EYE = "outline", "eye (line art)"
COLORS = {15: LINE, 14: LINE, 5: LINE, **to("feathers", RED), **to("feathers, white", WHITE), **to("dry hide, feet", [10, 9, 8])}
EYES = to(EYE, [15, 14, 13, 12, 1])
FACE = ["head1-eyes-open", "head1-eyes-closed"]
def eye(view, drawings, *rects): return [dict(view=view, drawings=drawings, rect=list(r), colors=EYES) for r in rects]
RULES = [
    dict(view="back", colors={**to("feathers, seen from behind", RED),
                              **to("feathers, white, seen from behind", WHITE)}),
    dict(drawings=["head1", *FACE], colors=to("beak", [10, 9, 8])),
    # front: the far eye (cut by the beak below) and the near eye, on the strips that lie over the plain face
    *eye("front", FACE, [10, 5, 3, 1], [9, 6, 5, 3], [9, 9, 3, 1], [9, 10, 2, 1]),
    *eye("front", FACE, [18, 5, 4, 1], [16, 6, 7, 3], [18, 9, 5, 2], [18, 11, 4, 1]),
    # from behind: the one eye in profile at the head's edge
    *eye("back", ["head1"], [21, 12, 4, 5]),
    *eye("back", FACE, [2, 2, 4, 5]),
]
