SPRITE = "black2-white2/0004-charmander.spu"
# Charmander: a small upright lizard with a flame on its tail. It scratches (winds a claw back, hops in and
# swipes down), flinches with its eyes shut when struck, and faints by toppling forward onto its belly,
# the tail dropping to the floor behind it with the flame still at its tip.
PIVOT = dict(front=(4, -2), back=(1, -1))
GROUPS = {
    # everything above the feet: slides and squashes as one, about the feet
    "upper": dict(front=["karada", "atama", "te1", "te2", "o", "hi"],
                  back=["body01", "head01", "r-arm01", "l-arm01", "tail01", "ef01"],
                  pivot=dict(front=(5, -3), back=(2, -2))),
    "head": dict(front=["atama"], back=["head01"], pivot=dict(front=(3, -25), back=(7, -25)), parent="upper"),
    # the arm on the foe's side (it does the scratching), and the other one
    "arm-near": dict(front=["te2"], back=["r-arm01"], pivot=dict(front=(1, -23), back=(8, -21)), parent="upper"),
    "arm-far": dict(front=["te1"], back=["l-arm01"], pivot=dict(front=(8, -24), back=(9, -21)), parent="upper"),
    "tail": dict(front=["o", "hi"], back=["tail01", "ef01"], pivot=dict(front=(13, -8), back=(-2, -8)), parent="upper"),
    # the flame stays upright at the tail's tip whatever the tail does
    "flame": dict(front=["hi"], back=["ef01"], pivot=dict(front=(24, -18), back=(-18, -22)), parent="tail"),
}
SWAPS = {"eyes": dict(front=("atama-overlay", {"open": "atama-eyes-open", "closed": "atama-eyes-closed"}),
                      back=("head01-overlay", {"open": "head01-eyes-open", "closed": "head01-eyes-closed"}))}

REST = {}
SHUT = {"eyes": "closed"}

def arms(near, far=None):
    """Negative lifts an arm, positive drops it. The far arm points the other way in the front view."""
    far = near if far is None else far
    return {"arm-near": dict(turn=near), "arm-far": dict(front=dict(turn=-far), back=dict(turn=far))}

def tail(a):
    """Positive lifts the tail; the flame is turned back so it stays upright."""
    return {"tail": dict(turn=a), "flame": dict(turn=-a)}

def fall(turn, front, back, tail_f, tail_b, head=0, near=0, far=0, flame=1.0, drop=0, out=0):
    """The whole body tipped toward the foe by `turn` degrees. front/back: (x, y) screen shift per view.
    tail_f/tail_b: the tail's own screen turn per view (so it drops to the floor behind)."""
    return {"all": dict(front=dict(turn=turn, x=front[0], y=front[1]), back=dict(turn=turn, x=back[0], y=back[1])),
            # `drop`: the tail's root slid down the rump (toward the floor once the body lies flat); `out`: and out past the feet
            "tail": dict(front=dict(rot=tail_f, x=-drop, y=out), back=dict(rot=tail_b, x=drop)),
            # undo the body's and the tail's turn: the flame stays upright
            "flame": dict(front=dict(rot=turn - tail_f, sx=flame, sy=flame), back=dict(rot=-turn - tail_b, sx=flame, sy=flame)),
            "head": dict(front=dict(x=head), back=dict(x=-head)),
            **arms(near, far), **SHUT}

DOWN = dict(turn=90, tail_f=150, tail_b=-142, head=4, near=-80, far=60, drop=6, out=4)

MOVES = {
    "Attack": dict(length=48, what="winds a claw back, hops in and scratches downward, hops back", poses=[
        (0, REST),
        (3, {"upper": dict(sy=0.95, f=-1), **arms(-15), **tail(6)}),
        (6, {"all": dict(f=-2), "upper": dict(sy=0.9, f=-1), "head": dict(f=-1), **arms(-32, -25), **tail(14)}),
        (13, {"all": dict(f=-3), "upper": dict(sy=0.88, f=-2), "head": dict(f=-1), **arms(-38, -30), **tail(18)}),
        (16, {"all": dict(f=5, d=-3), "upper": dict(sy=1.04), "head": dict(f=1), **arms(-20, -10), **tail(4)}),
        (19, {"all": dict(f=12, d=-2), "head": dict(f=3, d=1), **arms(30, 15), **tail(-12)}),
        (22, {"all": dict(f=13), "upper": dict(sy=0.94), "head": dict(f=3, d=1), **arms(42, 25), **tail(-16)}),
        (28, {"all": dict(f=9), "upper": dict(sy=0.97), "head": dict(f=1), **arms(35, 15), **tail(-8)}),
        (33, {"all": dict(f=4, d=-2), **arms(12, 5)}),
        (38, {"upper": dict(sy=0.95), **tail(5)}),
        (42, REST)]),
    "Hit": dict(length=30, what="knocked back with its eyes shut and arms thrown up, shakes, recovers", poses=[
        (0, REST),
        (2, {"all": dict(f=-4), "upper": dict(f=-2, sy=0.95), "head": dict(f=-2, d=-1), **arms(-30), **tail(18), **SHUT}),
        (5, {"all": dict(f=-7), "upper": dict(f=-2, sy=0.93), "head": dict(f=-3, d=-1), **arms(-40), **tail(26), **SHUT}),
        (8, {"all": dict(f=-5), "upper": dict(f=-1, sy=0.96), "head": dict(f=-1), **arms(-25), **tail(14), **SHUT}),
        (11, {"all": dict(f=-7), "upper": dict(f=-2, sy=0.94), "head": dict(f=-2, d=-1), **arms(-34), **tail(20), **SHUT}),
        (15, {"all": dict(f=-4), "upper": dict(f=-1), "head": dict(f=-1), **arms(-18), **tail(10), **SHUT}),
        (20, {"all": dict(f=-2), "upper": dict(sy=0.97), **arms(-8), **tail(4)}),
        (25, REST)]),
    "Faint": dict(length=58, what="reels back, topples forward onto its belly, the tail drops behind it; stays down", poses=[
        (0, REST),
        (4, {"upper": dict(f=-2, sy=0.97), "head": dict(f=-1), **arms(-15), **tail(8), **SHUT}),
        (10, {"upper": dict(f=-3, sy=0.95), "head": dict(f=-2), **arms(-25), **tail(14), **SHUT}),
        (16, {"upper": dict(f=1, sy=0.93), "head": dict(f=1, d=1), **arms(20), **tail(-6), **SHUT}),
        (21, fall(30, (1, -1), (-1, -1), 40, -30, near=30, far=20)),
        (24, fall(60, (4, -3), (-3, -4), 110, -85, head=2, near=-20, far=40)),
        (27, fall(**dict(DOWN, tail_f=135, tail_b=-115, drop=3, out=2), front=(8, -4), back=(-7, -9))),
        (31, fall(**DOWN, front=(8, -7), back=(-7, -13))),
        (35, fall(**DOWN, front=(8, -5), back=(-7, -11), flame=0.8)),
    ]),
}
