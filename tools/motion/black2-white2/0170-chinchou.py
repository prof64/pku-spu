SPRITE = "black2-white2/0170-chinchou.spu"
# Chinchou: a small angler fish that floats, with a lantern on each of two long stalks. It darts in and
# swings its lanterns at the foe, is knocked back with the lanterns trailing, and sinks to the floor limp.
PIVOT = dict(front=(0, -12), back=(-5, -12))          # the belly: the body squashes about it
GROUPS = {
    # a stalk and its lantern turn as one about the stalk's base on the head
    "near": dict(front=["syokkaku-r", "cyouchin-r"], back=["tuno-r", "cyo-r"], pivot=dict(front=(3, -28), back=(-9, -19))),
    "far": dict(front=["syokkaku-l", "cyouchin-l"], back=["tuno-l", "cyo-l"], pivot=dict(front=(6, -28), back=(-9, -18))),
    "fin-near": dict(front=["te-r"], back=["hand-r"], pivot=dict(front=(-10, -20), back=(6, -18))),
    "fin-far": dict(front=["te-l"], back=["hand-l"], pivot=dict(front=(9, -20), back=(-16, -20))),
}
SWAPS = {"eyes": dict(front=("atama-overlay", {"open": "atama-eyes-open", "closed": "atama-eyes-closed"}))}

def stalks(a, b=None): return {"near": dict(turn=a), "far": dict(turn=a if b is None else b)}
def fins(a): return {"fin-near": dict(turn=a), "fin-far": dict(turn=-a)}
REST = {}
SHUT = {"eyes": "closed"}

MOVES = {
    "Attack": dict(length=50, what="pulls back, darts in and swings its lanterns at the foe", poses=[
        (0, REST),
        (3, {"all": dict(f=-2, sx=0.96), **stalks(-8)}),
        (6, {"all": dict(f=-4, d=-1, sx=0.92, sy=1.04), **stalks(-18), **fins(-15), **SHUT}),
        (13, {"all": dict(f=-5, d=-2, sx=0.9, sy=1.06), **stalks(-24), **fins(-20), **SHUT}),
        (17, {"all": dict(f=4, sx=1.08, sy=0.95), **stalks(-10), **fins(15)}),
        (19, {"all": dict(f=11, sx=1.1, sy=0.94), **stalks(18), **fins(25)}),
        (22, {"all": dict(f=12, sx=1.04), **stalks(30), **fins(25)}),
        (28, {"all": dict(f=11), **stalks(22), **fins(10)}),
        (33, {"all": dict(f=6, d=-1), **stalks(8)}),
        (38, {"all": dict(f=2), **stalks(-6)}),
        (43, REST)]),
    "Hit": dict(length=30, what="knocked back with its eyes shut, lanterns trailing", poses=[
        (0, REST),
        (2, {"all": dict(f=-4, d=-1, sx=0.93), **stalks(16), **fins(20), **SHUT}),
        (5, {"all": dict(f=-7, d=-2, sx=0.9, sy=1.04), **stalks(28), **fins(30), **SHUT}),
        (9, {"all": dict(f=-5, d=-1, sx=0.95), **stalks(14), **fins(15), **SHUT}),
        (13, {"all": dict(f=-6, d=-2), **stalks(20), **fins(20), **SHUT}),
        (18, {"all": dict(f=-3), **stalks(-8), **SHUT}),
        (22, {"all": dict(f=-1), **stalks(4)}),
        (26, REST)]),
    "Faint": dict(length=60, what="shudders, sinks to the floor and lies limp, lanterns down", poses=[
        (0, REST),
        (5, {"all": dict(d=-2, sy=1.04), **stalks(-8, 8), **SHUT}),
        (11, {"all": dict(d=1), **stalks(6, -6), **fins(15), **SHUT}),
        (17, {"all": dict(d=-1, sy=1.03), **stalks(-5, 5), **SHUT}),
        (23, {"all": dict(d=3), **stalks(-10, 10), **fins(-25), **SHUT}),
        (27, {"all": dict(d=7), **stalks(-16, 14), **fins(-35), **SHUT}),
        (30, {"all": dict(d=11, sy=0.8, sx=1.08), "near": dict(front=dict(turn=10), back=dict(turn=22)),
              "far": dict(front=dict(turn=-8), back=dict(turn=-25)), **fins(20), **SHUT}),
        (34, {"all": dict(d=10, sy=0.9, sx=1.03), "near": dict(front=dict(turn=6), back=dict(turn=16)),
              "far": dict(front=dict(turn=-4), back=dict(turn=-18)), **fins(10), **SHUT}),
        (39, {"all": dict(d=11, sy=0.84, sx=1.06), "near": dict(front=dict(turn=13), back=dict(turn=27)),
              "far": dict(front=dict(turn=-10), back=dict(turn=-32)), **fins(25), **SHUT}),
    ]),
}
