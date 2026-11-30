import math
SPRITE = "black2-white2/0108-lickitung.spu"
# Lickitung: a round, heavy licker. It attacks with its own move, a long lash of the tongue (the tongue-out
# drawings its Idle already has), jolts back with the tongue flapping when struck, and topples onto its back.
GROUPS = {
    # everything above the feet squashes about the floor
    "upper": dict(front=["karada", "asi01", "asi02", "o"], back=["body01", "r-leg01", "l-leg01", "tail01"],
                  pivot=dict(front=(8, 0), back=(2, 0))),
    # the head and the tongue slide together; the head alone nods (about the point the Idle nods it on)
    "face": dict(front=[], back=[], pivot=dict(front=(1, -33), back=(5, -34)), parent="upper"),
    "head": dict(front=["atama"], back=["head01"], pivot=dict(front=(1, -33), back=(5, -34)), parent="face"),
    # the tongue is three pieces, mouth to tip, each about its own joint
    "t1": dict(front=["sita1"], back=["ton01"], pivot=dict(front=(1, -36), back=(14, -36)), parent="face"),
    "t2": dict(front=["sita2"], back=["ton02"], pivot=dict(front=(-6, -31), back=(18, -30)), parent="face"),
    "t3": dict(front=["sita3"], back=["ton03"], pivot=dict(front=(-9, -25), back=(19, -23)), parent="face"),
    "arm-r": dict(front=["te01"], back=["r-arm01"], pivot=dict(front=(-6, -33), back=(8, -31)), parent="upper"),
    "arm-l": dict(front=["te02"], back=["l-arm01"], pivot=dict(front=(12, -32), back=(-3, -32)), parent="upper"),
    "tail": dict(front=["o"], back=["tail01"], pivot=dict(front=(12, -18), back=(-3, -12)), parent="upper"),
}
SWAPS = {
    "eyes": dict(front=("atama-overlay", {"open": "atama-eyes-open", "closed": "atama-eyes-closed"}),
                 back=("head01-overlay", {"open": "head01-eyes-open", "closed": "head01-eyes-closed"})),
    "tip": dict(front=("sita3", {"down": "sita3", "out": "sita3-2"}), back=("ton03", {"down": "ton03", "out": "ton03-2"})),
    "mid": dict(back=("ton02", {"down": "ton02", "out": "ton02-2"})),
}
JOINTS = dict(front=[(1, -36), (-6, -31), (-9, -25)], back=[(14, -36), (18, -30), (19, -23)])
TOWARD = dict(front=1, back=-1)       # which way on screen the hanging tongue swings toward the foe


def hang(a, b=0, c=0, k=1.0):
    """The hanging tongue swung toward the foe: a at the mouth, b more at the middle, c more at the tip; k its length."""
    out = {"t1": {}, "t2": {}, "t3": {}}
    for view, (j1, j2, j3) in JOINTS.items():
        s = TOWARD[view]; A1, A2, A3 = s * a, s * (a + b), s * (a + b + c)
        def turn(v, deg):
            co, si = math.cos(math.radians(deg)), math.sin(math.radians(deg))
            return (k * (co * v[0] - si * v[1]), k * (si * v[0] + co * v[1]))
        d2 = turn((j2[0] - j1[0], j2[1] - j1[1]), A1); n2 = (j1[0] + d2[0], j1[1] + d2[1])
        d3 = turn((j3[0] - j2[0], j3[1] - j2[1]), A2); n3 = (n2[0] + d3[0], n2[1] + d3[1])
        out["t1"][view] = dict(rot=A1, sy=k)
        out["t2"][view] = dict(x=n2[0] - j2[0], y=n2[1] - j2[1], rot=A2, sy=k)
        out["t3"][view] = dict(x=n3[0] - j3[0], y=n3[1] - j3[1], rot=A3, sy=k)
    return out


def arms(a, b=None): return {"arm-r": dict(turn=a), "arm-l": dict(turn=a if b is None else b)}
# the far arm, seen from behind, shows only above the back: tucked down when the body goes flat
def limp(a, tuck): return {"arm-r": dict(turn=a), "arm-l": dict(front=dict(turn=a), back=dict(turn=a, y=tuck))}
def tail(a): return {"tail": dict(turn=a)}
REST = {}
SHUT = {"eyes": "closed"}
# the three tongue poses of the Idle's own lick: starting to rise, straight out, coming back
RISE = {"head": dict(front=dict(y=2, rot=4), back=dict(y=2, rot=-5)),
        "t1": dict(front=dict(y=2, rot=9.4, sy=0.88), back=dict(x=1, rot=-18.7, sy=0.88)),
        "t2": dict(front=dict(x=-1, y=2, rot=18.7, sy=0.69), back=dict(x=3, y=3, rot=-56.2, sx=0.94, sy=0.88)),
        "t3": dict(front=dict(x=-3, rot=12.5, sy=0.69), back=dict(x=9, rot=-40, sx=1.1, sy=0.8))}
def out(reach=1.05):
    return {"head": dict(front=dict(y=4, rot=8), back=dict(x=-1, y=4, rot=-10)),
            "t1": dict(front=dict(x=-1, y=3, rot=15, sy=0.8), back=dict(y=2, rot=-30, sy=0.8)),
            "t2": dict(front=dict(x=-3, y=1, rot=30, sy=0.5), back=dict(x=-1)),
            "t3": dict(front=dict(x=-1, y=-3, sx=reach), back=dict(x=12 + round((reach - 1.05) * 12), y=-5, sx=reach)),
            "tip": "out", "mid": "out"}
BACK = {"head": dict(front=dict(y=3, rot=6), back=dict(x=-1, y=3, rot=-7.5)),
        "t1": dict(front=dict(y=3, rot=11.2, sy=0.85), back=dict(y=1, rot=-22.5, sy=0.85)),
        "t2": dict(front=dict(x=-2, y=3, rot=22.5, sy=0.62), back=dict(rot=10)),
        "t3": dict(front=dict(x=2, sy=0.8), back=dict(x=12, y=-2, rot=20, sy=0.8)),
        "tip": "out", "mid": "out"}
# flat on its belly: the body squashed to the floor (and bulging a little), the head and tongue kept their
# own size and dropped by `drop` pixels, `fwd` toward the foe
def flop(s, drop, fwd=0, wide=1.0):
    # seen from behind, the head would sink out of sight into the back: there it drops less and lies further forward
    return {"upper": dict(sy=s, sx=wide),
            "face": dict(front=dict(sy=1 / s, sx=1 / wide, d=drop / s, f=fwd),
                         back=dict(sy=1 / s, sx=1 / wide, d=0.55 * drop / s, f=fwd, x=0.4 * drop))}

MOVES = {
    "Attack": dict(length=50, what="rears back, then lunges and lashes its tongue straight out", poses=[
        (0, REST),
        (3, {"upper": dict(sy=0.96), "face": dict(f=-1), **hang(-5, -3, 0)}),
        (6, {"all": dict(f=-3), "upper": dict(sy=0.91), "face": dict(f=-3, d=-1), **hang(-10, -8, -6, 0.9), **arms(-15), **tail(-6)}),
        (13, {"all": dict(f=-4), "upper": dict(sy=0.88), "face": dict(f=-4, d=-1), **hang(-14, -10, -8, 0.85), **arms(-22), **tail(-10)}),
        (16, {"all": dict(f=3, d=-2), "upper": dict(sy=1.04), "face": dict(f=1), **RISE, **arms(10)}),
        (19, {"all": dict(f=8), "upper": dict(sy=1.02), "face": dict(f=2), **out(1.2), **arms(20), **tail(8)}),
        (22, {"all": dict(f=9), "face": dict(f=3), **out(1.3), **arms(25), **tail(10)}),
        (29, {"all": dict(f=8), "upper": dict(sy=0.98), "face": dict(f=2), **out(1.1), **arms(18), **tail(6)}),
        (33, {"all": dict(f=4), "upper": dict(sy=0.97), **BACK, **arms(8)}),
        (38, {"all": dict(f=1), "upper": dict(sy=0.96), **hang(8, 6, 4)}),
        (42, {**hang(-4, -3, 0)}),
        (45, REST)]),
    "Hit": dict(length=30, what="jolts back with its eyes shut, tongue flapping", poses=[
        (0, REST),
        (2, {"all": dict(f=-4), "upper": dict(sy=0.95), "face": dict(f=-4, d=-2), **SHUT, **hang(10, 6, 4), **arms(-20), **tail(-8)}),
        (5, {"all": dict(f=-8), "upper": dict(sy=0.91), "face": dict(f=-5, d=-2), **SHUT, **hang(16, 10, 6), **arms(-30), **tail(-14)}),
        (9, {"all": dict(f=-7), "upper": dict(sy=0.94), "face": dict(f=-3, d=-1), **SHUT, **hang(4, 2, 0), **arms(-18), **tail(-8)}),
        (13, {"all": dict(f=-7), "upper": dict(sy=0.93), "face": dict(f=-4, d=-1), **SHUT, **hang(-10, -8, -4), **arms(-24), **tail(-10)}),
        (17, {"all": dict(f=-4), "upper": dict(sy=0.97), "face": dict(f=-1), **SHUT, **hang(5, 3, 0), **arms(-10), **tail(-4)}),
        (21, {"all": dict(f=-2), **hang(-3, -2, 0)}),
        (25, REST)]),
    "Faint": dict(length=60, what="sways, its legs give way and it flops flat on its belly, tongue spilled out on the floor", poses=[
        (0, REST),
        (5, {"all": dict(f=-2), "face": dict(f=-1), **SHUT, **hang(8, 5, 3)}),
        (11, {"all": dict(f=1), **flop(0.97, 2, 2), **SHUT, **hang(-6, -5, -3), **arms(8)}),
        (17, {"all": dict(f=-1), **flop(0.93, 3, -2), **SHUT, **hang(10, 8, 4), **arms(16)}),
        (23, {**flop(0.82, 7, 2, 1.03), **SHUT, **RISE, **limp(24, 5), **tail(-6)}),
        (27, {**flop(0.7, 11, 5, 1.05), **SHUT, **out(1.05), **limp(30, 10), **tail(-12)}),
        (30, {**flop(0.6, 16, 6, 1.08), **SHUT, **out(1.15), **limp(36, 14), **tail(-18)}),
        (34, {**flop(0.68, 13, 6, 1.06), **SHUT, **out(1.05), **limp(30, 10), **tail(-14)}),
        (38, {**flop(0.64, 14, 6, 1.07), **SHUT, **out(1.1), **limp(34, 12), **tail(-16)})]),
}
