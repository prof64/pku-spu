SPRITE = "black2-white2/0070-weepinbell.spu"
# Weepinbell: a hanging bell with a wide mouth and two leaves, floating off the floor. It pulls back and
# lunges mouth first, is knocked back when struck, and drops to the floor and rolls onto its side.
PIVOT = dict(front=(-3, -11), back=(5, -12))          # the bottom of the bell: it squashes and tips about it
GROUPS = {
    # the leaf on the foe's side, and the one behind
    "leaf-fore": dict(front=["leaf-l"], back=["r-leaf"], pivot=dict(front=(-6, -36), back=(9, -33))),
    "leaf-aft": dict(front=["leaf-r"], back=["l-leaf"], pivot=dict(front=(10, -30), back=(-12, -34))),
    "hook": dict(front=["hear"], back=["hair"], pivot=dict(front=(9, -55), back=(-7, -55))),
    "lips": dict(front=["mouse"], back=["mouse"], pivot=dict(front=(-5, -22), back=(9, -22))),
}
SWAPS = {"eyes": dict(front=("head-overlay", {"open": "head-eyes-open", "closed": "head-eyes-closed"}))}

def P(fore=0, aft=0, hook=0, lips=1.0, shut=False, **all_):
    p = {"leaf-fore": dict(turn=fore), "leaf-aft": dict(turn=aft), "hook": dict(turn=hook)}
    if lips != 1.0: p["lips"] = dict(sx=lips, sy=lips)
    if all_: p["all"] = dict(**all_)
    if shut: p["eyes"] = "closed"
    return p
def droop(a, **k): return P(fore=a, aft=-a, shut=True, **k)     # both leaves hanging
def down(lift, fore, aft, hook=-20):
    # on its side: turned a quarter away from the foe, resting on the floor, the leaves limp
    return {"all": dict(front=dict(turn=-90, d=-8 + lift, f=-2), back=dict(turn=-90, d=-6 + lift, f=-2)),
            "leaf-fore": dict(turn=fore), "leaf-aft": dict(turn=aft), "hook": dict(turn=hook), "eyes": "closed"}

MOVES = {
    "Attack": dict(length=50, what="draws back and up, then lunges mouth first and snaps", poses=[
        (0, {}), (3, P(8, -8, f=-2, d=-1)), (7, P(-15, 15, 10, 0.92, f=-5, d=-3, sx=0.95, sy=1.04)),
        (13, P(-20, 20, 14, 0.9, f=-7, d=-4, sx=0.93, sy=1.06)),
        (16, P(-25, -25, -20, 1.15, f=4, d=-2, sx=1.05, sy=0.97)),
        (19, P(-38, -38, -35, 1.25, f=12, sx=1.09, sy=0.94)),
        (22, P(12, 12, 15, 0.88, f=13, sx=0.95, sy=1.04)),
        (27, P(0, 0, 0, f=11)), (32, P(-6, 6, f=6, d=-2)), (37, P(4, -4, f=2, d=-1)), (41, P(f=-1)), (45, {})]),
    "Hit": dict(length=28, what="is knocked back, eyes shut, leaves flung forward", poses=[
        (0, {}), (2, P(30, 18, 25, 0.88, shut=True, f=-5, d=-1, sx=0.92, sy=1.04)),
        (5, P(42, 26, 35, 0.85, shut=True, f=-8, d=-2, sx=0.9, sy=1.06)),
        (9, P(15, 10, 10, shut=True, f=-6, sx=1.04, sy=0.97)), (13, P(24, 15, 15, shut=True, f=-7)),
        (17, P(6, 4, f=-4)), (21, P(-6, -4, f=-1)), (24, {})]),
    "Faint": dict(length=60, what="sags, drops to the floor and rolls onto its side", poses=[
        (0, {}), (4, droop(10, d=-2)), (9, droop(20, d=1, f=-2)), (15, droop(30, d=-1, f=1)),
        (21, droop(40, d=4, sy=0.97)), (25, droop(55, d=11, sy=0.88, sx=1.08)), (29, droop(45, d=11)),
        (32, {**droop(40), "all": dict(turn=-30, d=6)}), (35, {**droop(30), "all": dict(turn=-62, d=-6)}),
        (38, down(0, -10, 40)), (41, down(-2, -30, 60, -30)), (44, down(0, -22, 52))]),
}
