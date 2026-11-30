SPRITE = "black2-white2/0060-poliwag.spu"
# Poliwag: a round tadpole on two small feet, a thin tail trailing behind. It hops into the foe body first,
# is knocked back with its eyes shut, and topples backward to lie with its feet off the floor.
GROUPS = {
    "body": dict(front=["head", "sipo"], back=["head01", "tail01"], pivot=dict(front=(2, -8), back=(-2, -8))),
    "tail": dict(front=["sipo"], back=["tail01"], pivot=dict(front=(8, -11), back=(-8, -11)), parent="body"),
}
SWAPS = {"eyes": dict(front=("head-overlay", {"open": "head-eyes-open", "closed": "head-eyes-closed"}),
                      back=("head01-overlay", {"open": "head01-eyes-open", "closed": "head01-eyes-closed"}))}
REST = {}
SHUT = {"eyes": "closed"}
def tail(a): return {"tail": dict(turn=a)}          # positive: the tip lifts
# on its back the tail lies out along the floor behind it: slid 8 px out from under the body
def down(lift, t=75, f=-3): return {"all": dict(turn=-90, d=lift, f=f), **SHUT, "tail": dict(turn=t, d=-8)}

MOVES = {
    "Attack": dict(length=44, what="crouches, hops into the foe body first, hops back", poses=[
        (0, REST), (3, {"body": dict(sy=0.93), **tail(10)}),
        (6, {"all": dict(f=-2), "body": dict(sy=0.86, sx=1.05), **tail(25)}),
        (13, {"all": dict(f=-3), "body": dict(sy=0.82, sx=1.07), **tail(32)}),
        (16, {"all": dict(f=4, d=-4), "body": dict(sy=1.08, sx=0.96), **tail(-15)}),
        (19, {"all": dict(f=11, d=-6), "body": dict(sy=1.05), **tail(-28)}),
        (22, {"all": dict(f=12, d=-1), "body": dict(sy=0.88, sx=1.05), **tail(12)}),
        (27, {"all": dict(f=11), "body": dict(sy=0.94), **tail(-6)}),
        (31, {"all": dict(f=5, d=-4), **tail(-14)}),
        (35, {"all": dict(f=1), "body": dict(sy=0.92), **tail(10)}), (39, REST)]),
    "Hit": dict(length=26, what="knocked back, eyes shut, tail flung up", poses=[
        (0, REST), (2, {"all": dict(f=-4), "body": dict(sy=0.92, sx=1.04), **SHUT, **tail(30)}),
        (5, {"all": dict(f=-7, d=-2), "body": dict(sy=0.9, sx=1.05), **SHUT, **tail(42)}),
        (8, {"all": dict(f=-6), "body": dict(sy=0.95), **SHUT, **tail(20)}),
        (12, {"all": dict(f=-6), "body": dict(sy=0.92, sx=1.03), **SHUT, **tail(30)}),
        (16, {"all": dict(f=-3), **SHUT, **tail(12)}), (20, {"all": dict(f=-1), **tail(-6)}), (23, REST)]),
    "Faint": dict(length=56, what="wobbles, topples backward and lies still", poses=[
        (0, REST), (5, {"body": dict(sy=0.94, f=-1), **SHUT, **tail(-10)}),
        (11, {"body": dict(sy=1.02, f=1), **SHUT, **tail(8)}),
        (17, {"body": dict(sy=0.9, sx=1.04, f=-2), **SHUT, **tail(-18)}),
        (23, {"all": dict(turn=-30, d=-3), **SHUT, **tail(15)}),
        (27, {"all": dict(turn=-65, d=-9, f=-2), **SHUT, "tail": dict(turn=45, d=-4)}),
        (31, down(-16, 60)), (35, down(-18, 95)), (39, down(-16, 70)), (44, down(-16, 78))]),
}
