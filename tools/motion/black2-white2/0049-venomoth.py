SPRITE = "black2-white2/0049-venomoth.spu"
# Venomoth: a moth that hovers. It attacks by rising with wings spread and swooping down into the foe, is
# knocked back through the air with its wings thrown shut, and faints by tumbling out of the air onto its side.
# Every part hangs from "whole-sprite" (at x = +10 in the front view, -10 in the back), so positions here are
# measured from it. The whole moth turns about the middle of its body.
PIVOT = dict(front=(0, -38), back=(2, -40))
GROUPS = {
    # each wing about its own root: narrowing it (sx) is the wing beat, as in the Idle
    "wl1": dict(front=["wing-l-2"], back=["hane-l1"], pivot=dict(front=(1, -32), back=(0, -44))),
    "wl2": dict(front=["wing-l"], back=["hane-l2"], pivot=dict(front=(2, -42), back=(-4, -39))),
    "wr1": dict(front=["wimg-r"], back=["hane-r1"], pivot=dict(front=(-3, -33), back=(2, -43))),
    "wr2": dict(front=["wing-r"], back=["hane-r2"], pivot=dict(front=(3, -43), back=(5, -41))),
    "head": dict(front=["head"], back=["atama"], pivot=dict(front=(-6, -48), back=(6, -49))),
    "abdomen": dict(front=["body"], back=["body2"], pivot=dict(front=(-1, -30), back=(0, -31))),
}
SWAPS = {}   # its eyes have no closed drawing

def wings(s, r=0):
    """Wing beat: s is how wide the wings show (1 at rest, small when swept together), r how far they swing in."""
    return {"wl1": dict(sx=s, rot=-r), "wl2": dict(sx=s, rot=-r), "wr1": dict(sx=s, rot=r), "wr2": dict(sx=s, rot=r)}
def at(f=0, d=0, **kw): return {"all": dict(f=f, d=d, **kw)}
def head(a): return {"head": dict(turn=a)}
def abd(a): return {"abdomen": dict(turn=a)}
REST = {}
# on the floor on its side: the whole moth turned a quarter away from the foe. The wing underneath lies spread on
# the floor (toward the viewer), the one on top is folded along the body. Which wing is underneath differs per view.
def lying(under, top):
    u, t = dict(sx=under), dict(sx=top)
    return {"wl1": dict(front=t, back=u), "wl2": dict(front=t, back=u), "wr1": dict(front=u, back=t), "wr2": dict(front=u, back=t)}
def down(drop, under=0.8, top=0.3, h=-20, turn=-90, f=-3):
    return {"all": dict(front=dict(f=f, d=drop + 3, turn=turn), back=dict(f=f, d=drop, turn=turn)), **lying(under, top), **head(h), **abd(10)}

MOVES = {
    "Attack": dict(length=54, what="rises with wings spread, swoops down into the foe, flutters back", poses=[
        (0, REST),
        (3, {**at(-2, -3), **wings(0.6, 10), **abd(-6)}),
        (6, {**at(-4, -6), **wings(1.2), **head(-8), **abd(-12)}),
        (10, {**at(-5, -8), **wings(1.3), **head(-12), **abd(-16)}),
        (15, {**at(-5, -7), **wings(1.25), **head(-12), **abd(-16)}),
        (18, {**at(2, -2), **wings(0.5, 12), **head(6), **abd(8)}),
        (20, {**at(8, 2), **wings(0.3, 18), **head(14), **abd(16)}),
        (22, {**at(13, 5), **wings(0.3, 18), **head(16), **abd(18)}),
        (24, {**at(14, 5), **wings(1.3), **head(10), **abd(6)}),
        (29, {**at(13, 4), **wings(0.7, 8), **head(4)}),
        (33, {**at(9, 1), **wings(1.15), **abd(-8)}),
        (37, {**at(5, -2), **wings(0.45, 14), **abd(-10)}),
        (41, {**at(2, -1), **wings(1.15), **abd(-4)}),
        (45, {**at(0, 1), **wings(0.6, 10)}),
        (48, REST)]),
    "Hit": dict(length=30, what="knocked back through the air, wings thrown shut, then beats its way level", poses=[
        (0, REST),
        (2, {**at(-5, -2), **wings(0.3, 18), **head(-14), **abd(-14)}),
        (4, {**at(-8, -3), **wings(0.25, 20), **head(-20), **abd(-20)}),
        (8, {**at(-9, 0), **wings(0.4, 16), **head(-16), **abd(-14)}),
        (11, {**at(-8, 3), **wings(1.2), **head(-8), **abd(-6)}),
        (14, {**at(-6, 1), **wings(0.4, 14), **head(-10), **abd(6)}),
        (17, {**at(-4, -2), **wings(1.2), **head(-4)}),
        (20, {**at(-2, 0), **wings(0.6, 10)}),
        (23, {**at(-1, 1), **wings(1.1)}),
        (26, REST)]),
    "Faint": dict(length=60, what="its wing beat falters, it tumbles out of the air onto its side and lies still", poses=[
        (0, REST),
        (4, {**at(0, 2), **wings(0.5, 12), **head(-6)}),
        (8, {**at(-1, 0), **wings(1.15), **head(-4)}),
        (13, {**at(-1, 4), **wings(0.4, 14), **head(-12), **abd(6)}),
        (18, {**at(-2, 3), **wings(0.9), **head(-10), **abd(4)}),
        (23, {**at(-2, 7), **wings(0.35, 16), **head(-18), **abd(10)}),
        (27, down(7, 0.3, 0.3, -20, -30, -2)),
        (30, down(10, 0.3, 0.3, -20, -62, -3)),
        (33, down(14, 0.5, 0.3)),
        (36, down(12, 0.9, 0.3, -10)),
        (39, down(10, 0.7, 0.45, -24)),
        (42, down(12, 0.8, 0.3, -20))]),
}
