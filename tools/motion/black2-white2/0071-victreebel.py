SPRITE = "black2-white2/0071-victreebel.spu"
# Victreebel: a big hanging pitcher with a toothed mouth, a leaf lid on a vine, two side leaves and a vine tail.
# It throws its lid open, lunges and bites; is knocked back when struck; and keels over onto its side.
PIVOT = dict(front=(-1, -16), back=(-2, -17))          # the bottom of the pitcher: it squashes and tips about it
GROUPS = {
    # the lid over the mouth, hinged on the side away from the foe
    "lid": dict(front=["leaf"], back=["leaf-t"], pivot=dict(front=(12, -61), back=(-10, -61))),
    # the side leaf on the foe's side, and the one behind
    "leaf-fore": dict(front=["hand-l"], back=["leaf-r"], pivot=dict(front=(-8, -30), back=(5, -27))),
    "leaf-aft": dict(front=["hand-r"], back=["leaf-l"], pivot=dict(front=(9, -25), back=(-14, -27))),
    # the end of the vine, hanging from under the pitcher
    "tail": dict(front=["tuta2"], back=["mi"], pivot=dict(front=(-13, -19), back=(-8, -12))),
}
SWAPS = {"eyes": dict(front=("head-overlay", {"open": "head-eyes-open", "closed": "head-eyes-closed"}))}

def P(lid=0, fore=0, aft=0, tail=0, shut=False, **all_):
    p = {"lid": dict(turn=lid), "leaf-fore": dict(turn=fore), "leaf-aft": dict(turn=aft), "tail": dict(turn=tail)}
    if all_: p["all"] = dict(**all_)
    if shut: p["eyes"] = "closed"
    return p
def sag(a, lid=0, **k): return P(lid=lid, fore=a, aft=-a, shut=True, **k)       # both side leaves hanging
def down(lift, lid, fore, aft, tail):
    # on its side: turned a quarter away from the foe, the pitcher resting on the floor, lid and leaves limp
    return {**P(lid, fore, aft, tail, shut=True),
            "all": dict(front=dict(turn=-90, d=lift[0], f=3), back=dict(turn=-90, d=lift[1], f=3))}

MOVES = {
    "Attack": dict(length=52, what="throws its lid open and rears back, then lunges and bites down", poses=[
        (0, {}), (3, P(-10, f=-2)), (7, P(-30, -12, 12, -8, f=-5, d=-3, sx=0.96, sy=1.04)),
        (13, P(-42, -16, 16, -12, f=-7, d=-4, sx=0.94, sy=1.06)),
        (16, P(-45, -20, -20, 10, f=4, d=-2, sx=1.04, sy=0.97)),
        (19, P(-32, -32, -32, 22, f=12, sx=1.07, sy=0.95)),
        (22, P(6, 10, 10, 8, f=13, d=1, sx=1.03, sy=0.94)),
        (27, P(0, 0, 0, 0, f=11)), (32, P(0, -6, 6, -6, f=6, d=-2)), (37, P(0, 4, -4, 0, f=2, d=-1)),
        (41, P(f=-1)), (45, {})]),
    "Hit": dict(length=30, what="is knocked back, eyes shut, lid jolted open", poses=[
        (0, {}), (2, P(-18, 24, 9, -14, shut=True, f=-5, d=-1, sx=0.93, sy=1.04)),
        (5, P(-28, 34, 14, -22, shut=True, f=-8, d=-2, sx=0.91, sy=1.06)),
        (9, P(-10, 14, 5, -8, shut=True, f=-6, sx=1.03, sy=0.97)), (13, P(-16, 20, 9, -12, shut=True, f=-7)),
        (18, P(-4, 6, 3, -2, f=-4)), (22, P(4, -5, -3, 4, f=-1)), (26, {})]),
    "Faint": dict(length=62, what="sways, sags, and keels over onto its side", poses=[
        (0, {}), (4, sag(8, 4, f=-2)), (10, sag(16, 6, f=2, d=1)), (16, sag(24, 8, f=-3, d=1)),
        (22, sag(32, 10, d=3, sy=0.95, sx=1.03)),
        (27, {**sag(30, 6), "all": dict(turn=-25, d=2)}), (31, {**sag(25, -5), "all": dict(turn=-58, d=1)}),
        (34, down((-5, -2), -12, -10, 45, 20)), (37, down((-7, -4), -28, -25, 70, 40)), (40, down((-5, -2), -20, -15, 58, 32))]),
}
