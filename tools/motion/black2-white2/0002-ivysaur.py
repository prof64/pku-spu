SPRITE = "black2-white2/0002-ivysaur.spu"
# Ivysaur: a four-legged toad with a pink bud in a ring of big leaves on its back.
#   Attack (Vine Whip): it braces and two vines slip out from under its leaves; it draws them up and back, swings them
#                       over its head, lashes them out at the foe and cracks them down, then pulls them back in.
#   Special (Solar Beam, its powders): its moves come from the bud. It plants its feet and braces with its eyes
#                       squeezed shut, trembling, the leaves lifting and the bud swelling, until the bud bursts open;
#                       it holds braced and shouting, rocked back, its leaves flared, then the bud closes and it settles.
#                       No beam and no powder: the game draws those.
#   Hit:                knocked back with a yelp, its eyes squeezed shut in pain, the leaves thrown up and the bud
#                       whipping (the motion as filed; the face is new: it no longer looks to smile).
#   Faint:              its eyes shut, it sways, its legs give and it slumps with its head hanging and its leaves
#                       wilting, then it collapses flat on its belly, knocked out: legs splayed limp, mouth hanging
#                       open, eyes shut tight, the bud flopped over and the leaves lying limp on the ground.
#   Sleep:              lying down with its legs folded under it and its chin low, eyes peacefully shut, breathing
#                       slowly.
# The slumping, knocked-out and sleeping poses are whole-body drawings (POSES) made by tools/pose.py from the sprite
# itself and snapped to its pixels and colors; the sleeping one (and, from it, the knocked-out one from behind) are
# edits of the art that keep its likeness. The opened bud is the art's own flower drawing with the bud of a bloom edit
# that kept everything else pixel for pixel, so the Special moves the art's own parts. The vines are a part of their
# own (the creature's, like a breath of fire), drawn below as curves in the look the image model gave Ivysaur's vines
# in an edit (a bright green core in a dark green line, a rounded tip): its own vines wrapped round the body or ran out
# of the frame. The eyes squeezed shut are a small hand edit of the art's closed eyes.
import math

GROUPS = {
    # everything the legs carry
    "trunk": dict(front=["head", "body1", "body2", "leaf-f", "leaf-l", "leaf-r", "flower"],
                  back=["head", "leaf-a", "leaf-b", "leaf-c", "leaf-d", "flower"],
                  pivot=dict(front=(0, -6), back=(0, -6))),
    # the back view's rump is one drawing down to the floor: it squashes instead of dropping
    "rump": dict(front=[], back=["hip"], pivot=dict(front=(0, 0), back=(-5, -3))),
    # each leg folds about its own foot
    "leg-l": dict(front=["leg-l"], back=["leg-bl"], pivot=dict(front=(-17, -4), back=(-16, -6))),
    "leg-r": dict(front=["leg-r"], back=["leg-br"], pivot=dict(front=(9, -2), back=(7, -3))),
    "leg-b": dict(front=["leg-b"], back=["leg-f"], pivot=dict(front=(19, -6), back=(14, -7))),
    "head": dict(front=["head"], back=["head"], pivot=dict(front=(-5, -12), back=(10, -18)), parent="trunk"),
    "plant": dict(front=["leaf-f", "leaf-l", "leaf-r", "flower"], back=["leaf-a", "leaf-b", "leaf-c", "leaf-d", "flower"],
                  pivot=dict(front=(3, -27), back=(-3, -22)), parent="trunk"),
    "leaf-l": dict(front=["leaf-l"], back=["leaf-a", "leaf-b"], pivot=dict(front=(-5, -28), back=(-6, -22)), parent="plant"),
    "leaf-r": dict(front=["leaf-r"], back=["leaf-c", "leaf-d"], pivot=dict(front=(8, -27), back=(3, -24)), parent="plant"),
    "leaf-f": dict(front=["leaf-f"], back=[], pivot=dict(front=(2, -30), back=(0, 0)), parent="plant"),
    "bud": dict(front=["flower"], back=["flower"], pivot=dict(front=(4, -29), back=(-3, -23)), parent="plant"),
    # the vines leave from under the leaves on the foe's side, beside the top of the head
    "vines": dict(front=["vines"], back=["vines"], pivot=dict(front=(-17, -28), back=(16, -24)), parent="trunk"),
}

# ---------------------------------------------------------------- the vines
VF, VB = (-17, -28), (16, -24)     # where the vines part sits (its origin): front, back
PARTS = {"vines": dict(name="Vines", z=dict(front=-2.5, back=-1.5), at=dict(front=VF, back=VB))}


def _curve(points, step=0.05):
    """Points along a Catmull-Rom curve through the given points."""
    p = [points[0]] + list(points) + [points[-1]]
    out = []
    for i in range(1, len(p) - 2):
        p0, p1, p2, p3 = p[i - 1], p[i], p[i + 1], p[i + 2]
        n = max(2, int(math.dist(p1, p2) / step))
        for k in range(n):
            t = k / n; t2, t3 = t * t, t * t * t
            out.append(tuple(0.5 * ((2 * p1[j]) + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t2
                                    + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t3) for j in (0, 1)))
    return out + [points[-1]]


def _line(points):
    """The curve as a one-pixel line, corners taken out."""
    px = []
    for x, y in _curve(points):
        q = (math.floor(x + 0.5), math.floor(y + 0.5))
        if px and px[-1] == q: continue
        if px and max(abs(q[0] - px[-1][0]), abs(q[1] - px[-1][1])) > 1:
            px.append(((px[-1][0] + q[0]) // 2, (px[-1][1] + q[1]) // 2))
        px.append(q)
    i = 1
    while i < len(px) - 1:
        a, c = px[i - 1], px[i + 1]
        if abs(a[0] - c[0]) == 1 and abs(a[1] - c[1]) == 1: px.pop(i)
        else: i += 1
    seen, out = set(), []
    for q in px:
        if q not in seen: seen.add(q); out.append(q)
    return out


def vine_picture(vines, origin):
    """Vines as a picture for the vines part: a core of bright green (9; its first pixels, in the shade under the
    leaves, 10) in a line of dark green (12), the tip a small knob. Points are sprite coordinates at rest."""
    core = {}
    for v in vines:
        line = _line(v["points"])
        for i, q in enumerate(line): core[q] = 10 if i < 3 else 9
        tx, ty = line[-1]
        for dx, dy in v["knob"]: core[(tx + dx, ty + dy)] = 9
    px = {}
    for (x, y) in core:
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            if (x + dx, y + dy) not in core: px[(x + dx, y + dy)] = 12
    px.update(core)
    x0, y0 = min(x for x, _ in px), min(y for _, y in px)
    x1, y1 = max(x for x, _ in px), max(y for _, y in px)
    rows = [" ".join(str(px[(x, y)]) if (x, y) in px else "." for x in range(x0, x1 + 1)) for y in range(y0, y1 + 1)]
    return dict(rows=rows, x=x0 - origin[0], y=y0 - origin[1])


R1, R2 = (-19, -30), (-16, -27)    # front: the upper and the lower vine's roots, hidden under the left leaf
B1, B2 = (15, -25), (18, -22)      # back: under the right leaf, above the back of the head
DOWN, BACKWARD = [(0, 0), (0, 1)], [(0, 0), (1, 0)]
VINES = {
    # just out from under the leaves
    "out": dict(front=[dict(points=[R1, (-24, -31), (-29, -30)], knob=[(0, 0), (-1, 0)]),
                        dict(points=[R2, (-21, -25), (-26, -23)], knob=[(0, 0), (-1, 0)])],
                 back=[dict(points=[B1, (21, -27), (26, -28)], knob=[(0, 0), (1, 0)]),
                       dict(points=[B2, (24, -22), (28, -21)], knob=[(0, 0), (1, 0)])]),
    # drawn up and back over the leaves, the tips curling back toward the bud: the wind-up
    "up": dict(front=[dict(points=[R1, (-24, -35), (-27, -42), (-25, -49), (-20, -53), (-16, -51)], knob=DOWN),
                       dict(points=[R2, (-20, -33), (-22, -40), (-19, -46), (-14, -48), (-11, -46)], knob=DOWN)],
                back=[dict(points=[B1, (20, -32), (22, -40), (19, -47), (14, -50), (11, -48)], knob=DOWN),
                      dict(points=[B2, (23, -29), (26, -37), (24, -44), (19, -46), (16, -44)], knob=DOWN)]),
    # swung forward over its head: the moment between the wind-up and the lash
    "swing": dict(front=[dict(points=[R1, (-24, -37), (-30, -42), (-36, -42), (-39, -39)], knob=DOWN),
                         dict(points=[R2, (-21, -33), (-27, -37), (-33, -37), (-36, -34)], knob=DOWN)],
                  back=[dict(points=[B1, (20, -33), (26, -39), (32, -40), (35, -37)], knob=DOWN),
                        dict(points=[B2, (23, -29), (29, -34), (35, -34), (38, -31)], knob=DOWN)]),
    # lashed out at the foe, nearly level, the tips curling down
    "lash": dict(front=[dict(points=[R1, (-26, -32), (-32, -32), (-38, -30), (-40, -27)], knob=DOWN),
                         dict(points=[R2, (-23, -25), (-29, -23), (-35, -20), (-37, -17)], knob=DOWN)],
                  back=[dict(points=[B1, (23, -29), (31, -33), (37, -36), (40, -34)], knob=DOWN),
                        dict(points=[B2, (26, -24), (33, -27), (39, -28), (41, -25)], knob=DOWN)]),
    # cracked down onto the foe, the tips down near the ground ahead of it
    "crack": dict(front=[dict(points=[R1, (-26, -31), (-32, -28), (-37, -21), (-39, -14), (-41, -11)], knob=BACKWARD),
                          dict(points=[R2, (-22, -24), (-27, -19), (-31, -12), (-33, -6), (-35, -4)], knob=BACKWARD)],
                   back=[dict(points=[B1, (24, -28), (31, -27), (36, -21), (38, -14), (40, -11)], knob=[(0, 0), (-1, 0)]),
                         dict(points=[B2, (26, -21), (31, -17), (33, -10), (34, -5), (36, -3)], knob=[(0, 0), (-1, 0)])]),
    # pulled back in, drooping
    "in": dict(front=[dict(points=[R1, (-25, -29), (-28, -26)], knob=DOWN),
                       dict(points=[R2, (-21, -23), (-23, -20)], knob=DOWN)],
                back=[dict(points=[B1, (21, -24), (24, -21)], knob=DOWN),
                      dict(points=[B2, (23, -19), (25, -16)], knob=DOWN)]),
}

# ---------------------------------------------------------------- new drawings
P = "poses/0002-ivysaur/"
# the eyes squeezed shut in pain (over the art's closed eyes, in the eye overlay's own coordinates): the far eye a ">"
# and the near eye a "<", both pointing to the middle of the face, a crease above the near eye
SQUEEZE = ([[x, y, 6] for x, y in [(3, 7), (4, 7), (13, 7), (14, 7), (18, 7), (19, 7), (14, 8), (15, 8), (16, 8), (17, 8), (18, 8)]]
           + [[x, y, 15] for x, y in [(2, 5), (3, 6), (2, 7)]]
           + [[x, y, 15] for x, y in [(18, 4), (17, 5), (16, 5), (15, 6), (16, 7), (17, 7), (18, 8)]]
           + [[x, y, 7] for x, y in [(14, 3), (15, 3)]])
DRAWINGS = {
    # the overlay sits at (-16, -16) on the head: its pixels in the head's coordinates
    "head-eyes-squeezed": dict(front=dict(copy=("head-eyes-closed", "front"), pixels=[[x - 16, y - 16, c] for x, y, c in SQUEEZE])),
    # the bud burst open (the flower drawing's own box)
    "flower-open": dict(front=dict(image=P + "flower-open-front.png", x=-17, y=-16),
                        back=dict(image=P + "flower-open-back.png", x=-16, y=-16)),
    **{f"vines-{k}": {view: vine_picture(v[view], VF if view == "front" else VB) for view in ("front", "back")}
       for k, v in VINES.items()},
}

SWAPS = {
    "mouth": dict(front=("head", {"shut": "head", "open": "head-2"})),
    "eyes": dict(front=("head-overlay", {"open": "head-eyes-open", "closed": "head-eyes-closed",
                                         "open2": "head-2-eyes-open", "closed2": "head-2-eyes-closed",
                                         "squeezed": "head-eyes-squeezed"})),
    "bloom": dict(front=("flower", {"shut": "flower", "open": "flower-open"}), back=("flower", {"shut": "flower", "open": "flower-open"})),
    "vine": dict(front=("vines", {"off": None, **{k: f"vines-{k}" for k in VINES}}),
                 back=("vines", {"off": None, **{k: f"vines-{k}" for k in VINES}})),
}

# the whole-body poses: each sits on the floor where the art is (`at`: how far the drawing's middle is from the art's)
POSES = {
    # fainting: the legs giving, the head hanging, eyes shut, mouth slack, the leaves wilting
    "slump": dict(front=P + "slump-front.png", back=P + "slump-back.png", at=dict(front=(-1, 0), back=(1, 0))),
    # knocked out flat on its belly, legs splayed limp, mouth open, the bud flopped over, the leaves limp on the ground
    "down": dict(front=P + "down-front.png", back=P + "down-back.png"),
    # asleep, lying down with its legs folded under it
    "sleep": dict(front=P + "sleep-front.png", back=P + "sleep-back.png"),
}

# The new pixels are lit like the art they stand for (tools/lighting/black2-white2/0002-ivysaur.py): the bud's petal
# lines are creases; the open mouths (rects in each PNG's own pixels) are a mouth; a dark patch wholly inside the skin
# is a spot. The opened bud's pale heart is the bud's inside, matte.
def to(name, colors): return {c: name for c in colors}
MOUTH = to("mouth, open", [14, 4, 3])
LIGHTING = dict(
    MATERIALS=[dict(name="mouth, open", shades=[14, 4, 3], base=1, finish=0.5, body=0),
               dict(name="bud, inside", shades=[3, 2, 1], base=2, finish=0.1, body=0.3)],
    RULES=[
        dict(drawings=["flower-open"], thin_all={14: "outline"}),
        dict(drawings=["flower-open"], colors={1: "bud, inside"}),
        dict(drawings=["pose-*"], interior={8: ([5, 6, 7], "frog skin, spots")}),
        dict(drawings=["pose-*"], thin_all={14: "outline"}),
        dict(view="front", drawings=["pose-slump"], rect=[13, 38, 13, 3], colors=MOUTH),
        dict(view="front", drawings=["pose-down"], rect=[13, 36, 13, 3], colors=MOUTH),
    ],
)

# ---------------------------------------------------------------- the moves
REST = {}
ROAR = {"mouth": "open", "eyes": "open2"}
YELP = {"mouth": "open", "eyes": "squeezed"}
WINCE = {"eyes": "squeezed"}
SHUT = {"eyes": "closed"}


def sit(drop, legs, rump=None):
    """The body lowered `drop` pixels onto legs squashed to `legs`."""
    rump = legs if rump is None else rump
    return {"trunk": dict(d=drop), "rump": dict(sy=rump, d=min(drop, 2)), "leg-l": dict(sy=legs), "leg-r": dict(sy=legs), "leg-b": dict(sy=legs)}


def leaves(a, front=1.0):
    """Leaves lifted by `a` degrees (negative: drooping); the one facing us flattens or lengthens instead."""
    return {"leaf-l": dict(rot=a), "leaf-r": dict(rot=-a), "leaf-f": dict(sy=front)}


def bud(scale=1.0, sx=None, turn=0):
    return {"bud": dict(sx=sx or scale, sy=scale, turn=turn)}


def whole(f=0, d=0, x=0, back_share=0.6):
    """The whole of it moved along the line to the foe (the back view travels less, to stay in its frame)."""
    return {"all": dict(front=dict(f=f, d=d, x=x), back=dict(f=round(f * back_share), d=d, x=x))}


def body(name, f=0, d=0, sx=1.0, sy=1.0, back_share=0.6):
    """A drawn whole-body pose, moved along the line to the foe and squashed about the feet."""
    return {"body": name, "all": dict(front=dict(f=f, d=d, sx=sx, sy=sy), back=dict(f=round(f * back_share), d=d, sx=sx, sy=sy))}


MOVES = {
    "Attack": dict(length=44, what="Vine Whip: braces, slips two vines out from under its leaves, draws them up and back, swings them over its head and lashes them out, cracks them down at the foe, pulls them back in", poses=[
        (0, REST),
        (3, {**whole(-1), **sit(1, 0.9), **leaves(4), "vine": "out"}),
        (6, {**whole(-2), **sit(2, 0.84), "head": dict(f=-1), **leaves(8, 0.96), **bud(turn=-4), "vine": "up"}),
        (10, {**whole(-3), **sit(3, 0.78), "head": dict(f=-1), **leaves(12, 0.94), **bud(turn=-6), "vine": "up", "vines": dict(rot=6)}),
        (12, {**whole(-1), **sit(2, 0.86), **leaves(4, 0.98), **bud(turn=-2), "vine": "swing"}),
        (14, {**whole(1), **sit(1, 0.94), "head": dict(f=1), **leaves(-4, 1.02), **bud(turn=4), **ROAR, "vine": "lash"}),
        (17, {**whole(2), **sit(2, 0.86), "head": dict(f=1), **leaves(-8, 1.04), **bud(turn=6), **ROAR, "vine": "crack"}),
        (21, {**whole(2), **sit(2, 0.86), "head": dict(f=1), **leaves(-6, 1.03), **bud(turn=3), **ROAR, "vine": "crack", "vines": dict(y=1)}),
        (25, {**whole(1), **sit(1, 0.92), **leaves(-2), "vine": "lash"}),
        (28, {**whole(1), **sit(1, 0.94), "vine": "out"}),
        (31, {**sit(1, 0.94), "vine": "in"}),
        (34, {**sit(0, 0.98)}),
        (38, REST)]),
    "Special": dict(length=54, what="from the bud: plants its feet and braces, trembling, eyes squeezed shut, leaves lifting and the bud swelling until it bursts open; holds braced and shouting, rocked back, then the bud closes", poses=[
        (0, REST),
        (3, {**sit(1, 0.9), **leaves(4, 0.98), **bud(1.03)}),
        (6, {**whole(-1), **sit(2, 0.82), **leaves(8, 0.95), **bud(1.05), **WINCE}),
        (9, {**whole(-1, x=1), **sit(2, 0.82), **leaves(10, 0.94), **bud(1.06), **WINCE}),
        (11, {**whole(-1), **sit(2, 0.82), **leaves(11, 0.94), **bud(1.07), **WINCE}),
        (13, {**whole(-1, x=1), **sit(3, 0.78), **leaves(12, 0.93), **bud(1.08), **WINCE}),
        (15, {**whole(-1), **sit(3, 0.78), **leaves(13, 0.93), **bud(1.08), **WINCE}),
        (17, {**whole(-1, x=1), **sit(3, 0.78), **leaves(14, 0.92), **bud(1.09), **WINCE}),
        # the bud bursts open, the leaves fling up, it shouts and is rocked back
        (19, {**whole(-1), **sit(2, 0.84), **leaves(18, 0.9), **bud(0.94, sx=0.96), "bloom": "open", **ROAR, "head": dict(d=-1)}),
        (21, {**whole(-2), **sit(1, 0.9), **leaves(22, 0.86), **bud(1.0), "bloom": "open", **ROAR, "head": dict(d=-1)}),
        (24, {**whole(-3), **sit(1, 0.9), **leaves(22, 0.86), "bloom": "open", **ROAR, "head": dict(d=-1)}),
        (27, {**whole(-3, x=1), **sit(1, 0.9), **leaves(21, 0.87), "bloom": "open", **ROAR, "head": dict(d=-1)}),
        (30, {**whole(-3), **sit(1, 0.9), **leaves(22, 0.86), "bloom": "open", **ROAR, "head": dict(d=-1)}),
        (33, {**whole(-2, x=1), **sit(1, 0.9), **leaves(20, 0.87), "bloom": "open", **ROAR, "head": dict(d=-1)}),
        (36, {**whole(-2), **sit(1, 0.9), **leaves(18, 0.88), "bloom": "open", **ROAR}),
        # the bud closes, swelling shut, and it settles
        (39, {**whole(-1), **sit(2, 0.84), **leaves(10, 0.94), **bud(1.04), "bloom": "open"}),
        (42, {**whole(-1), **sit(1, 0.9), **leaves(5, 0.97), **bud(1.03)}),
        (46, {**sit(1, 0.95), **leaves(2)}),
        (49, REST)]),
    "Hit": dict(length=30, what="is knocked back with a yelp, eyes squeezed shut in pain, leaves thrown up and the bud whipping", poses=[
        (0, REST),
        (2, {"all": dict(f=-4), **sit(1, 0.9), "head": dict(f=-2, d=-1), **bud(turn=10), **leaves(14, 0.92), **YELP}),
        (5, {"all": dict(f=-8), **sit(3, 0.75), "head": dict(f=-3), **bud(turn=-12), **leaves(20, 0.88), **YELP}),
        (9, {"all": dict(f=-7), **sit(1, 0.9), "head": dict(f=-1), **bud(turn=-14), **leaves(-6), **YELP}),
        (13, {"all": dict(f=-8), **sit(2, 0.82), "head": dict(f=-2), **bud(turn=-8), **leaves(-10, 1.06), **WINCE}),
        (17, {"all": dict(f=-5), **sit(1, 0.9), **bud(turn=5), **leaves(-4), **WINCE}),
        (21, {"all": dict(f=-2), **sit(0, 1.0), **bud(turn=-3)}),
        (25, REST)]),
    "Faint": dict(length=64, what="its eyes shut, it sways, its legs give and it slumps, head hanging, then collapses flat on its belly, knocked out, legs splayed and the bud flopped over", poses=[
        (0, REST),
        (4, {"head": dict(d=1), **SHUT}),
        (9, {"all": dict(f=-2), **sit(1, 0.9), "head": dict(f=-1, d=1), **bud(turn=5), **leaves(-4), **SHUT}),
        (14, {"all": dict(f=1), **sit(2, 0.84), "head": dict(f=1, d=2), **bud(turn=-5), **leaves(-8, 1.04), **SHUT}),
        (19, {"all": dict(f=-1), **sit(3, 0.76), "head": dict(d=3), **bud(turn=3), **leaves(-12, 1.06), **SHUT}),
        # the drawn slump starts no taller than the sagging art, and sinks on
        (24, body("slump", sx=1.02, sy=0.95)),
        (30, body("slump", f=1, d=1, sx=1.04, sy=0.91)),
        (34, body("down", f=2, sx=1.05, sy=0.86)),
        (37, body("down", f=2, d=-1)),
        (40, body("down", f=2, sx=1.02, sy=0.96)),
        (43, body("down", f=2))]),
    # breathing: the body sinks a pixel and rises again, in held steps
    "Sleep": dict(length=96, loop=True, what="asleep, lying down with its legs folded under it and its chin low, breathing slowly", poses=[
        (0, body("sleep")),
        (24, body("sleep", sy=0.985)),
        (36, body("sleep", sx=1.01, sy=0.97)),
        (60, body("sleep", sy=0.985)),
        (72, body("sleep"))]),
}
