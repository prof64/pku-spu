import math
SPRITE = "black2-white2/0105-marowak.spu"
# Marowak: a lizard in a skull, a long bone gripped at its middle and held high behind it. It raises the bone
# overhead, lunges and brings it down on the foe; reels back from a blow; and, fainting, lets the bone fall
# at its feet and keels over onto its back.
GROUPS = {
    # everything above the legs: squashes and leans about the hips; the feet stay planted
    "upper": dict(front=["body01", "head01", "l-arm01", "r-arm01", "parts01", "tail01"],
                  back=["body01", "head01", "l-arm01", "r-arm01", "parts01", "parts02", "tail01"],
                  pivot=dict(front=(0, -8), back=(-1, -8))),
    "head": dict(front=["head01"], back=["head01"], pivot=dict(front=(-2, -24), back=(3, -24)), parent="upper"),
    # the bone arm (drawn on the left in both views) turns at the shoulder, the bone at the grip
    "arm": dict(front=["r-arm01", "parts01"], back=["l-arm01", "parts01", "parts02"],
                pivot=dict(front=(-9, -26), back=(-1, -23)), parent="upper"),
    "bone": dict(front=["parts01"], back=["parts01", "parts02"], pivot=dict(front=(-19, -35), back=(-13, -36)), parent="arm"),
    "arm2": dict(front=["l-arm01"], back=["r-arm01"], pivot=dict(front=(2, -21), back=(7, -22)), parent="upper"),
    "tail": dict(front=["tail01"], back=["tail01"], pivot=dict(front=(5, -13), back=(1, -11)), parent="upper"),
}
SWAPS = {"eyes": dict(front=("head01-overlay", {"open": "head01-eyes-open", "closed": "head01-eyes-closed"}))}

REST = {}
SHUT = {"eyes": "closed"}
# the bone arm, in screen degrees per view (the two views draw the arm from opposite sides):
# (front arm, front bone, back arm, back bone)
def club(fa, fb, ba, bb):
    return {"arm": dict(front=dict(rot=fa), back=dict(rot=ba)), "bone": dict(front=dict(rot=fb), back=dict(rot=bb))}
RAISED = club(40, 30, 30, -90)          # bone straight up overhead
RAISED2 = club(46, 34, 34, -96)
STRUCK = club(-40, -25, 120, -42)        # bone brought down in front, toward the foe
STRUCK2 = club(-46, -30, 126, -42)

# Fainting: the limp arm lets the bone fall at its feet, then the whole body keels over backward (a quarter turn
# away from the foe, slid toward the foe so it lands where it stood). Once dropped, the bone stays where it fell:
# `at` is where its middle is on screen and how far it is turned, per view.
def _rot(deg, x, y):
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg)); return c * x - s * y, s * x + c * y

def _dropped(view, body, arm, at):
    S, P = GROUPS["arm"]["pivot"][view], GROUPS["bone"]["pivot"][view]
    x, y = _rot(-body["rot"], at[0] - body["x"], at[1] - body["y"])
    x, y = _rot(-arm, x - S[0], y - S[1])
    return dict(x=x + S[0] - P[0], y=y + S[1] - P[1], rot=at[2] - body["rot"] - arm)

FLAT = dict(front=(-24, -6, -23), back=(25, -6, 38))            # the bone lying on the floor
DROOP = (-75, -75)                                              # the bone arm hanging, screen degrees (front, back)
BACK = (47, 43)                                                 # flung back past the head as it lands
def fallen(turn, slide, lift, arm=DROOP, bone=None, tail=0, arm2=None, **more):
    lift = lift if isinstance(lift, tuple) else (lift, lift)
    body = dict(front=dict(rot=turn, x=-slide, y=lift[0]), back=dict(rot=-turn, x=slide, y=lift[1]))
    bone = bone or FLAT; arm = dict(front=arm[0], back=arm[1])
    return {"all": body, **SHUT, "arm": {v: dict(rot=arm[v]) for v in body},
            "bone": {v: _dropped(v, body[v], arm[v], bone[v]) for v in body},
            "arm2": dict(rot=arm2) if arm2 is not None else dict(turn=-25), "tail": dict(turn=tail), **more}

MOVES = {
    "Attack": dict(length=54, what="raises the bone overhead, lunges and brings it down on the foe", poses=[
        (0, REST),
        (3, {"upper": dict(sy=0.96), **club(15, 10, 12, -40)}),
        (7, {"all": dict(f=-3), "upper": dict(sy=0.9, turn=-4), "head": dict(f=-2), **RAISED, "arm2": dict(turn=-20), "tail": dict(turn=10)}),
        (15, {"all": dict(f=-4), "upper": dict(sy=0.87, turn=-6), "head": dict(f=-2), **RAISED2, "arm2": dict(turn=-25), "tail": dict(turn=15)}),
        (18, {"all": dict(f=4, d=-3), "upper": dict(sy=1.04), **club(0, 0, 75, -60), "arm2": dict(turn=10)}),
        (21, {"all": dict(f=12, d=-1), "upper": dict(turn=5), "head": dict(f=3), **STRUCK, "arm2": dict(turn=20), "tail": dict(turn=-15)}),
        (24, {"all": dict(f=13), "upper": dict(sy=0.93, turn=5), "head": dict(f=3), **STRUCK2, "arm2": dict(turn=20), "tail": dict(turn=-15)}),
        (31, {"all": dict(f=11), "upper": dict(sy=0.96), "head": dict(f=2), **club(-30, -20, 105, -35), "arm2": dict(turn=10)}),
        (36, {"all": dict(f=5, d=-2), **club(-12, -8, 50, -20)}),
        (41, {"upper": dict(sy=0.96), **club(5, 3, 8, -5)}),
        (46, REST)]),
    "Hit": dict(length=30, what="reels back, arms thrown up, eyes shut", poses=[
        (0, REST),
        (2, {"all": dict(f=-4), "upper": dict(sy=0.94), "head": dict(f=-2), **SHUT, **club(15, 10, -12, -8), "arm2": dict(turn=-25), "tail": dict(turn=10)}),
        (5, {"all": dict(f=-8), "upper": dict(sy=0.9, turn=-7), "head": dict(f=-3), **SHUT, **club(25, 15, -20, -12), "arm2": dict(turn=-40), "tail": dict(turn=18)}),
        (9, {"all": dict(f=-6), "upper": dict(sy=0.95), "head": dict(f=-2), **SHUT, **club(15, 8, -12, -6), "arm2": dict(turn=-25), "tail": dict(turn=8)}),
        (13, {"all": dict(f=-7), "upper": dict(sy=0.93), "head": dict(f=-2), **SHUT, **club(20, 10, -15, -8), "arm2": dict(turn=-30), "tail": dict(turn=12)}),
        (19, {"all": dict(f=-3), "head": dict(f=-1), **club(8, 4, -6, -3), "arm2": dict(turn=-10)}),
        (24, REST)]),
    "Faint": dict(length=60, what="sags, drops the bone at its feet, keels over onto its back and lies still", poses=[
        (0, REST),
        (4, {"upper": dict(sy=0.95), "head": dict(f=-1), **SHUT, **club(-15, -8, -15, -8)}),
        (10, {"upper": dict(sy=0.97, turn=4), "head": dict(f=1), **SHUT, **club(-35, -15, -35, -15)}),
        (16, {"upper": dict(sy=0.93), "head": dict(f=-1), **SHUT, **club(-60, -20, -60, -20)}),
        (20, fallen(0, 0, 0, bone=dict(front=(-27, -9, -45), back=(4, -10, 15)), head=dict(f=-2))),
        (24, fallen(8, 0, 0, head=dict(f=-3))),
        (28, fallen(35, 3, -3, tail=-20)),
        (32, fallen(70, 6, -10, arm=(-20, -20), tail=-60, arm2=30)),
        (36, fallen(90, 8, (-18, -18), arm=BACK, tail=-90, arm2=70)), (40, fallen(90, 8, (-21, -21), arm=BACK, tail=-90, arm2=60)),
        (44, fallen(90, 8, (-18, -18), arm=BACK, tail=-90, arm2=70)),
        ]),
}
