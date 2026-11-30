SPRITE = "black2-white2/0072-tentacool.spu"
# Tentacool: a small jellyfish that floats. It pulls back and lashes its near tentacle, is knocked back with
# its tentacles flung forward, and sinks to the floor with the bell sagging and the tentacles limp.
GROUPS = {
    "bell": dict(front=["head01"], back=["head01"], pivot=dict(front=(1, -28), back=(-2, -27))),
    "skirt": dict(front=["body01", "parts01"], back=["parts01", "parts02"], pivot=dict(front=(5, -26), back=(-7, -28))),
    # the tentacle on the foe's side, and the one behind
    "near": dict(front=["r-arm01"], back=["r-arm01"], pivot=dict(front=(-3, -21), back=(1, -26)), parent="skirt"),
    "far": dict(front=["l-arm01"], back=["l-arm01"], pivot=dict(front=(10, -23), back=(-12, -26)), parent="skirt"),
}
SWAPS = {"eyes": dict(front=("head01-overlay", {"open": "head01-eyes-open", "closed": "head01-eyes-closed"}),
                      back=("head01-overlay", {"open": "head01-eyes-open", "closed": "head01-eyes-closed"}))}

# a hanging tentacle: a negative turn swings its tip toward the foe, a positive one away
def P(f=0, d=0, sy=1.0, sx=1.0, near=0, far=0, eyes=None, **more):
    p = {"all": dict(f=f, d=d), "bell": dict(sy=sy, sx=sx), "near": dict(turn=near), "far": dict(turn=far), **more}
    if eyes: p["eyes"] = eyes
    return p
REST = {}
# limp on the floor: swung outward and squashed flat
def limp(near, far, sy, sx=1.0): return {"near": dict(turn=near, sy=sy, sx=sx), "far": dict(turn=far, sy=sy, sx=sx)}
def fall(front, back): return dict(front=dict(d=front), back=dict(d=back))

MOVES = {
    "Attack": dict(length=48, what="pulls back and up, darts in and lashes its near tentacle", poses=[
        (0, REST), (3, P(-2, -1, 0.96, near=10, far=6)), (6, P(-4, -3, 0.90, 1.05, near=25, far=15)),
        (11, P(-5, -4, 0.86, 1.08, near=36, far=22)),
        (17, P(3, -3, 1.08, 0.96, near=-15, far=12)), (20, P(9, -2, 1.10, 0.95, near=-60, far=25)),
        (23, P(11, -2, 1.0, near=-82, far=30)), (29, P(10, -1, 0.95, 1.03, near=-55, far=18)),
        (33, P(5, -1, near=-22, far=8)), (38, P(2, 0, near=8, far=-5)), (42, REST)]),
    "Hit": dict(length=28, what="knocked back, bell squashed, eyes shut, tentacles flung forward", poses=[
        (0, REST), (2, P(-5, -1, 0.92, 1.05, near=-25, far=-20, eyes="closed")),
        (5, P(-8, -2, 0.86, 1.09, near=-40, far=-32, eyes="closed")),
        (9, P(-6, -1, 0.94, 1.03, near=-20, far=-15, eyes="closed")),
        (13, P(-7, -2, 0.90, 1.06, near=-28, far=-22, eyes="closed")),
        (17, P(-3, -1, near=-8, far=-6)), (22, REST)]),
    "Faint": dict(length=60, what="shudders, sinks to the floor, the bell sags and the tentacles go limp", poses=[
        (0, REST), (5, P(0, -2, 1.04, near=8, far=8, eyes="closed")), (11, P(-2, 1, 0.95, 1.03, near=-8, far=-8, eyes="closed")),
        (17, P(1, -1, 1.03, near=6, far=6, eyes="closed")),
        (23, {**P(0, 0, 1.06, 0.97, eyes="closed"), **limp(-20, 24, 0.9), "all": fall(5, 6)}),
        (27, {**P(0, 0, 1.06, 0.97, eyes="closed"), **limp(-30, 36, 0.75), "all": fall(12, 13)}),
        (31, {**P(0, 0, 0.80, 1.10, eyes="closed"), **limp(-32, 38, 0.55, 1.08), "all": fall(18, 20)}),
        (35, {**P(0, 0, 0.70, 1.14, eyes="closed"), **limp(-30, 36, 0.42, 1.14), "all": fall(19, 21)}),
        (41, {**P(0, 0, 0.76, 1.10, eyes="closed"), **limp(-30, 36, 0.48, 1.12), "all": fall(19, 21)})]),
}
