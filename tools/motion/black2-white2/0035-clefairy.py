SPRITE = "black2-white2/0035-clefairy.spu"
# Clefairy: a round fairy with one hand raised. It pounds with that hand, flinches, and keels over on its back.
GROUPS = {
    # everything above the feet squashes and slides as one
    "upper": dict(front=["body", "hear", "mimi", "mimi2", "wing", "hand-l", "hand-r"],
                  back=["body", "head", "ear-l", "ear-r", "wing-l", "wing-r", "tail", "hand-r"],
                  pivot=dict(front=(3, -5), back=(2, -4))),
    # the raised hand, on the foe's side in both views
    "arm": dict(front=["hand-l"], back=["hand-r"], pivot=dict(front=(-9, -16), back=(13, -15)), parent="upper"),
    "arm-far": dict(front=["hand-r"], back=[], pivot=dict(front=(11, -17), back=(0, 0)), parent="upper"),
    "ear-near": dict(front=["mimi2"], back=["ear-r"], pivot=dict(front=(-5, -27), back=(10, -28)), parent="upper"),
    "ear-far": dict(front=["mimi"], back=["ear-l"], pivot=dict(front=(9, -25), back=(-8, -30)), parent="upper"),
    "tail": dict(front=[], back=["tail"], pivot=dict(front=(0, 0), back=(-5, -14)), parent="upper"),
}
SWAPS = {"eyes": dict(front=("body-overlay", {"open": "body-eyes-open", "closed": "body-eyes-closed"}))}

def ears(a): return {"ear-near": dict(turn=a), "ear-far": dict(turn=a)}
REST = {}
SHUT = {"eyes": "closed"}
def down(lift, flat=0.82, ear=-25, arm=-20):
    # on its back: turned a quarter away from the foe, flattened against the floor, lifted so it rests on it
    # the far ear is underneath: folded up along the head so it does not poke through the floor
    return {"all": dict(front=dict(turn=-90, d=lift[0], sx=flat, sy=1.04), back=dict(turn=-90, d=lift[1], sx=flat, sy=1.04)), **SHUT, "ear-near": dict(turn=ear), "ear-far": dict(turn=35),
            "arm": dict(turn=arm), "arm-far": dict(turn=-arm), "tail": dict(turn=-10)}

MOVES = {
    "Attack": dict(length=50, what="pulls its raised hand back, hops in and pounds down with it, hops back", poses=[
        (0, REST),
        (3, {"all": dict(f=-1), "upper": dict(sy=0.94), "arm": dict(turn=-8, d=-1), **ears(-8)}),
        (6, {"all": dict(f=-3), "upper": dict(sy=0.88, sx=1.04), "arm": dict(turn=-14, d=-3), **ears(-18), "tail": dict(turn=-10)}),
        (12, {"all": dict(f=-4), "upper": dict(sy=0.85, sx=1.05), "arm": dict(turn=-18, d=-4), **ears(-22), "tail": dict(turn=-14)}),
        (17, {"all": dict(f=3, d=-4), "upper": dict(sy=1.06), "arm": dict(turn=-10), **ears(12), "tail": dict(turn=10)}),
        (20, {"all": dict(f=9, d=-6), "upper": dict(sy=1.05), "arm": dict(turn=40), **ears(22), "tail": dict(turn=16)}),
        (23, {"all": dict(f=12, d=-1), "upper": dict(sy=0.9, sx=1.04), "arm": dict(turn=85), **ears(10), "tail": dict(turn=8)}),
        (26, {"all": dict(f=12), "upper": dict(sy=0.93, sx=1.03), "arm": dict(turn=78), **ears(4)}),
        (32, {"all": dict(f=7, d=-4), "arm": dict(turn=35), **ears(-10), "tail": dict(turn=-8)}),
        (36, {"all": dict(f=2, d=-2), "arm": dict(turn=10), **ears(-6)}),
        (40, {"upper": dict(sy=0.94), **ears(-4)}),
        (44, REST)]),
    "Hit": dict(length=28, what="knocked back with its eyes shut, ears and hand thrown back", poses=[
        (0, REST),
        (2, {"all": dict(f=-4), "upper": dict(sy=0.95, f=-1), **SHUT, **ears(-22), "arm": dict(turn=-18), "arm-far": dict(turn=-15), "tail": dict(turn=12)}),
        (5, {"all": dict(f=-7), "upper": dict(sy=0.91, sx=1.04, f=-2), **SHUT, **ears(-32), "arm": dict(turn=-28), "arm-far": dict(turn=-22), "tail": dict(turn=18)}),
        (9, {"all": dict(f=-5), "upper": dict(sy=0.96, f=-1), **SHUT, **ears(-20), "arm": dict(turn=-15), "arm-far": dict(turn=-10), "tail": dict(turn=8)}),
        (13, {"all": dict(f=-6), "upper": dict(sy=0.93, f=-1), **SHUT, **ears(-26), "arm": dict(turn=-20), "arm-far": dict(turn=-14), "tail": dict(turn=12)}),
        (17, {"all": dict(f=-3), "upper": dict(sy=0.97), **SHUT, **ears(-12), "arm": dict(turn=-8)}),
        (21, {"all": dict(f=-1), **ears(-5)}),
        (24, REST)]),
    "Faint": dict(length=58, what="wobbles with its eyes shut, tips over backward and lies on its back", poses=[
        (0, REST),
        (5, {"upper": dict(sy=0.95, f=-1), **SHUT, **ears(-12), "arm": dict(turn=-10)}),
        (11, {"upper": dict(sy=0.97, f=2), **SHUT, **ears(-20), "arm": dict(turn=10)}),
        (17, {"upper": dict(sy=0.92, f=-2), **SHUT, **ears(-28), "arm": dict(turn=-25), "tail": dict(turn=-8)}),
        (23, {"all": dict(front=dict(turn=-30, d=-7), back=dict(turn=-30, d=-4)), **SHUT, **ears(-30), "arm": dict(turn=-30)}),
        (26, {"all": dict(front=dict(turn=-62, d=-16), back=dict(turn=-62, d=-13)), **SHUT, **ears(-30), "arm": dict(turn=-35)}),
        (29, down((-18, -17), 0.74, -10, -40)),
        (32, down((-23, -23), 0.88, -30, -10)),
        (36, down((-19, -18), 0.8, -25, -20))]),
}
