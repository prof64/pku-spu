SPRITE = "black2-white2/0168-ariados.spu"
# Ariados: a big spider on four legs, two more held up over its back like spears. It rears up with those two
# drawn back and its foe-side legs raised, then lunges and stabs down; recoils with its legs flung up; and its
# legs give way: it sinks flat onto its belly, legs splayed, the two raised legs falling to its sides.
import math

# each leg: its parts, where it joins the body and where its tip rests, per view (a leg turns about its joint)
LEGS = {
    "L1": dict(front=(["foot-fl", "foot-sfl"], (5, -20), (15, -1)), back=(["asi-l1"], (-14, -18), (-24, -11))),
    "L2": dict(front=(["foot-bl", "foot-sbl"], (10, -25), (22, -6)), back=(["asi-l2a", "asi-l2b"], (-12, -20), (-27, -7))),
    "R1": dict(front=(["foot-fr", "foot-sfr"], (-17, -18), (-33, -6)), back=(["asi-r1a", "asi-r1b"], (9, -16), (23, -1))),
    "R2": dict(front=(["foot-br", "foot-sbr"], (-14, -23), (-29, -14)), back=(["asi-r2a", "asi-r2b"], (10, -15), (27, -8))),
}
GROUPS = {
    # what the legs hang from: it shifts and sinks while the feet stay put
    "core": dict(front=[], back=[], pivot=dict(front=(0, -8), back=(-3, -8))),
    "body": dict(front=["body", "syokkaku-moto"], back=["body"], pivot=dict(front=(4, -11), back=(-3, -4)), parent="core"),
    "head": dict(front=["head", "kiba-l", "kiba-r"], back=["atama"], pivot=dict(front=(-13, -5), back=(2, -16)), parent="core"),
    # the two legs held up over its back: the one on the foe's side and the far one
    "near": dict(front=["syokkaku-r"], back=["tuno-r"], pivot=dict(front=(-7, -31), back=(6, -26)), parent="body"),
    "far": dict(front=["syokkaku-l"], back=["tuno-l"], pivot=dict(front=(2, -27), back=(-9, -26)), parent="body"),
}
for _n, _l in LEGS.items():
    GROUPS[_n] = dict(front=_l["front"][0], back=_l["back"][0], pivot=dict(front=_l["front"][1], back=_l["back"][1]), parent="core")
SWAPS = {"eyes": dict(front=("head-overlay", {"open": "head-eyes-open", "closed": "head-eyes-closed"}),
                      back=("atama-overlay", {"open": "atama-eyes-open", "closed": "atama-eyes-closed"}))}
FOE = dict(front=(-1.0, 0.4), back=(1.0, -0.4))
REST = {}
SHUT = {"eyes": "closed"}


def per(v, view):
    return v[0 if view == "front" else 1] if isinstance(v, tuple) else v


def legs(lift=0, f=0, d=0, **own):
    """Every leg: its tip kept where it rests while the core is `f` toward the foe and `d` down (a number, or
    (front, back)), then raised by `lift` degrees (negative: tucked under); own=dict(R1=..) adds to one leg."""
    out = {}
    for name, l in LEGS.items():
        out[name] = {}
        for view in ("front", "back"):
            _, (rx, ry), (tx, ty) = l[view]
            dx, dy = FOE[view][0] * f, FOE[view][1] * f + per(d, view)
            a = math.degrees(math.atan2(ty - ry - dy, tx - rx - dx) - math.atan2(ty - ry, tx - rx))
            a = max(-50, min(50, (a + 180) % 360 - 180))
            up = lift + own.get(name, 0)
            out[name][view] = dict(rot=round(a + (up if tx < rx else -up)))
    return out


def sit(f=0, d=0, lift=0, **own):
    """The core shifted `f` toward the foe and `d` down, the feet planted."""
    return {"core": dict(front=dict(f=f, d=per(d, "front")), back=dict(f=f, d=per(d, "back"))), **legs(lift, f, d, **own)}


def spears(near, far=None):
    """The two raised legs leaning toward the foe by these degrees (negative: drawn back), a number or (front, back)."""
    far = near if far is None else far
    return {"near": dict(front=dict(turn=per(near, "front")), back=dict(turn=per(near, "back"))),
            "far": dict(front=dict(turn=per(far, "front")), back=dict(turn=per(far, "back")))}


def flop(near, far):
    """The two raised legs falling outward to its sides, by (front, back) degrees each."""
    return {"near": dict(front=dict(turn=near[0]), back=dict(turn=near[1])),
            "far": dict(front=dict(turn=-far[0]), back=dict(turn=-far[1]))}


DOWN = (5, 4)                                         # sunk until its belly is on the floor, per view
def lying(splay=-6, near=(70, 60), far=(50, 60), sy=0.92, **own):
    return {**sit(-1, DOWN, splay, **own), **flop(near, far), "body": dict(sy=sy), **SHUT}


MOVES = {
    "Attack": dict(length=48, what="rears up with its raised legs drawn back, lunges and stabs down at the foe", poses=[
        (0, REST),
        (3, {**sit(-1, 0), **spears(-10), "head": dict(d=-1)}),
        (6, {**sit(-2, (1, 0), R1=25, R2=25), **spears(-25), "head": dict(f=-1, d=-2), "body": dict(sy=1.03)}),
        (10, {**sit(-3, (1, -1), R1=45, R2=40), **spears(-38), "head": dict(f=-1, d=-3), "body": dict(sy=1.05)}),
        (14, {**sit(-4, (1, -1), R1=55, R2=50), **spears(-45), "head": dict(f=-1, d=-3), "body": dict(sy=1.06)}),
        (17, {"all": dict(f=5, d=-3), **legs(-10, R1=20, R2=20), **spears(30), "head": dict(d=-1)}),
        (20, {"all": dict(f=11, d=-1), **legs(-5, R1=-10, R2=-10), **spears((75, 60), 75)}),
        (23, {"all": dict(f=12), **sit(1, 2, R1=-15, R2=-15), **spears((88, 70), 88), "head": dict(f=2, d=1), "body": dict(sy=0.95)}),
        (28, {"all": dict(f=12), **sit(1, 1, R1=-10, R2=-10), **spears((82, 66), 82), "head": dict(f=1)}),
        (32, {"all": dict(f=7, d=-2), **legs(-5), **spears(40)}),
        (36, {"all": dict(f=3), **sit(0, 1), **spears(15)}),
        (40, {"all": dict(f=1), **spears(5)}),
        (43, REST)]),
    "Hit": dict(length=30, what="is knocked back with its eyes shut and its legs flung up, then cringes low", poses=[
        (0, REST),
        (2, {"all": dict(f=-5, d=-1), **legs(20), **spears(-30), "head": dict(f=-1), **SHUT}),
        (5, {"all": dict(f=-8, d=-1), **legs(28), **spears(-42), "head": dict(f=-2), **SHUT}),
        (9, {"all": dict(f=-7), **sit(0, 2, 8), **spears(-25), "head": dict(f=-1), **SHUT}),
        (13, {"all": dict(f=-7), **sit(0, 3), **spears(-15), **SHUT}),
        (17, {"all": dict(f=-4), **sit(0, 1), **spears(-8)}),
        (21, {"all": dict(f=-1), **spears(-3)}),
        (25, REST)]),
    "Faint": dict(length=60, what="shudders, its legs give way and it sinks flat, its raised legs falling to its sides", poses=[
        (0, REST),
        (4, {**sit(0, 1), **spears(-8), **SHUT}),
        (9, {**sit(0, 0), **spears(4), **SHUT}),
        (14, {**sit(-1, 2, 6), **flop((20, 15), (15, 15)), "body": dict(sy=0.97), **SHUT}),
        (19, {**sit(-1, 1, 4), **flop((30, 25), (22, 25)), **SHUT}),
        (24, {**sit(-1, (3, 2), 8), **flop((50, 45), (35, 45)), "body": dict(sy=0.95), **SHUT}),
        (28, {**lying(4, (78, 66), (55, 66), sy=0.88), "head": dict(d=1)}),
        (32, lying(-2, sy=0.9)),
        (36, lying()),
        (46, lying(R1=10)),
        (50, lying())]),
}
