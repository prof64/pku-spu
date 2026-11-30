SPRITE = "black2-white2/0062-poliwrath.spu"
# Poliwrath: a broad fighter, fists held out at its sides. It draws its foe-side fist back and throws a
# straight punch on a step forward; is knocked back with its arms flung up; and falls over onto its side.
GROUPS = {
    # everything above the legs
    "upper": dict(front=["hand-l", "arm-l", "hand-r", "body", "arm-r"], back=["arm-r", "hand-r", "body", "arm-l", "hand-l"],
                  pivot=dict(front=(2, -18), back=(-4, -16))),
    # the arm on the foe's side (its right), about the shoulder, and its fist
    "near": dict(front=["arm-r", "hand-r"], back=["arm-r", "hand-r"], pivot=dict(front=(-12, -41), back=(12, -39)), parent="upper"),
    "fist": dict(front=["hand-r"], back=["hand-r"], pivot=dict(front=(-30, -34), back=(26, -34)), parent="near"),
    # the other arm
    "far": dict(front=["arm-l", "hand-l"], back=["arm-l", "hand-l"], pivot=dict(front=(18, -45), back=(-21, -35)), parent="upper"),
}
SWAPS = {"eyes": dict(front=("body-overlay", {"open": "body-eyes-open", "closed": "body-eyes-closed"}))}
REST = {}
SHUT = {"eyes": "closed"}
def arms(a, b=None): return {"near": dict(turn=-a), "far": dict(turn=a if b is None else b)}   # positive: both lift outward
def punch(arm, fist, far=0): return {"near": dict(f=arm), "fist": dict(f=fist), "far": dict(f=far)}
# on its side: the whole body a quarter turn away from the foe, its feet kicked out toward the foe (which also
# keeps it inside the frame), lifted until its flank rests on the floor; the arm underneath folds up, not through the floor
def fall(turn, f, front, back): return dict(front=dict(turn=turn, f=f, d=front), back=dict(turn=turn, f=f, d=back))
def down(a, bounce=0, far=120): return {"all": fall(-90, 12, -31 - bounce, -21 - bounce), **SHUT, "near": dict(turn=-a), "far": dict(turn=far)}

MOVES = {
    "Attack": dict(length=46, what="draws its fist back, steps in and throws a straight punch", poses=[
        (0, REST), (3, {"upper": dict(sy=0.96), **punch(-2, -1)}),
        (6, {"all": dict(f=-3), "upper": dict(sy=0.93, f=-1), **punch(-4, -2, 2)}),
        (13, {"all": dict(f=-4), "upper": dict(sy=0.91, f=-1), **punch(-5, -3, 3)}),
        (16, {"all": dict(f=4, d=-2), "upper": dict(sy=1.03, f=2), **punch(2, 1)}),
        (19, {"all": dict(f=9), "upper": dict(f=2), **punch(6, 4, -3)}),
        (22, {"all": dict(f=10), "upper": dict(f=2, sy=0.97), **punch(5, 4, -3)}),
        (28, {"all": dict(f=9), "upper": dict(f=2, sy=0.98), **punch(3, 2, -2)}),
        (32, {"all": dict(f=5, d=-2), **punch(0, 0)}),
        (36, {"all": dict(f=2), "upper": dict(sy=0.96), **punch(-1, 0)}), (41, REST)]),
    "Hit": dict(length=28, what="knocked back, eyes shut, arms flung up", poses=[
        (0, REST), (2, {"all": dict(f=-4), "upper": dict(sy=0.94, f=-1), **SHUT, **arms(14)}),
        (5, {"all": dict(f=-7, d=-2), "upper": dict(sy=0.91, f=-2), **SHUT, **arms(26)}),
        (8, {"all": dict(f=-6), "upper": dict(sy=0.95, f=-2), **SHUT, **arms(16)}),
        (12, {"all": dict(f=-6), "upper": dict(sy=0.93, f=-1), **SHUT, **arms(22)}),
        (16, {"all": dict(f=-4), "upper": dict(f=-1), **SHUT, **arms(10)}),
        (20, {"all": dict(f=-2), "upper": dict(sy=0.97), **arms(4)}), (24, REST)]),
    "Faint": dict(length=60, what="sways, topples over onto its side and lies still", poses=[
        (0, REST), (5, {"upper": dict(f=-2, sy=0.97), **SHUT, **arms(-6)}),
        (11, {"upper": dict(f=1), **SHUT, **arms(6)}),
        (17, {"upper": dict(f=-3, sy=0.93), **SHUT, **arms(-12)}),
        (23, {"all": fall(-30, 4, -13, -8), **SHUT, **arms(15, 60)}),
        (27, {"all": fall(-65, 9, -24, -15), **SHUT, **arms(-30, 150)}),
        (31, down(20)), (35, down(35, 3)), (39, down(0)), (44, down(-50)), (49, down(-40))]),
}
