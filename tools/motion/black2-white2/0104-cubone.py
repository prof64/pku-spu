import math
SPRITE = "black2-white2/0104-cubone.spu"
# Cubone: a small lizard in a skull, a bone club in its right hand. It hops in and clubs the foe,
# flinches back behind its raised arm, and topples onto its back with the bone across it.
GROUPS = {
    # everything above the legs: squashes and leans about the hips; the feet stay planted
    "upper": dict(front=["body", "head", "hand-r", "hand-l", "bone", "tail"],
                  back=["body", "head", "hand-r", "hand-l", "bone", "tail"],
                  pivot=dict(front=(1, -8), back=(-2, -8))),
    "head": dict(front=["head"], back=["head"], pivot=dict(front=(2, -20), back=(1, -21)), parent="upper"),
    # the club arm turns at the shoulder, the bone at the grip
    "arm": dict(front=["hand-r", "bone"], back=["hand-r", "bone"], pivot=dict(front=(-6, -18), back=(4, -19)), parent="upper"),
    "bone": dict(front=["bone"], back=["bone"], pivot=dict(front=(-14, -16), back=(14, -17)), parent="arm"),
    "arm2": dict(front=["hand-l"], back=["hand-l"], pivot=dict(front=(6, -19), back=(-4, -19)), parent="upper"),
    "tail": dict(front=["tail"], back=["tail"], pivot=dict(front=(-5, -9), back=(-2, -6)), parent="upper"),
}
SWAPS = {"eyes": dict(front=("head-overlay", {"open": "head-eyes-open", "closed": "head-eyes-closed"}))}

REST = {}
SHUT = {"eyes": "closed"}
def club(arm, bone): return {"arm": dict(turn=arm), "bone": dict(turn=bone)}

# on its back: the whole body a quarter turn away from the foe, slid toward the foe so it lands where it stood.
# The bone has slipped from the limp hand and lies on the floor by its feet: `bone` is where its grip end is
# on screen and how far it is turned, per view.
LIE = dict(front=dict(rot=90, x=-12, y=-13), back=dict(rot=-90, x=12, y=-13))
LIMP = dict(front=-60, back=60)                                   # the club arm flopped toward the feet, screen degrees

def _rot(deg, x, y):
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg)); return c * x - s * y, s * x + c * y

def _dropped(view, hop, at):
    A, S, P = LIE[view], GROUPS["arm"]["pivot"][view], GROUPS["bone"]["pivot"][view]
    x, y = _rot(-A["rot"], at[0] - A["x"], at[1] - A["y"] - hop)
    x, y = _rot(-LIMP[view], x - S[0], y - S[1])
    return dict(x=x + S[0] - P[0], y=y + S[1] - P[1], rot=at[2] - A["rot"] - LIMP[view])

def down(hop, front, back):
    return {"all": {v: dict(LIE[v], y=LIE[v]["y"] + hop) for v in LIE}, **SHUT,
            "arm": {v: dict(rot=LIMP[v]) for v in LIMP},
            "bone": dict(front=_dropped("front", hop, front), back=_dropped("back", hop, back)),
            "arm2": dict(turn=-25), "tail": dict(turn=-10)}

MOVES = {
    "Attack": dict(length=48, what="rears back with the bone raised, hops in and clubs the foe", poses=[
        (0, REST),
        (3, {"upper": dict(sy=0.95), "arm": dict(turn=-10, d=-2), "bone": dict(turn=-10)}),
        (6, {"all": dict(f=-2), "upper": dict(sy=0.9), "head": dict(f=-1), "arm": dict(turn=-20, d=-5), "bone": dict(turn=-15), "arm2": dict(turn=-15), "tail": dict(turn=-10)}),
        (14, {"all": dict(f=-3), "upper": dict(sy=0.87), "head": dict(f=-1), "arm": dict(turn=-25, d=-6), "bone": dict(turn=-20), "arm2": dict(turn=-20), "tail": dict(turn=-15)}),
        (17, {"all": dict(f=5, d=-4), "upper": dict(sy=1.05), "arm": dict(turn=5, d=-2), "bone": dict(turn=10), "arm2": dict(turn=10)}),
        (20, {"all": dict(f=11, d=-2), "head": dict(f=2), **club(40, 35), "arm2": dict(turn=20), "tail": dict(turn=15)}),
        (23, {"all": dict(f=11), "upper": dict(sy=0.92), "head": dict(f=2), **club(45, 42), "arm2": dict(turn=20), "tail": dict(turn=15)}),
        (29, {"all": dict(f=9), "upper": dict(sy=0.96), "head": dict(f=1), **club(35, 30), "arm2": dict(turn=10)}),
        (33, {"all": dict(f=4, d=-2), **club(15, 10)}),
        (38, {"upper": dict(sy=0.95), **club(-5, 0)}),
        (42, REST)]),
    "Hit": dict(length=28, what="knocked back, skull jolted, eyes shut", poses=[
        (0, REST),
        (2, {"all": dict(f=-4), "upper": dict(sy=0.94), "head": dict(f=-2), **SHUT, **club(-25, -20), "arm2": dict(turn=-25), "tail": dict(turn=-15)}),
        (5, {"all": dict(f=-7), "upper": dict(sy=0.9, turn=-8), "head": dict(f=-3), **SHUT, **club(-35, -30), "arm2": dict(turn=-35), "tail": dict(turn=-20)}),
        (9, {"all": dict(f=-5), "upper": dict(sy=0.95), "head": dict(f=-2), **SHUT, **club(-20, -15), "arm2": dict(turn=-20)}),
        (13, {"all": dict(f=-6), "upper": dict(sy=0.93), "head": dict(f=-2), **SHUT, **club(-25, -20), "arm2": dict(turn=-25)}),
        (18, {"all": dict(f=-2), "head": dict(f=-1), **club(-10, -5)}),
        (23, REST)]),
    "Faint": dict(length=58, what="sways, topples onto its back and lies still", poses=[
        (0, REST),
        (5, {"upper": dict(sy=0.95), "head": dict(f=-1), **SHUT, **club(10, 10)}),
        (11, {"upper": dict(sy=0.97), "head": dict(f=1), **SHUT, **club(20, 20)}),
        (17, {"upper": dict(sy=0.93), "head": dict(f=-2), **SHUT, **club(30, 30), "arm2": dict(turn=-15)}),
        (23, {"all": dict(turn=-35, f=4, d=-4), **SHUT, **club(30, 20), "arm2": dict(turn=-20)}),
        (27, {"all": dict(turn=-70, f=8, d=-10), **SHUT, **club(10, 0), "arm2": dict(turn=-30)}),
        (31, down(0, (-12, -6, -80), (13, -6, 75))), (35, down(-3, (-11, -4, -52), (12, -4, 47))),
        (39, down(0, (-11, -3, -60), (12, -3, 55))),
        ]),
}
