SPRITE = "black2-white2/0188-skiploom.spu"
# Skiploom: a floating green bud with a flower on top and a leaf on each side. It bounces: squats, springs
# up high and slams down onto the foe. Struck, it is knocked back with its leaves flung up. Fainting, its
# leaves sag, it sinks and topples over onto its side on the floor.
GROUPS = {
    # the body with its hands, feet and tail: squashes about its underside
    "body": dict(front=["body-a", "hand-l-a", "hand-r-a", "foot-l-a", "foot-r-a"], back=["body", "hand", "foot-l", "foot-r", "o"],
                 pivot=dict(front=(-3, -27), back=(0, -22))),
    "flower": dict(front=["flower-a"], back=["hana"], pivot=dict(front=(-2, -44), back=(0, -36)), parent="body"),
    # the leaf on the foe's side and the one on the far side, each turning where it joins the head
    "ear-near": dict(front=["ear-r-a"], back=["mimi-r"], pivot=dict(front=(-11, -44), back=(5, -35)), parent="body"),
    "ear-far": dict(front=["ear-l-a"], back=["mimi-l"], pivot=dict(front=(4, -42), back=(-6, -36)), parent="body"),
}
SWAPS = {"eyes": dict(front=("body-a-overlay", {"open": "body-a-eyes-open", "closed": "body-a-eyes-closed"}))}

REST = {}
SHUT = {"eyes": "closed"}
def lift(a, b=None): return {"ear-near": dict(turn=-a), "ear-far": dict(turn=a if b is None else b)}       # both leaves up
def droop(a, b=None): return {"ear-near": dict(turn=a), "ear-far": dict(turn=-(a if b is None else b))}   # both leaves down
def sq(bx, by, fx=None, fy=None):
    """The body squashed (bx, by); the flower ends up at (fx, fy), by default a little less squashed than the body."""
    fx = 1 + (bx - 1) * 0.6 if fx is None else fx; fy = 1 + (by - 1) * 0.6 if fy is None else fy
    return {"body": dict(sx=bx, sy=by), "flower": dict(sx=round(fx / bx, 3), sy=round(fy / by, 3))}
# Fainted, it lies on its side: the whole of it turned a quarter away from the foe about the middle of its body,
# dropped to the floor (it floats higher in front), the leaf beneath it laid along the floor.
PIVOT = dict(front=(-3, -36), back=(0, -30))
def tipped(up, near, far):
    return {"all": dict(front=dict(turn=-90, f=-3, d=21 + up), back=dict(turn=-90, f=-3, d=15 + up)),
            "ear-near": dict(turn=near), "ear-far": dict(turn=far), **SHUT}

MOVES = {
    "Attack": dict(length=50, what="squats, springs up high and slams down onto the foe, then bounces back", poses=[
        (0, REST),
        (3, {**sq(1.06, 0.92), **droop(10)}),
        (6, {"all": dict(d=2), **sq(1.12, 0.85), **droop(22)}),
        (11, {"all": dict(f=-3, d=-9), **sq(0.92, 1.1), **lift(30)}),
        (14, {"all": dict(f=-4, d=-13), **sq(0.97, 1.04), **lift(40)}),
        (18, {"all": dict(f=-4, d=-14), **lift(15)}),
        (22, {"all": dict(f=5, d=-5), **sq(0.93, 1.08), **lift(38)}),
        (25, {"all": dict(f=13, d=2), **sq(1.16, 0.84), **droop(25)}),
        (30, {"all": dict(f=12, d=1), **sq(1.06, 0.94), **droop(12)}),
        (35, {"all": dict(f=6, d=-3), **sq(0.96, 1.04), **lift(15)}),
        (40, {"all": dict(f=2, d=-1), **lift(5)}),
        (45, REST)]),
    "Hit": dict(length=30, what="is knocked back with its eyes shut and its leaves flung up", poses=[
        (0, REST),
        (2, {"all": dict(f=-7, d=-2), **sq(0.88, 1.08), **lift(30), **SHUT}),
        (5, {"all": dict(f=-9, d=-3), **sq(0.92, 1.05), **lift(38), **SHUT}),
        (9, {"all": dict(f=-7, d=-2), **sq(1.04, 0.96), **lift(15), **SHUT}),
        (13, {"all": dict(f=-6, d=-1), **lift(5), **SHUT}),
        (18, {"all": dict(f=-3), **droop(6)}),
        (23, {"all": dict(f=-1), **droop(2)}),
        (27, REST)]),
    "Faint": dict(length=60, what="its leaves sag, it sinks, topples over and lies on its side on the floor", poses=[
        (0, REST),
        (4, {"all": dict(f=-2), **sq(1.04, 0.95), **droop(12), **SHUT}),
        (9, {"all": dict(d=-2), **droop(20), **SHUT}),
        (14, {"all": dict(f=-1, d=3), **droop(26), **SHUT}),
        (18, {"all": dict(f=-2, d=8, turn=-30), **droop(30), **SHUT}),
        (21, {"all": dict(f=-3, d=14, turn=-60), **droop(30, 50), **SHUT}),
        (24, tipped(0, 30, 85)),
        (27, tipped(-2, 40, 90)),
        (30, tipped(0, 50, 90)),
        (36, tipped(0, 55, 90))]),
}
