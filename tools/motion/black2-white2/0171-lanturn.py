SPRITE = "black2-white2/0171-lanturn.spu"
# Lanturn: a big floating angler fish with a lure on a long stalk and a small light on a short one. It pulls
# back with its lure raised and lunges, the lure whipping down at the foe; it is knocked back with its eyes
# shut, the lure flung up; it sags, drops to the floor and lies there limp, lure and tail down.
PIVOT = dict(front=(1, -10), back=(-4, -11))          # the belly: a squash keeps it where it is
GROUPS = {
    # the stalks and both lights turn as one about where the stalk leaves the head
    "lure": dict(front=["parts01", "ball01", "ball01-2", "ball02"], back=["parts01", "parts02", "ball01", "ball02"],
                 pivot=dict(front=(-3, -41), back=(1, -40))),
    "tail": dict(front=["tail"], back=["tail"], pivot=dict(front=(15, -26), back=(-17, -23))),
    # the fin on the near side (the only one the back view has) and the one behind the body
    "fin-near": dict(front=["l-arm"], back=["r-arm"], pivot=dict(front=(3, -21), back=(4, -22))),
    "fin-far": dict(front=["r-arm"], back=[], pivot=dict(front=(-5, -18), back=(0, 0))),
}
SWAPS = {"eyes": dict(front=("head-overlay", {"open": "head-eyes-open", "closed": "head-eyes-closed"}),
                      back=("head-overlay", {"open": "head-eyes-open", "closed": "head-eyes-closed"}))}

def go(f=0, d=0, **kw):
    """the whole body f pixels toward the foe and d down, in whole pixels in both views"""
    k = round(0.4 * f)
    return {"all": dict(front=dict(x=-f, y=k + d, **kw), back=dict(x=f, y=-k + d, **kw))}
def fins(a):
    """both fins' tips down by a degrees (up when a is negative)"""
    return {"fin-near": dict(front=dict(rot=a), back=dict(rot=a)), "fin-far": dict(front=dict(rot=-a))}
def lure(a): return {"lure": dict(turn=a)}     # toward the foe: the big light swings down
def tail(a): return {"tail": dict(turn=a)}     # away from the foe: the tail droops back
REST = {}
SHUT = {"eyes": "closed"}

MOVES = {
    "Attack": dict(length=50, what="pulls back with its lure raised, lunges and whips the lure down at the foe", poses=[
        (0, REST),
        (3, {**go(-2, 0, sx=0.97, sy=1.02), **lure(-8), **tail(4), **fins(-8)}),
        (6, {**go(-5, -1, sx=0.93, sy=1.05), **lure(-20), **tail(10), **fins(-20)}),
        (12, {**go(-6, -2, sx=0.92, sy=1.06), **lure(-26), **tail(12), **fins(-25)}),
        (16, {**go(3, 0, sx=1.06, sy=0.96), **lure(-14), **tail(-6), **fins(10)}),
        (18, {**go(12, 0, sx=1.1, sy=0.93), **lure(-8), **tail(-18), **fins(25)}),
        (21, {**go(13, 0, sx=1.04, sy=0.97), **lure(16), **tail(-10), **fins(18)}),
        (26, {**go(12, 0), **lure(10), **tail(-4), **fins(8)}),
        (31, {**go(7, -1), **lure(2), **tail(4)}),
        (36, {**go(3, 0), **lure(-5), **tail(2)}),
        (41, {**go(1, 0), **lure(2)}),
        (45, REST)]),
    "Hit": dict(length=32, what="knocked back with its eyes shut, the lure flung up", poses=[
        (0, REST),
        (2, {**go(-5, -2, sx=0.93, sy=1.05), **lure(-12), **tail(-10), **fins(-20), **SHUT}),
        (5, {**go(-8, -3, sx=0.9, sy=1.06), **lure(-18), **tail(-15), **fins(-30), **SHUT}),
        (9, {**go(-6, -2, sx=0.96, sy=1.02), **lure(10), **tail(-5), **fins(-15), **SHUT}),
        (13, {**go(-7, -2, sx=0.94, sy=1.03), **lure(-6), **tail(-10), **fins(-20), **SHUT}),
        (18, {**go(-3, -1), **lure(5), **tail(4), **SHUT}),
        (23, {**go(-1, 0), **lure(-2)}),
        (27, REST)]),
    "Faint": dict(length=60, what="sways, sags, drops to the floor and lies limp with its lure and tail down", poses=[
        (0, REST),
        (4, {**go(0, -2, sy=1.03), **lure(-8), **tail(5), **SHUT}),
        (9, {**go(-2, 1), **lure(8), **tail(-8), **fins(10), **SHUT}),
        (14, {**go(-1, -1, sy=1.02), **lure(-4), **tail(4), **SHUT}),
        (19, {**go(-2, 2), **lure(12), **tail(-10), **fins(15), **SHUT}),
        (24, {**go(-1, 4), **lure(16), **tail(-15), **fins(22), **SHUT}),
        (27, {**go(0, 7), **lure(20), **tail(-20), **fins(-15), **SHUT}),
        (30, {**go(1, 10, sx=1.07, sy=0.86), **lure(26), **tail(-30), **fins(8), **SHUT}),
        (33, {**go(1, 8, sx=1.02, sy=0.95), **lure(18), **tail(-22), **fins(-8), **SHUT}),
        (37, {**go(1, 10, sx=1.05, sy=0.9), **lure(22), **tail(-28), **fins(-4), **SHUT}),
    ]),
}
