SPRITE = "black2-white2/0074-geodude.spu"
# Geodude: a floating rock head with two flexed arms. It throws a straight punch with the arm nearest the
# foe, is knocked back with its arms flung up, and when it faints it drops to the floor with its arms spread flat.
# Every part hangs off "whole-sprite" (the Idle's hop), so that part is left alone: "rock" stands in for "all".
GROUPS = {
    "rock": dict(front=["head", "mouse", "hand-l2", "hand-l1", "hand-r2", "hand-r1"],
                 back=["head", "mouth", "hand-r", "arm-r", "hand-l", "arm-l"], pivot=dict(front=(0, 0), back=(0, 0))),
    # the arm on the foe's side: screen-left from the front, screen-right from behind
    "arm-near": dict(front=["hand-l1", "hand-l2"], back=["arm-r", "hand-r"], pivot=dict(front=(-8, -6), back=(6, -6)), parent="rock"),
    "fist-near": dict(front=["hand-l2"], back=["hand-r"], pivot=dict(front=(-14, -3), back=(13, -3)), parent="arm-near"),
    "arm-far": dict(front=["hand-r1", "hand-r2"], back=["arm-l", "hand-l"], pivot=dict(front=(10, -6), back=(-10, -7)), parent="rock"),
    "fist-far": dict(front=["hand-r2"], back=["hand-l"], pivot=dict(front=(14, -3), back=(-14, -8)), parent="arm-far"),
}
EYES = ("head-overlay", {"open": "head-eyes-open", "closed": "head-eyes-closed"})
SWAPS = {"eyes": dict(front=EYES, back=EYES),
         "mouth": dict(front=("mouse", {"shut": "mouse", "open": "mouse-2"}))}
REST = {}
SHUT = {"eyes": "closed"}
def punch(a, b): return dict(front=dict(turn=a), back=dict(turn=b))
def flop(a): return {"fist-near": dict(turn=-a), "fist-far": dict(turn=a)}
# the forearms fall outward until they lie along the floor; each view's forearm starts at its own angle
def sprawl(k): return {"fist-near": dict(front=dict(turn=46 * k), back=dict(turn=32 * k)), "fist-far": dict(front=dict(turn=-46 * k), back=dict(turn=-56 * k))}
MOVES = {
    "Attack": dict(length=44, what="cocks its fist back, hops in and punches", poses=[
        (0, REST),
        (3, {"rock": dict(f=-2, sy=0.94), "fist-near": dict(turn=-15)}),
        (6, {"rock": dict(f=-4, sy=0.88), "fist-near": dict(turn=-30), "fist-far": dict(turn=10)}),
        (13, {"rock": dict(f=-5, sy=0.86), "fist-near": dict(turn=-35), "fist-far": dict(turn=10)}),
        (16, {"rock": dict(f=3, d=-5, sy=1.06), "fist-near": punch(30, 20), "fist-far": dict(turn=-20), "mouth": "open"}),
        (18, {"rock": dict(f=8, d=-7), "arm-near": dict(f=3), "fist-near": punch(70, 35), "fist-far": dict(turn=-35), "mouth": "open"}),
        (20, {"rock": dict(f=9, d=-6), "arm-near": dict(f=4), "fist-near": punch(70, 35), "fist-far": dict(turn=-35), "mouth": "open"}),
        (26, {"rock": dict(f=9, sy=0.9), "arm-near": dict(f=3), "fist-near": punch(55, 28), "fist-far": dict(turn=-15), "mouth": "open"}),
        (30, {"rock": dict(f=5, d=-4), "fist-near": punch(20, 12)}),
        (34, {"rock": dict(sy=0.92)}), (38, REST)]),
    "Hit": dict(length=28, what="knocked back, eyes shut, arms flung up", poses=[
        (0, REST),
        (2, {"rock": dict(f=-5, d=-2, sy=0.92), **SHUT, **flop(25), "mouth": "open"}),
        (5, {"rock": dict(f=-8, d=-3, sy=0.9), **SHUT, **flop(35), "mouth": "open"}),
        (9, {"rock": dict(f=-6, sy=0.94), **SHUT, **flop(20), "mouth": "open"}),
        (13, {"rock": dict(f=-7, d=-1), **SHUT, **flop(28)}),
        (17, {"rock": dict(f=-3), **SHUT, **flop(10)}),
        (22, REST)]),
    "Faint": dict(length=56, what="wavers, drifts up limp, then drops to the floor and lies flat with its arms spread", poses=[
        (0, REST),
        (4, {"rock": dict(f=-2, sy=0.96), **SHUT, **flop(10)}),
        (9, {"rock": dict(f=1), **SHUT, **flop(-10)}),
        (14, {"rock": dict(f=-3, d=-6, sy=1.05), **SHUT, **flop(15)}),
        (19, {"rock": dict(f=-4, d=-9), **SHUT, **sprawl(0.5)}),
        (23, {"rock": dict(f=-4, d=-4), **SHUT, **sprawl(0.8)}),
        (26, {"rock": dict(f=-4, d=2, sy=0.76, sx=1.06), **SHUT, **sprawl(1.1), "mouth": "open"}),
        (29, {"rock": dict(f=-4, d=-1, sy=0.95), **SHUT, **sprawl(0.85), "mouth": "open"}),
        (33, {"rock": dict(f=-4, d=2, sy=0.8, sx=1.05), **SHUT, **sprawl(1.0)})]),
}
