# Murkrow: a crow in dark blue-black plumage, with a crest of feathers shaped like a witch's hat and a tail
# like a broom. No Pokédex entry describes the plumage (it is Murkrow that likes things that sparkle, not
# Murkrow that sparkles), and the official art paints every feather flat, with drawn feather streaks and no
# highlight: matte Feathers all over. A horny yellow beak, bare yellow legs, white claws.
SOURCE = "sources/black2-white2/0198-murkrow.spu"
# Colors: 14 black; 4 5 6 the plumage, dark to light (the face under the hat's brim is painted in 4);
# 9 10 11 12 the yellows (beak, legs and toes); 3 2 the reds (the eye's ring and pupil, the inside of the
# beak, the red band at the root of the tail); 1 the eye's pale pink; 15 white (the eye, the claws).
# 0 is not used by the art and is a pale gray in both palettes: the white claws' shade.
F = dict(finish=-0.2, body=0.05)          # Feathers
YELLOW = [9, 10, 11, 12]
MATERIALS = [
    dict(name="outline", shades=[14, 4], finish=0.1, body=0),
    # hat, head, body and tail: one plumage. Its darkest blue is its contour and the shadow under the brim;
    # nearly all of it, both views, is painted in 5
    dict(name="feathers", shades=[4, 5, 6], base=1, **F),
    # the red band where the tail joins the body
    dict(name="feathers, tail band", shades=[3, 2], base=1, **F),
    # both halves of the beak: mostly the mid yellow, the top of the upper half a step lighter
    dict(name="beak", shades=YELLOW, base=1, finish=0.4, body=0.05),
    dict(name="dry hide, legs", shades=YELLOW, base=1, finish=0.05, body=0.03),
    # one white pixel at the end of each toe
    dict(name="claws and teeth", shades=[0, 15], base=1, finish=0.7, body=0.05),
    # the inside of the beak, seen when the lower half drops
    dict(name="mouth", shades=[3, 2], base=1, finish=0.8, body=0),
    # red ring, white, red pupil, the ring's pale pink and dark red
    dict(name="eye (line art)", shades=[3, 2, 1, 15], finish=0.9, body=0),
]
def to(name, colors): return {c: name for c in colors}
EYE = to("eye (line art)", [1, 2, 3, 15])
COLORS = {14: "outline", **to("feathers", [4, 5, 6]), **to("dry hide, legs", YELLOW), **to("mouth", [2, 3]),
          15: "claws and teeth", 1: "eye (line art)"}
RULES = [
    # the hat's spikes and the tail's feathers overlap: one-pixel strokes of the darkest blue there are the
    # lines between them. The face under the brim is broad shadow, not lines: it stays plumage.
    dict(drawings=["head", "head-female", "tail", "tail-2"], thin_all={4: "outline"}),
    dict(view="front", drawings=["head", "head-female"], rect=[3, 14, 22, 14], colors={4: "feathers"}),
    # the beak: on the head, the lower half (front), and the whole beak seen from behind
    dict(drawings=["head", "head-female", "head*-eyes-*", "jaw", "mouth"], colors=to("beak", YELLOW)),
    # the eye, on the head and on the eye drawings laid over it
    dict(view="front", drawings=["head", "head-female"], rect=[12, 21, 4, 4], colors=EYE),
    dict(drawings=["head*-eyes-open"], rect=[2, 2, 4, 4], colors=EYE),
    # the red band at the root of the tail
    dict(drawings=["tail"], colors=to("feathers, tail band", [2, 3])),
]
