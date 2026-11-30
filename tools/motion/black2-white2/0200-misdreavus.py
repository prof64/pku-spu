SPRITE = "black2-white2/0200-misdreavus.spu"
# Misdreavus: a floating ghost head. It attacks by rearing back and swooping into the foe (Astonish),
# is knocked back with its eyes shut, and faints by sinking to the floor and toppling onto its side.
# Everything turns and squashes about the middle of the head (it floats; there are no feet).
PIVOT = dict(front=(-1, -40), back=(-4, -31))
GROUPS = {
    # hair spikes, each about where it joins the head; "near" ones are on the foe's side, "far" ones away
    "near1": dict(front=["kami-l"], back=["maegami-r"], pivot=dict(front=(-6, -42), back=(6, -33))),
    "near2": dict(front=["maegami-l"], back=["kami-r"], pivot=dict(front=(-5, -46), back=(1, -33))),
    "top": dict(front=["kami-c"], back=["maegami-l"], pivot=dict(front=(4, -45), back=(-5, -39))),
    "far1": dict(front=["kami-r"], back=["kami-c"], pivot=dict(front=(9, -41), back=(-8, -33))),
    "far2": dict(front=["maegami-r"], back=["kami-l"], pivot=dict(front=(2, -46), back=(-5, -37))),
    # the wispy tail under the head
    "wisp": dict(front=["body"], back=["body"], pivot=dict(front=(4, -32), back=(-1, -23))),
}
SWAPS = {"eyes": dict(front=("face-overlay", {"open": "face-eyes-open", "closed": "face-eyes-closed"}))}
HAIR = ("near1", "near2", "top", "far1", "far2")
SHUT = {"eyes": "closed"}


def hair(a, wisp=None):
    """Every spike leaning the same way: positive toward the foe (it lags when the head pulls back)."""
    k = {"near1": 1.0, "near2": 0.8, "top": 1.1, "far1": 1.0, "far2": 0.8}
    out = {g: dict(turn=round(a * k[g], 1)) for g in HAIR}
    out["wisp"] = dict(turn=a if wisp is None else wisp)
    return out


def limp(a):
    """Spikes fall open, away from the middle of the head."""
    return {"near1": dict(turn=a), "near2": dict(turn=a * 0.6), "top": dict(turn=-a * 0.3),
            "far1": dict(turn=-a), "far2": dict(turn=-a * 0.6), "wisp": dict(turn=-a * 0.8)}


def at(df, db, **kw):
    """The whole ghost, with its own drop per view (the front floats 20 px up, the back 10)."""
    return {"all": dict(front=dict(d=df, **kw), back=dict(d=db, **kw))}


REST = {}
MOVES = {
    "Attack": dict(length=48, what="rears back, then swoops into the foe and drifts back", poses=[
        (0, REST),
        (4, {"all": dict(f=-3, d=-2), **hair(6)}),
        (8, {"all": dict(f=-6, d=-4, sy=1.03), **hair(10)}),
        (13, {"all": dict(f=-7, d=-5, sx=0.97, sy=1.05), **hair(13)}),
        (17, {"all": dict(f=4, d=-1, sx=1.05, sy=0.96), **hair(-12)}),
        (19, {"all": dict(f=10, d=0, sx=1.06, sy=0.95), **hair(-18)}),
        (21, {"all": dict(f=13, d=1, sx=1.08, sy=0.93), **hair(-8)}),
        (24, {"all": dict(f=12, d=1, sx=1.04, sy=0.97), **hair(9)}),
        (28, {"all": dict(f=12, d=0), **hair(3)}),
        (32, {"all": dict(f=7, d=-2), **hair(5)}),
        (36, {"all": dict(f=3, d=-1), **hair(2)}),
        (40, {"all": dict(f=1), **hair(-2)}),
        (44, REST)]),
    "Hit": dict(length=28, what="knocked back with its eyes shut, then floats back", poses=[
        (0, REST),
        (2, {"all": dict(f=-5, d=-1, sx=0.94, sy=1.05), **SHUT, **hair(16)}),
        (5, {"all": dict(f=-8, d=-2, sx=0.96, sy=1.03), **SHUT, **hair(20)}),
        (9, {"all": dict(f=-6, d=-1), **SHUT, **hair(8)}),
        (13, {"all": dict(f=-7, d=-1), **SHUT, **hair(12)}),
        (17, {"all": dict(f=-4), **hair(3)}),
        (21, {"all": dict(f=-1), **hair(-3)}),
        (25, REST)]),
    # it floats 20 px up in front and 10 in back: it drops all the way to the floor and slumps there,
    # squashed flat (d is worked out so the bottom of the squashed ghost rests on the floor)
    "Faint": dict(length=58, what="its eyes close, it sags, drops to the floor and slumps flat", poses=[
        (0, REST),
        (4, {"all": dict(d=-2, sy=1.03), **SHUT, **hair(6)}),
        (9, {**at(2, 1, sx=1.02, sy=0.98), **SHUT, **limp(6)}),
        (15, {**at(5, 3, f=-2), **SHUT, **limp(10)}),
        (21, {**at(9, 5, f=-1), **SHUT, **limp(12)}),
        (25, {**at(14, 7, f=-2, sx=0.97, sy=1.04), **SHUT, **limp(8)}),
        (28, {**at(24, 14, f=-2, sx=1.14, sy=0.82), **SHUT, **limp(22)}),
        (31, {**at(18, 8, f=-2, sx=1.04, sy=0.95), **SHUT, **limp(14)}),
        (35, {**at(23, 13, f=-2, sx=1.1, sy=0.86), **SHUT, **limp(18)}),
        (40, {**at(23, 13, f=-2, sx=1.12, sy=0.84), **SHUT, **limp(20)})]),
}
