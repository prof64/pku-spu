SPRITE = "black2-white2/0173-cleffa.spu"
# Cleffa: a tiny star-shaped head on stubby feet, which rocks and hops in its Idle. It attacks by hurling
# itself head first at the foe, is bowled back when struck, and faints by tottering and toppling onto its side.
GROUPS = {
    # the round head-body and everything on it squashes and leans about the feet; the stubby feet stay planted
    "body": dict(front=["head", "parts01", "l-ear01", "r-ear01", "r-arm01", "l-arm01", "tail01"],
                 back=["head", "parts01", "l-ear01", "r-ear01", "r-arm01", "tail01"],
                 pivot=dict(front=(0, -1), back=(0, -1))),
    # the curl on top of the head, about its base (where the Idle bends it)
    "curl": dict(front=["parts01"], back=["parts01"], pivot=dict(front=(3, -19), back=(-1, -19)), parent="body"),
    # Cleffa's right ear and arm are on the foe's side in both views
    "ear-near": dict(front=["r-ear01"], back=["r-ear01"], pivot=dict(front=(-4, -17), back=(8, -17)), parent="body"),
    "ear-far": dict(front=["l-ear01"], back=["l-ear01"], pivot=dict(front=(6, -16), back=(-7, -19)), parent="body"),
    "arm-near": dict(front=["r-arm01"], back=["r-arm01"], pivot=dict(front=(-8, -7), back=(8, -8)), parent="body"),
    "arm-far": dict(front=["l-arm01"], back=[], pivot=dict(front=(6, -7), back=(-8, -8)), parent="body"),
}
# the back view has no face, so only the front swaps its eyes
SWAPS = {"eyes": dict(front=("head-overlay", {"open": "head-eyes-open", "closed": "head-eyes-closed"}))}

REST = {}
SHUT = {"eyes": "closed"}
def ears(a, b=None): return {"ear-near": dict(turn=a), "ear-far": dict(turn=a if b is None else b)}  # both swung one way
def droop(a): return {"ear-near": dict(turn=a), "ear-far": dict(turn=-a)}                            # tips sag down and out
def curl(a): return {"curl": dict(turn=a)}
def hands(a): return {"arm-near": dict(turn=a), "arm-far": dict(turn=-a)}       # + flung out to the sides, - hugged in
def squash(sy, sx=None): return dict(sy=sy, sx=sx if sx is not None else round(1 + (1 - sy) * 0.6, 3))
# lying on its side, head toward the foe: the whole sprite turned a quarter, lifted so its flank rests on the floor;
# the ear underneath lies flat along the floor, the one on top flops back along the body
def down(lift, flat=1.0, near=-62, far=-70, c=-10):
    return {"all": dict(front=dict(turn=90, d=lift + 2), back=dict(turn=90, d=lift)), "body": dict(sx=flat), **SHUT,
            "ear-near": dict(turn=near), "ear-far": dict(turn=far), **curl(c)}

MOVES = {
    "Attack": dict(length=52, what="crouches with its eyes screwed shut, hurls itself head first at the foe, bounces back", poses=[
        (0, REST),
        (3, {"body": squash(0.94), **droop(6), **hands(-15)}),
        (6, {"all": dict(f=-2), "body": squash(0.88), **SHUT, **droop(12), **curl(-10), **hands(-30)}),
        (12, {"all": dict(f=-3), "body": squash(0.84), **SHUT, **droop(16), **curl(-16), **hands(-40)}),
        (16, {"all": dict(f=3, d=-6), "body": squash(1.1, 0.94), **ears(-25), **curl(-22), **hands(20)}),
        (19, {"all": dict(f=9, d=-9, turn=10), "body": squash(1.06, 0.96), **ears(-32), **curl(-28), **hands(35)}),
        (21, {"all": dict(f=14, d=-5, turn=20), **SHUT, **ears(-22), **curl(-14), **hands(40)}),
        (24, {"all": dict(f=14, d=-1), "body": squash(0.87), **SHUT, **ears(24), **curl(26), **hands(10)}),
        (29, {"all": dict(f=13), "body": squash(0.95), **ears(8), **curl(8)}),
        (33, {"all": dict(f=7, d=-6), "body": squash(1.05, 0.97), **ears(-12), **curl(-10)}),
        (37, {"all": dict(f=1), "body": squash(0.9), **droop(10), **curl(8)}),
        (41, {"body": squash(0.97), **droop(4)}),
        (45, REST)]),
    "Hit": dict(length=30, what="bowled back and squashed, eyes shut, ears flung, then bobs back up", poses=[
        (0, REST),
        (2, {"all": dict(f=-6, d=-1, turn=-12), "body": squash(0.9), **SHUT, **ears(30), **curl(26), **hands(30)}),
        (5, {"all": dict(f=-9, turn=-6), "body": squash(0.86), **SHUT, **ears(38), **curl(32), **hands(40)}),
        (9, {"all": dict(f=-8), "body": squash(0.94), **SHUT, **ears(-14), **curl(-12), **hands(10)}),
        (13, {"all": dict(f=-8), "body": squash(0.91), **SHUT, **droop(16), **curl(6), **hands(-20)}),
        (18, {"all": dict(f=-5), "body": squash(0.96), **SHUT, **droop(8), **hands(-10)}),
        (22, {"all": dict(f=-2), "body": squash(1.03, 0.99), **ears(4)}),
        (25, REST)]),
    "Faint": dict(length=60, what="eyes shut, totters this way and that, topples onto its side and lies still", poses=[
        (0, REST),
        (4, {"body": squash(0.96), **SHUT, **droop(10), **curl(-8), **hands(-15)}),
        (9, {"all": dict(turn=-10), "body": squash(0.94), **SHUT, **droop(18), **curl(12), **hands(-25)}),
        (13, {"all": dict(turn=8), "body": squash(0.93), **SHUT, **droop(24), **curl(-14), **hands(-30)}),
        (17, {"all": dict(turn=-12), "body": squash(0.9), **SHUT, **droop(30), **curl(16), **hands(-30)}),
        (21, {"all": dict(turn=12), "body": squash(0.9), **SHUT, **droop(34), **curl(-18), **hands(-30)}),
        (24, {"all": dict(turn=40, d=-3), **SHUT, **droop(30), **curl(-22), **hands(20)}),
        (27, {"all": dict(turn=68, d=-7), **SHUT, "ear-near": dict(turn=-10), "ear-far": dict(turn=-40), **curl(-26), **hands(30)}),
        (30, {**down(-9, 0.86, near=-40, far=10, c=12), **hands(30)}),
        (33, {**down(-13, 1.0, near=-70, far=-82, c=-18), **hands(10)}),
        (37, down(-11, 0.94, near=-58, far=-62, c=-4)),
        (42, down(-11))]),
}
