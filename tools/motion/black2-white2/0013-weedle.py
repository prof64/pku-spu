SPRITE = "black2-white2/0013-weedle.spu"
# Weedle: a caterpillar with a poison horn on its head. It rears back and jabs the horn at the foe,
# is knocked back on its coils with its eyes shut, and slumps: the head drops to the floor on its side.
GROUPS = {
    # the raised front of the body, a chain of three joints: body2, then body1, then the head
    "upper": dict(front=["body2", "body1", "head"], back=["body2", "body1", "head"], pivot=dict(front=(2, -6), back=(-2, -5))),
    "neck": dict(front=["body1", "head"], back=["body1", "head"], pivot=dict(front=(1, -12), back=(1, -11)), parent="upper"),
    "head": dict(front=["head"], back=["head"], pivot=dict(front=(1, -18), back=(4, -17)), parent="neck"),
    "tail": dict(front=["tail"], back=["tail"], pivot=dict(front=(16, -8), back=(-18, -10))),
}
SWAPS = {"eyes": dict(front=("head-overlay", {"open": "head-eyes-open", "closed": "head-eyes-closed"}),
                      back=("head-overlay", {"open": "head-eyes-open", "closed": "head-eyes-closed"}))}
REST = {}
SHUT = {"eyes": "closed"}
def curl(a, b, c, tail=0, **all_):
    p = {"upper": dict(turn=a), "neck": dict(turn=b), "head": dict(turn=c), "tail": dict(turn=tail)}
    if all_: p["all"] = all_
    return p
# slumped: the coils sag and the head lies on its side on the floor, horn toward the foe; the tail stinger falls flat
def down(sag=0, bounce=0):
    return {"upper": dict(d=3 + sag, f=1), "neck": dict(d=3, f=1),
            "head": dict(front=dict(turn=90, f=2, d=-1 - bounce), back=dict(turn=90, f=2, d=2 - bounce)),
            "tail": dict(turn=-90), **SHUT}

MOVES = {
    "Attack": dict(length=46, what="rears back, then jabs its head horn at the foe", poses=[
        (0, REST),
        (3, curl(-5, -4, -3, tail=8)),
        (6, curl(-10, -8, -6, tail=15, f=-1)),
        (10, curl(-13, -10, -8, tail=20, f=-2)),
        (15, curl(-14, -11, -10, tail=22, f=-2)),
        (18, curl(6, 6, 8, tail=0, f=4)),
        (20, curl(16, 14, 18, tail=-15, f=9)),
        (25, curl(14, 13, 15, tail=-10, f=9)),
        (29, curl(8, 6, 6, tail=-5, f=5)),
        (33, curl(2, 0, 0, f=2)),
        (37, curl(-4, -2, 0, f=0)),
        (41, REST)]),
    "Hit": dict(length=28, what="is knocked back on its coils with its eyes shut", poses=[
        (0, REST),
        (2, {**curl(-10, -8, -6, tail=15, f=-3), **SHUT}),
        (5, {**curl(-16, -12, -10, tail=25, f=-5), **SHUT}),
        (9, {**curl(-11, -8, -6, tail=15, f=-4), **SHUT}),
        (13, {**curl(-14, -10, -8, tail=20, f=-4), **SHUT}),
        (17, {**curl(-6, -4, -2, tail=8, f=-2)}),
        (21, curl(3, 2, 0, f=-1)),
        (24, REST)]),
    "Faint": dict(length=56, what="sways, sags, and its head drops to the floor on its side", poses=[
        (0, REST),
        (5, {**curl(-8, -4, -2), **SHUT}),
        (11, {**curl(6, 4, 2), **SHUT}),
        (17, {**curl(-10, -6, -4, tail=-10), **SHUT}),
        (23, {"upper": dict(turn=4, d=1), "neck": dict(turn=6, d=1), "head": dict(turn=10), "tail": dict(turn=-25), **SHUT}),
        (27, {"upper": dict(turn=6, d=2), "neck": dict(turn=8, d=2, f=1), "head": dict(turn=35, f=1), "tail": dict(turn=-50), **SHUT}),
        (30, {"upper": dict(d=3, f=1), "neck": dict(d=3, f=1), "head": dict(front=dict(turn=65, f=2, d=-2), back=dict(turn=65, f=2, d=0)), "tail": dict(turn=-70), **SHUT}),
        (33, down()), (36, down(bounce=2)), (39, down()), (45, down(sag=1))]),
}
