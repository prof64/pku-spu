SPRITE = "black2-white2/0142-aerodactyl.spu"
# Aerodactyl: a flying fossil reptile. It pulls up, then swoops down at the foe and snaps its jaws;
# is knocked back in the air when struck; and drops out of the air to lie flat on the floor.
GROUPS = {
    "wingR": dict(front=["wing-r"], back=["wing-r"], pivot=dict(front=(7, -39), back=(16, -46))),
    "wingL": dict(front=["wing-l"], back=["wing-l"], pivot=dict(front=(-7, -41), back=(3, -49))),
    "head": dict(front=["head", "mouse"], back=["atama", "ago"], pivot=dict(front=(-5, -40), back=(15, -46))),
    "jaw": dict(front=["mouse"], back=["ago"], pivot=dict(front=(-11, -35), back=(25, -48)), parent="head"),
    "tail": dict(front=["tail3"], back=["o"], pivot=dict(front=(17, -36), back=(2, -39))),
    "legs": dict(front=["foot-l", "foot-r1", "foot-r2"], back=["asi-l", "asi-r1", "asi-r2"],
                 pivot=dict(front=(4, -36), back=(9, -36))),
}
WING = lambda s: {"up": "wing-%s" % s, "down": "wing-%s-2" % s, "swept": "wing-%s-3" % s}
SWAPS = {
    "eyes": dict(front=("head-overlay", {"open": "head-eyes-open", "closed": "head-eyes-closed"}),
                 back=("atama-overlay", {"open": "atama-eyes-open", "closed": "atama-eyes-closed"})),
    "wR": dict(front=("wing-r", WING("r")), back=("wing-r", WING("r"))),
    "wL": dict(front=("wing-l", WING("l")), back=("wing-l", WING("l"))),
}

def wings(a, state="up", sy=1.0, **more):
    """Both wings: a > 0 spreads and lowers them, a < 0 lifts them together."""
    return {"wR": state, "wL": state, "wingR": dict(rot=a, sy=sy, **more), "wingL": dict(rot=-a, sy=sy, **more)}
def jaw(s): return {"jaw": dict(sy=s)}
SHUT = {"eyes": "closed"}
REST = {}
def LEGS(a): return dict(front=dict(rot=-a * 0.5), back=dict(rot=a * 1.15))     # trailing back along the belly
def down(lift, wing, wsy, tail, legs, head):
    """On the floor: belly down, wings splayed flat, legs trailing, tail flopped behind."""
    return {"all": dict(front=dict(d=21 + lift, x=-4), back=dict(d=28 + lift)), **SHUT, "wR": "up", "wL": "up",
            "wingR": dict(rot=wing, sy=wsy), "wingL": dict(front=dict(rot=-wing, sy=wsy), back=dict(rot=-wing * 0.72, sy=wsy + 0.1)),
            "head": dict(d=head), **jaw(0.6),
            "tail": dict(front=dict(turn=tail, sx=0.85, sy=0.85), back=dict(turn=tail * 0.56)), "legs": LEGS(legs)}

MOVES = {
    "Attack": dict(length=52, what="pulls up and back, swoops down at the foe and snaps its jaws, flaps back", poses=[
        (0, REST),
        (3, {"all": dict(f=-2, d=-2), **wings(-8)}),
        (7, {"all": dict(f=-5, d=-5), **wings(-16), "head": dict(f=-1), "tail": dict(turn=8)}),
        (13, {"all": dict(f=-6, d=-7), **wings(-20), "head": dict(f=-2), "tail": dict(turn=12), "legs": dict(turn=-12)}),
        (17, {"all": dict(f=2, d=-2), **wings(20, sy=0.8), "head": dict(f=2), "tail": dict(turn=-8), "legs": dict(turn=-20)}),
        (20, {"all": dict(f=11, d=3), **wings(0, "swept"), "head": dict(f=3), "tail": dict(turn=-18), "legs": dict(turn=-28)}),
        (23, {"all": dict(f=13, d=4), **wings(0, "swept"), "head": dict(f=4), **jaw(0.6), "tail": dict(turn=-22), "legs": dict(turn=-28)}),
        (29, {"all": dict(f=12, d=3), **wings(10, "swept"), "head": dict(f=3), **jaw(0.6), "tail": dict(turn=-16), "legs": dict(turn=-20)}),
        (33, {"all": dict(f=7, d=0), **wings(30, sy=0.7), **jaw(0.8), "tail": dict(turn=-8), "legs": dict(turn=-10)}),
        (37, {"all": dict(f=3, d=-3), **wings(-12), "tail": dict(turn=4)}),
        (41, {"all": dict(f=1, d=-1), **wings(10, sy=0.9)}),
        (45, REST)]),
    "Hit": dict(length=30, what="is knocked back in the air with its eyes shut, wings thrown wide, then flaps level", poses=[
        (0, REST),
        (2, {"all": dict(f=-5, d=-2), **SHUT, **wings(22, sy=0.8), "head": dict(f=-2), **jaw(0.7), "tail": dict(turn=14), "legs": dict(turn=16)}),
        (5, {"all": dict(f=-8, d=-3), **SHUT, **wings(34, sy=0.65), "head": dict(f=-3), **jaw(0.6), "tail": dict(turn=20), "legs": dict(turn=24)}),
        (9, {"all": dict(f=-6, d=-1), **SHUT, **wings(24, sy=0.75), "head": dict(f=-2), **jaw(0.6), "tail": dict(turn=12), "legs": dict(turn=16)}),
        (13, {"all": dict(f=-7, d=-2), **SHUT, **wings(30, sy=0.7), "head": dict(f=-2), **jaw(0.7), "tail": dict(turn=16), "legs": dict(turn=20)}),
        (17, {"all": dict(f=-4, d=1), **SHUT, **wings(-10), "tail": dict(turn=8), "legs": dict(turn=8)}),
        (21, {"all": dict(f=-2, d=-1), **wings(12, sy=0.9), "tail": dict(turn=4)}),
        (25, REST)]),
    "Faint": dict(length=60, what="falters, its wings give out, and it drops to the floor and lies flat", poses=[
        (0, REST),
        (5, {"all": dict(d=-2), **SHUT, **wings(14, sy=0.9), "head": dict(d=1)}),
        (11, {"all": dict(d=2), **SHUT, **wings(-10), "head": dict(d=2), **jaw(0.8)}),
        (17, {"all": dict(d=-1), **SHUT, **wings(26, sy=0.75), "head": dict(d=3), **jaw(0.7), "tail": dict(turn=-8)}),
        (22, {"all": dict(d=5), **SHUT, **wings(-18), "head": dict(d=3), **jaw(0.6), "tail": dict(turn=8), "legs": LEGS(15)}),
        (26, {"all": dict(front=dict(d=13), back=dict(d=17)), **SHUT, **wings(-26), "head": dict(d=2), **jaw(0.6), "tail": dict(turn=14), "legs": LEGS(30)}),
        (29, down(0, 30, 0.7, -40, 40, head=3)),
        (32, down(-3, 44, 0.6, -80, 55, head=2)),
        (36, down(0, 56, 0.55, -110, 60, head=4)),
        (42, down(0, 62, 0.5, -125, 60, head=5)),
    ]),
}
