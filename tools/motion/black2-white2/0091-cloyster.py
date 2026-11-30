SPRITE = "black2-white2/0091-cloyster.spu"
# Cloyster: a head inside a spiked shell of two halves. It shuts and pulls back, then rams forward with the
# shell thrown open and its spikes out; clamps shut and is knocked back when struck; topples onto its side.
GROUPS = {
    # the two halves of the shell, by the side of the screen they are on, with their spikes
    "vl": dict(front=["kai-l", "kai-l2"], back=["shell-r2", "shell-l2", "shell-l1"], pivot=dict(front=(0, 0), back=(0, 0))),
    "vr": dict(front=["kai-r", "kai-r2", "tail"], back=["shell-r1"], pivot=dict(front=(0, 0), back=(0, 0))),
    "sp-tl": dict(front=["toge-l"], back=["toge-l1"], pivot=dict(front=(-12, -40), back=(-8, -44)), parent="vl"),
    "sp-l": dict(front=["toge-l4"], back=[], pivot=dict(front=(-15, -20), back=(0, 0)), parent="vl"),
    "sp-bl": dict(front=["toge-l3"], back=["toge-l2"], pivot=dict(front=(-6, -9), back=(-4, -13)), parent="vl"),
    "sp-tr": dict(front=["toge-r"], back=["toge-r1"], pivot=dict(front=(11, -43), back=(13, -42)), parent="vr"),
    "sp-r": dict(front=["toge-r1"], back=["toge-r2"], pivot=dict(front=(19, -29), back=(16, -28)), parent="vr"),
    "sp-br": dict(front=["toge-r2"], back=["toge-r3"], pivot=dict(front=(14, -13), back=(12, -14)), parent="vr"),
    # the head between the halves, and its horn (only the front shows them)
    "head": dict(front=["body"], back=[], pivot=dict(front=(2, -26), back=(0, 0))),
    "horn": dict(front=["tuno"], back=[], pivot=dict(front=(2, -33), back=(0, 0)), parent="head"),
}
SWAPS = {"eyes": dict(front=("body-overlay", {"open": "body-eyes-open", "closed": "body-eyes-closed"}))}

REST = {}
SHUT = {"eyes": "closed"}
def shell(k): return {"vl": dict(x=-k), "vr": dict(x=k)}       # the halves apart (negative: pressed together)
def spikes(k):                                                 # every spike pushed out along its own line
    return {"sp-tl": dict(x=-k, y=-k), "sp-tr": dict(x=k, y=-k), "sp-l": dict(x=-k), "sp-r": dict(x=k),
            "sp-bl": dict(x=-k // 2, y=k // 2), "sp-br": dict(x=k, y=k // 2)}
def horn(a): return {"horn": dict(turn=a)}
# on its side: the whole shell turned a quarter away from the foe, lifted so its flank rests on the floor
def down(lift, squash=1.0, gap=2):
    return {"all": dict(turn=-90, f=12, sx=squash, front=dict(turn=-90, f=12, sx=squash, d=lift[0]), back=dict(turn=-90, f=12, sx=squash, d=lift[1])),
            **SHUT, **shell(gap), **horn(-25)}

MOVES = {
    "Attack": dict(length=48, what="shuts and pulls back, rams forward with the shell thrown open and spikes out, snaps shut", poses=[
        (0, REST),
        (3, {"all": dict(f=-2, sx=0.97), **shell(-1), **horn(-6)}),
        (6, {"all": dict(f=-5, sx=0.94), **shell(-1), **horn(-10)}),
        (14, {"all": dict(f=-6, sx=0.93), **shell(-1), **horn(-14)}),
        (17, {"all": dict(f=5, d=-3), **shell(2), **spikes(1), **horn(8)}),
        (20, {"all": dict(f=13, d=-4), **shell(3), **spikes(2), **horn(15), "head": dict(f=2)}),
        (26, {"all": dict(f=13, sx=0.95), **shell(-1), **horn(5)}),
        (31, {"all": dict(f=12)}),
        (35, {"all": dict(f=6, d=-2)}),
        (40, {"all": dict(f=2, sx=0.97)}),
        (44, REST)]),
    "Hit": dict(length=30, what="clamps shut and is knocked back, eyes shut", poses=[
        (0, REST),
        (2, {"all": dict(f=-5, d=-2), **shell(-1), **SHUT, **horn(-15)}),
        (5, {"all": dict(f=-9, d=-3, turn=-6), **shell(-1), **SHUT, **horn(-22)}),
        (8, {"all": dict(f=-9, sx=0.94), **shell(-1), **SHUT, **horn(-18)}),
        (12, {"all": dict(f=-6, sx=0.96), **shell(-1), **SHUT, **horn(-10)}),
        (16, {"all": dict(f=-7), **shell(-1), **SHUT, **horn(-14)}),
        (20, {"all": dict(f=-3), **horn(-6)}),
        (25, REST)]),
    "Faint": dict(length=60, what="sways with its shell going slack, topples onto its side and lies still", poses=[
        (0, REST),
        (5, {"all": dict(turn=-5), **SHUT, **shell(1), **horn(-10)}),
        (11, {"all": dict(turn=4), **SHUT, **shell(2), **horn(-15)}),
        (17, {"all": dict(turn=-8), **SHUT, **shell(2), **horn(-20)}),
        (23, {"all": dict(turn=-35, d=-13, f=4), **SHUT, **shell(2), **horn(-25)}),
        (26, {"all": dict(turn=-65, d=-25, f=8), **SHUT, **shell(2), **horn(-25)}),
        (29, down((-39, -27))),
        (33, down((-43, -31))),
        (37, down((-37, -25), 0.94)),
        (42, down((-39, -27)))]),
}
