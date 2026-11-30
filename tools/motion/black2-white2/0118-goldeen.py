SPRITE = "black2-white2/0118-goldeen.spu"
# Goldeen: a small fish that hangs in the air. It darts forward and jabs with its horn, is knocked back
# nose up when struck, and faints by rolling belly up and sinking to the floor.
PIVOT = dict(front=(-3, -32), back=(6, -38))          # the middle of the body: it has no feet
GROUPS = {
    # the three lobes of the tail fan about the tail's root; each lobe also turns and flattens about its own base
    "tail": dict(front=["tail1", "tail2", "tail3"], back=["obire1", "obire2", "obire3"], pivot=dict(front=(9, -29), back=(-13, -31))),
    "lobe-main": dict(front=["tail1"], back=["obire2"], pivot=dict(front=(9, -28), back=(-17, -32)), parent="tail"),
    "lobe-up": dict(front=["tail2"], back=["obire3"], pivot=dict(front=(7, -30), back=(-13, -30)), parent="tail"),
    "lobe-in": dict(front=["tail3"], back=["obire1"], pivot=dict(front=(11, -28), back=(-12, -31)), parent="tail"),
    "fin": dict(front=["hand-r"], back=["hire"], pivot=dict(front=(5, -33), back=(5, -37))),
    "fin-far": dict(front=["hand-l"], back=[], pivot=dict(front=(-5, -34), back=(0, 0))),
    "dorsal": dict(front=["sebire"], back=["sebire"], pivot=dict(front=(7, -35), back=(-5, -39))),
}
SWAPS = {
    "eyes": dict(front=("body-overlay", {"open": "body-eyes-open", "closed": "body-eyes-closed"}),
                 back=("karada-overlay", {"open": "karada-eyes-open", "closed": "karada-eyes-closed"})),
    "mouth": dict(front=("mouse", {"open": "mouse", "shut": "mouse-2"})),
}

REST = {}
SHUT = {"eyes": "closed"}
def tail(turn=0, flat=1.0, up=None):
    """The tail swung up (+) or down (-) about its root, its lobes flattened to `flat` of their height."""
    return {"tail": dict(turn=turn), "lobe-main": dict(sy=flat), "lobe-up": dict(sy=flat if up is None else up), "lobe-in": dict(sy=flat)}
def fins(s=1.0, turn=0): return {"fin": dict(sy=s, turn=turn), "fin-far": dict(sy=s, turn=turn)}
# belly up: the whole fish flipped top to bottom about its middle, `drop` pixels lower
def belly(drop, f=0, **more): return {"all": dict(sy=-1, d=drop, f=f), **SHUT, "mouth": "open", **more}
def limp(k, flat=1.0):
    """Belly up, the tail sagging to the floor: each lobe turned about its own base (screen degrees, so per view)."""
    return {"lobe-main": dict(front=dict(rot=14 * k, sy=flat), back=dict(rot=-34 * k, sy=flat)),
            "lobe-up": dict(front=dict(rot=-34 * k, sy=flat), back=dict(rot=-40 * k, sy=flat)),
            "lobe-in": dict(front=dict(rot=-10 * k, sy=flat), back=dict(rot=-20 * k, sy=flat))}

MOVES = {
    "Attack": dict(length=44, what="draws back, darts forward horn first and jabs upward, swims back", poses=[
        (0, REST),
        (3, {"all": dict(f=-3, sx=0.96), **tail(8), **fins(0.8)}),
        (6, {"all": dict(f=-7, d=-2, sx=0.91, sy=1.05), **tail(16, 0.85), **fins(0.55), "mouth": "shut"}),
        (12, {"all": dict(f=-9, d=-3, sx=0.88, sy=1.07), **tail(22, 0.8), **fins(0.5), "mouth": "shut"}),
        (15, {"all": dict(f=3, sx=1.05, sy=0.97), **tail(-8, 0.85), **fins(0.5), "dorsal": dict(sy=0.8), "mouth": "shut"}),
        (18, {"all": dict(f=13, sx=1.07, sy=0.96), **tail(-12, 0.75), **fins(0.45), "dorsal": dict(sy=0.7), "mouth": "open"}),
        (21, {"all": dict(f=14, d=-2, turn=-12), **tail(12, 0.8), **fins(1.15, -10), "mouth": "open"}),
        (25, {"all": dict(f=13), **tail(4), **fins(1.1), "mouth": "open"}),
        (30, {"all": dict(f=7, sx=0.97), **tail(12, 0.9), **fins(0.8)}),
        (35, {"all": dict(f=2), **tail(-6), **fins(0.9)}),
        (39, REST)]),
    "Hit": dict(length=28, what="knocked back nose up with its eyes shut, wobbles, steadies", poses=[
        (0, REST),
        (2, {"all": dict(f=-5, turn=-10, sx=0.93), **SHUT, **tail(-16, 0.8), **fins(1.2, -12), "mouth": "open"}),
        (5, {"all": dict(f=-9, d=-1, turn=-15, sx=0.9), **SHUT, **tail(-18, 0.75), **fins(1.25, -18), "mouth": "open"}),
        (8, {"all": dict(f=-7, turn=-6), **SHUT, **tail(-8), **fins(1.1, -6), "mouth": "open"}),
        (11, {"all": dict(f=-8, turn=-10), **SHUT, **tail(10, 0.85), **fins(1.15, -10), "mouth": "open"}),
        (15, {"all": dict(f=-5, turn=-3), **SHUT, **tail(6), **fins(0.9)}),
        (19, {"all": dict(f=-2), **tail(-4), **fins(0.8)}),
        (23, REST)]),
    "Faint": dict(length=60, what="shudders, rolls belly up and sinks to the floor, tail gone limp", poses=[
        (0, REST),
        (4, {"all": dict(f=-3, sx=0.95), **SHUT, **tail(-10), **fins(0.7)}),
        (9, {"all": dict(f=-1, turn=7), **SHUT, **tail(8, 0.85), **fins(0.6)}),
        (14, {"all": dict(f=-2, d=-2, turn=-9), **SHUT, "mouth": "open", **tail(-14, 0.75), **fins(0.5)}),
        (19, {"all": dict(sy=0.55, d=1), **SHUT, "mouth": "open", **fins(0.5)}),
        (22, {"all": dict(sy=-0.55, d=4), **SHUT, "mouth": "open", **fins(0.5)}),
        (25, belly(7, **fins(0.7))),
        (30, belly(12, f=-1, **limp(0.3), **fins(0.8))),
        (35, belly(17, f=-2, **limp(0.6, 0.9), **fins(0.9))),
        (39, belly(21, f=-2, **limp(1.0, 0.8), **fins(1.1))),
        (43, belly(19, f=-2, **limp(0.8, 0.85), **fins(0.9))),
        (47, belly(21, f=-2, **limp(1.0, 0.8), **fins(0.6)))]),
}
