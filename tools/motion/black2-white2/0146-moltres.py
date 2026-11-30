SPRITE = "black2-white2/0146-moltres.spu"
# Moltres: a firebird on the wing. It rears back and swoops beak first, is knocked back in the air with
# its wings thrown up, and drops out of the sky to lie on the floor with its wings spread and its fire low.
PIVOT = dict(front=(7, -40), back=(-4, -50))
GROUPS = {
    "head": dict(front=["atama", "hi01"], back=["head", "tosaka"], pivot=dict(front=(-4, -43), back=(7, -58))),
    "crest": dict(front=["hi01"], back=["tosaka"], pivot=dict(front=(-14, -38), back=(14, -67)), parent="head"),
    "tail": dict(front=["o"], back=["tail"], pivot=dict(front=(14, -42), back=(-8, -45))),
    # the wings by the side of the screen they are on, so one number raises or lowers them in both views
    "wing-l": dict(front=["hane02"], back=["wing-l"], pivot=dict(front=(5, -36), back=(0, -55))),
    "wing-r": dict(front=["hane01"], back=["wing-r"], pivot=dict(front=(4, -40), back=(3, -54))),
    "legs": dict(front=["asi01", "asi02"], back=["foot-l", "foot-r"], pivot=dict(front=(5, -38), back=(-7, -40))),
}
SWAPS = {"eyes": dict(front=("atama-overlay", {"open": "atama-eyes-open", "closed": "atama-eyes-closed"}),
                      back=("head-overlay", {"open": "head-eyes-open", "closed": "head-eyes-closed"}))}

REST = {}
SHUT = {"eyes": "closed"}
def wings(up, up_r=None):
    """Both wings raised by `up` degrees (negative: lowered)."""
    return {"wing-l": dict(rot=up), "wing-r": dict(rot=-(up if up_r is None else up_r))}
def fire(k, c=None): return {"tail": dict(sx=k, sy=k), "crest": dict(sx=c or k, sy=c or k)}

# on the floor: the body dropped onto its belly, legs folded back, wings spread flat, head down
def down(drop, wing_l, wing_r, k, head=16):
    return {"all": dict(front=dict(d=drop - 3), back=dict(d=drop + 3)), "legs": dict(turn=90, d=-4), "wing-l": dict(rot=wing_l), "wing-r": dict(rot=wing_r),
            "head": dict(front=dict(turn=head - 8, d=-2), back=dict(turn=head + 28, d=3)), **fire(k), **SHUT}

MOVES = {
    "Attack": dict(length=50, what="rears back with wings high, swoops beak first, beats back to its place", poses=[
        (0, REST),
        (3, {"all": dict(f=-3, d=-2), **wings(10)}),
        (6, {"all": dict(f=-6, d=-5), **wings(20, 24), "head": dict(turn=-8), "tail": dict(turn=8)}),
        (12, {"all": dict(f=-7, d=-6), **wings(26, 30), "head": dict(turn=-12), "tail": dict(turn=10)}),
        (16, {"all": dict(f=4, d=-1), **wings(-18), "head": dict(turn=4, f=2), "tail": dict(turn=-12)}),
        (19, {"all": dict(f=12, d=1), **wings(-38, -32), "head": dict(turn=8, f=3), "tail": dict(turn=-20)}),
        (22, {"all": dict(f=14, d=2), **wings(-42, -36), "head": dict(turn=12, f=5), "tail": dict(turn=-22)}),
        (27, {"all": dict(f=13, d=1), **wings(-34, -30), "head": dict(turn=6, f=3), "tail": dict(turn=-14)}),
        (31, {"all": dict(f=7, d=-2), **wings(14), "head": dict(turn=-3), "tail": dict(turn=-5)}),
        (35, {"all": dict(f=3, d=-3), **wings(18, 20)}),
        (39, {"all": dict(f=1, d=-1), **wings(-8)}),
        (44, REST)]),
    "Hit": dict(length=30, what="knocked back in the air, eyes shut, wings thrown up then sagging", poses=[
        (0, REST),
        (2, {"all": dict(f=-5, d=-1), "head": dict(turn=-10), **wings(16), "tail": dict(turn=10), **SHUT}),
        (5, {"all": dict(f=-9, d=-2), "head": dict(turn=-15), **wings(26, 28), "tail": dict(turn=16), **SHUT}),
        (9, {"all": dict(f=-7, d=1), "head": dict(turn=-9), **wings(-14), "tail": dict(turn=6), **SHUT}),
        (13, {"all": dict(f=-8, d=3), "head": dict(turn=-12), **wings(-22, -18), "tail": dict(turn=10), **SHUT}),
        (17, {"all": dict(f=-5, d=1), "head": dict(turn=-5), **wings(10), **SHUT}),
        (21, {"all": dict(f=-2, d=-1), **wings(14, 16)}),
        (25, REST)]),
    "Faint": dict(length=58, what="shudders, drops out of the air and lies on the floor, wings spread, fire low", poses=[
        (0, REST),
        (5, {"all": dict(d=-2, f=-2), "head": dict(turn=-8), **wings(14), **SHUT}),
        (10, {"all": dict(d=3), "head": dict(turn=8), **wings(-12), **fire(0.9), **SHUT}),
        (16, {"all": dict(d=1, f=-1), "head": dict(turn=2), **wings(18, 20), **fire(0.85), **SHUT}),
        (22, {"all": dict(d=9), "head": dict(turn=10), **wings(30, 32), **fire(0.8), **SHUT}),
        (25, {"all": dict(d=19), "head": dict(turn=6), **wings(40, 42), "legs": dict(turn=30), **fire(0.75), **SHUT}),
        (28, {"all": dict(front=dict(d=24, sy=0.9), back=dict(d=30, sy=0.9)), "head": dict(turn=8), **wings(22, 24), "legs": dict(turn=90, d=-4), **fire(0.7), **SHUT}),
        (31, down(25, -20, 14, 0.65, 12)),
        (35, down(25, -40, 28, 0.6)),
        (40, down(25, -50, 36, 0.52)),
        (47, down(25, -50, 36, 0.45))]),
}
