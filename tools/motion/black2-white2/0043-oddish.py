SPRITE = "black2-white2/0043-oddish.spu"
# Oddish: a bulb on two feet with five leaves. It hops in and whips its leaves forward, flinches with
# its leaves flung about, and tips over onto its side with the leaves gone limp.
PIVOT = dict(front=(2, 0), back=(0, 0))
GROUPS = {
    # the bulb and its leaves: squashes about the bottom of the bulb, the feet stay planted
    "upper": dict(front=["mouse", "body", "hear", "hear-l", "hear-r", "hear-l2", "hear-r2"],
                  back=["head", "leaf1", "leaf2", "leaf3", "leaf4", "leaf5"],
                  pivot=dict(front=(2, -4), back=(0, -4))),
    # leaves, named by the side they are on: near = the foe's side
    "near-low": dict(front=["hear-l"], back=["leaf3"], pivot=dict(front=(1, -17), back=(3, -19)), parent="upper"),
    "near-high": dict(front=["hear-l2"], back=["leaf5"], pivot=dict(front=(2, -20), back=(0, -18)), parent="upper"),
    "mid": dict(front=["hear"], back=["leaf1"], pivot=dict(front=(6, -19), back=(-2, -19)), parent="upper"),
    "far-high": dict(front=["hear-r2"], back=["leaf4"], pivot=dict(front=(6, -19), back=(-4, -20)), parent="upper"),
    "far-low": dict(front=["hear-r"], back=["leaf2"], pivot=dict(front=(2, -15), back=(-6, -19)), parent="upper"),
}
SWAPS = {"eyes": dict(front=("body-overlay", {"open": "body-eyes-open", "closed": "body-eyes-closed"})),
         "mouth": dict(front=("mouse", {"shut": "mouse", "open": "mouse-2"}))}

def leaves(a, spread=0):
    """All five turned a degrees toward the foe; spread opens the fan (positive: the sides droop)."""
    return {"near-low": dict(turn=a + spread), "near-high": dict(turn=a + spread * 0.6), "mid": dict(turn=a),
            "far-high": dict(turn=a - spread * 0.6), "far-low": dict(turn=a - spread)}
REST = {}
SHUT = {"eyes": "closed"}
OPEN = {"mouth": "open"}
def down(lift, f=0, limp=1.0):
    # on its side, leaves away from the foe: the ones underneath folded up off the floor, the ones on top
    # still fanned out at first (limp=0), then sagging onto the rest
    return {"all": dict(turn=-90, d=lift, f=f), **SHUT, "near-low": dict(turn=-26 * limp), "near-high": dict(turn=-14 * limp),
            "mid": dict(turn=-4 * limp), "far-high": dict(front=dict(turn=24), back=dict(turn=34)),
            "far-low": dict(front=dict(turn=50), back=dict(turn=68))}

MOVES = {
    "Attack": dict(length=46, what="crouches, hops in and whips its leaves forward, hops back", poses=[
        (0, REST), (3, {"upper": dict(sy=0.92), **leaves(-10)}),
        (6, {"upper": dict(sy=0.82), **SHUT, **leaves(-20, -8)}),
        (13, {"upper": dict(sy=0.78), **SHUT, **leaves(-28, -10)}),
        (16, {"all": dict(f=5, d=-4), "upper": dict(sy=1.08), **OPEN, **leaves(-12)}),
        (19, {"all": dict(f=11, d=-6), "upper": dict(sy=1.05), **OPEN, **leaves(30)}),
        (22, {"all": dict(f=12, d=-2), **OPEN, **leaves(45, 6)}),
        (26, {"all": dict(f=11), "upper": dict(sy=0.85), **OPEN, **leaves(28, 8)}),
        (31, {"all": dict(f=5, d=-3), **leaves(-10)}),
        (36, {"upper": dict(sy=0.92), **leaves(-6, 5)}), (40, REST)]),
    "Hit": dict(length=28, what="knocked back, eyes shut, leaves flung forward then back", poses=[
        (0, REST), (2, {"all": dict(f=-4), "upper": dict(sy=0.92), **SHUT, **OPEN, **leaves(25)}),
        (5, {"all": dict(f=-7), "upper": dict(sy=0.87), **SHUT, **OPEN, **leaves(36, 6)}),
        (8, {"all": dict(f=-6), "upper": dict(sy=0.95), **SHUT, **OPEN, **leaves(-15)}),
        (12, {"all": dict(f=-6), "upper": dict(sy=0.91), **SHUT, **leaves(-22, 6)}),
        (16, {"all": dict(f=-4), **SHUT, **leaves(-8)}),
        (20, {"all": dict(f=-2), **leaves(5)}), (24, REST)]),
    "Faint": dict(length=58, what="staggers, leaves droop, tips over onto its side and lies still", poses=[
        (0, REST), (5, {"all": dict(f=-2), **SHUT, **OPEN, **leaves(12)}),
        (11, {"all": dict(f=1), **SHUT, **OPEN, **leaves(-12, 8)}),
        (17, {"all": dict(f=-1), "upper": dict(sy=0.92), **SHUT, **leaves(4, 20)}),
        (24, {"upper": dict(sy=0.84), **SHUT, **leaves(0, 34)}),
        (30, {"all": dict(turn=-30, d=-1), **SHUT, **leaves(-8, 26)}),
        (33, {"all": dict(turn=-62, d=-4), **SHUT, **leaves(-10, 14)}),
        (36, down(-9, 0, 0)), (39, down(-11, -1, 0.2)), (42, down(-9, -1, 0.5)), (47, down(-9, -1, 1.0))]),
}
