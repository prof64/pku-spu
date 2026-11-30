SPRITE = "black2-white2/0167-spinarak.spu"
# Spinarak: a small spider, low on six short legs. It crouches and pounces with its fangs spread, then bites;
# flinches back with its legs flung up; and is bowled over backward onto its back, where its legs curl in.
import math

# each leg: where it joins the body and where its tip rests, per view (the legs turn about the joint)
LEGS = {
    "l1": dict(front=("l-leg01", (10, -10), (18, -2)), back=("l-leg01", (-7, -18), (-16, -16))),
    "l2": dict(front=("l-leg02", (11, -14), (23, -8)), back=("l-leg02", (-9, -14), (-18, -11))),
    "l3": dict(front=("l-leg03", (14, -17), (24, -13)), back=("l-leg03", (-11, -10), (-20, -4))),
    "r1": dict(front=("r-leg01", (-8, -10), (-16, -5)), back=("r-leg01", (11, -17), (21, -12))),
    "r2": dict(front=("r-leg02", (-7, -15), (-15, -12)), back=("r-leg02", (8, -13), (20, -7))),
    "r3": dict(front=("r-leg03", (-6, -19), (-14, -18)), back=("r-leg03", (7, -9), (15, -1))),
}
GROUPS = {
    # head, fangs and abdomen: the legs hang from it, so it can sink and shift while the feet stay put
    "core": dict(front=[], back=[], pivot=dict(front=(2, -8), back=(1, -8))),
    "head": dict(front=["head01"], back=["head01"], pivot=dict(front=(0, -12), back=(3, -17)), parent="core"),
    "fang-l": dict(front=["l-fang01"], back=[], pivot=dict(front=(1, -5), back=(0, 0)), parent="head"),
    "fang-r": dict(front=["r-fang"], back=[], pivot=dict(front=(-7, -6), back=(0, 0)), parent="head"),
    "abdomen": dict(front=["body01"], back=["body01"], pivot=dict(front=(3, -14), back=(0, -12)), parent="core"),
}
for _n, _l in LEGS.items():
    GROUPS[_n] = dict(front=[_l["front"][0]], back=[_l["back"][0]], pivot=dict(front=_l["front"][1], back=_l["back"][1]), parent="core")
PIVOT = dict(front=(2, -12), back=(1, -12))          # the middle of the body: what it rolls about
SWAPS = {"eyes": dict(front=("head01-overlay", {"open": "head01-eyes-open", "closed": "head01-eyes-closed"}),
                      back=("head01-overlay", {"open": "head01-eyes-open", "closed": "head01-eyes-closed"}))}
FOE = dict(front=(-1.0, 0.4), back=(1.0, -0.4))
REST = {}
SHUT = {"eyes": "closed"}

def legs(lift=0, f=0, d=0, front=0, **own):
    """Every leg: tips kept where they rest while the core is `f` toward the foe and `d` down, then raised
    by `lift` degrees (negative: tucked under); `front` more for the first pair; own=dict(l1=..) adds per leg."""
    out = {}
    for name, l in LEGS.items():
        per = {}
        for view in ("front", "back"):
            _, (rx, ry), (tx, ty) = l[view]
            dx, dy = FOE[view][0] * f, FOE[view][1] * f + d
            a = math.degrees(math.atan2(ty - ry - dy, tx - rx - dx) - math.atan2(ty - ry, tx - rx))
            a = max(-50, min(50, (a + 180) % 360 - 180))
            up = lift + (front if name.endswith("1") else 0) + own.get(name, 0)
            per[view] = dict(rot=round(a + (up if tx < rx else -up)))
        out[name] = per
    return out

def sit(f=0, d=0, lift=0, **kw):                      # the core shifted, feet planted
    return {"core": dict(f=f, d=d), **legs(lift, f, d, **kw)}
def fangs(n):                                        # 0 shut .. 1 spread wide (the Idle's own spread)
    return {"fang-l": dict(front=dict(rot=-40 * n)), "fang-r": dict(front=dict(rot=30 * n))}

# on its back: half a turn away from the foe, lifted so its back rests on the floor
BACK = dict(front=0, back=0)
def over(turn, drop=0, lift=0, f=0, **kw):
    return {"all": dict(front=dict(turn=turn, d=BACK["front"] * (turn / -180) + drop, f=f),
                        back=dict(turn=turn, d=BACK["back"] * (turn / -180) + drop, f=f)), **SHUT, **legs(lift), **kw}

MOVES = {
    "Attack": dict(length=46, what="crouches, pounces with its fangs spread and bites, hops back", poses=[
        (0, REST),
        (3, sit(-1, 1)),
        (6, {**sit(-2, 2), **fangs(0.5), "abdomen": dict(d=-1)}),
        (12, {**sit(-3, 3), **fangs(1), "abdomen": dict(d=-1)}),
        (15, {"all": dict(f=5, d=-4), **legs(-20, front=45), **fangs(1)}),
        (18, {"all": dict(f=12, d=-5), **legs(-30, front=60), **fangs(1), "abdomen": dict(f=-1)}),
        (21, {"all": dict(f=13), **sit(1, 2), **fangs(0), "head": dict(f=1)}),
        (25, {"all": dict(f=13), **sit(1, 1), **fangs(0), "head": dict(f=1)}),
        (29, {"all": dict(f=13), **fangs(0.5)}),
        (33, {"all": dict(f=6, d=-3), **legs(-15)}),
        (37, {"all": dict(f=1), **sit(0, 1)}),
        (41, REST)]),
    "Hit": dict(length=28, what="is knocked back with its eyes shut and its legs flung up, then cringes low", poses=[
        (0, REST),
        (2, {"all": dict(f=-4, d=-1), **legs(30), "head": dict(f=-1), **SHUT}),
        (5, {"all": dict(f=-7, d=-1), **legs(42), "head": dict(f=-2), "abdomen": dict(f=1), **SHUT}),
        (9, {"all": dict(f=-6), **sit(0, 1, 10), "head": dict(f=-1), **SHUT}),
        (13, {"all": dict(f=-6), **sit(0, 2), **SHUT}),
        (17, {"all": dict(f=-3), **sit(0, 1)}),
        (21, {"all": dict(f=-1)}),
        (24, REST)]),
    "Faint": dict(length=58, what="its legs buckle, it is bowled over onto its back and its legs curl in", poses=[
        (0, REST),
        (4, {**sit(0, 1), **SHUT}),
        (9, {**sit(-1, 3), "head": dict(d=1), **SHUT}),
        (14, {**sit(0, 1), **SHUT}),
        (19, {**sit(-1, 3), "head": dict(d=1), **SHUT}),
        (23, over(-50, -4, 20, f=-2)),
        (26, over(-115, -6, 30, f=-4)),
        (29, over(-180, -3, 35, f=-5)),
        (32, over(-180, 0, 15, f=-5)),
        (36, over(-180, -2, 0, f=-5)),
        (40, over(-180, 0, -20, f=-5)),
        (46, over(-180, 0, -40, f=-5)),
        (52, over(-180, 0, -32, f=-5))]),
}
