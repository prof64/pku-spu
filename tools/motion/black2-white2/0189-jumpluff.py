SPRITE = "black2-white2/0189-jumpluff.spu"
# Jumpluff: a blue puffball floating under three cotton puffs, one on its head and one on each arm. It
# raises both arm puffs, swoops in and slams them down on the foe. Struck, it is knocked back with its puffs
# flung up. Fainting, its puffs go limp, it drops onto them on the floor and its head puff flops over.
GROUPS = {
    # the round body with its feet and tail: squashes about its underside
    "body": dict(front=["head01", "l-foot02", "r-foot02", "tail02"], back=["head01", "l-foot02", "r-foot02", "tail02"],
                 pivot=dict(front=(1, -19), back=(0, -19))),
    # the head puff, turning at its stem
    "puff": dict(front=["parts02"], back=["parts02"], pivot=dict(front=(4, -41), back=(-1, -41)), parent="body"),
    # the arm on the foe's side and the one on the far side, each turning at the shoulder
    "arm-near": dict(front=["r-arm02"], back=["r-arm02"], pivot=dict(front=(-9, -33), back=(11, -27)), parent="body"),
    "arm-far": dict(front=["l-arm02"], back=["l-arm02"], pivot=dict(front=(9, -31), back=(-10, -31)), parent="body"),
}
SWAPS = {"eyes": dict(front=("head01-overlay", {"open": "head01-eyes-open", "closed": "head01-eyes-closed"}))}

REST = {}
SHUT = {"eyes": "closed"}
def lift(a, b=None): return {"arm-near": dict(turn=-a), "arm-far": dict(turn=a if b is None else b)}       # both arms up
def droop(a, b=None): return {"arm-near": dict(turn=a), "arm-far": dict(turn=-(a if b is None else b))}   # both arms down
def sq(bx, by, px=1.0, py=1.0, turn=0):
    """The body squashed (bx, by); the head puff ends up at (px, py) whatever the body does, leaning `turn`."""
    return {"body": dict(sx=bx, sy=by), "puff": dict(sx=round(px / bx, 3), sy=round(py / by, 3), turn=turn)}
# On the floor: the puff that hangs high in each view (on the left) droops onto the floor; the low one is there already.
def limp(high, low): return {"arm-near": dict(front=dict(turn=high), back=dict(turn=low)),
                             "arm-far": dict(front=dict(turn=-low), back=dict(turn=-high))}
def fall(d, **k): return {"all": dict(d=d, **k)}

MOVES = {
    "Attack": dict(length=46, what="raises both arm puffs, swoops in and slams them down on the foe", poses=[
        (0, REST),
        (3, {**sq(1.05, 0.94), **lift(15)}),
        (7, {"all": dict(f=-4, d=-3), **sq(1.06, 0.93, 0.97, 1.04), **lift(45, 55)}),
        (12, {"all": dict(f=-6, d=-4), **sq(1.08, 0.91, 0.96, 1.05), **lift(55, 65)}),
        (17, {"all": dict(f=4, d=-1), **sq(0.95, 1.05), **lift(20, 25)}),
        (20, {"all": dict(f=13, d=2), **sq(1.1, 0.9, 1.04, 0.97, turn=8), **droop(45, 25)}),
        (23, {"all": dict(f=12, d=2), **sq(1.04, 0.96, turn=4), **droop(40, 20)}),
        (28, {"all": dict(f=6, d=-1), **droop(10, 5)}),
        (34, {"all": dict(f=2), **lift(6)}),
        (40, REST)]),
    "Hit": dict(length=30, what="is knocked back with its eyes shut and its puffs flung up", poses=[
        (0, REST),
        (2, {"all": dict(f=-7, d=-2), **sq(0.9, 1.07, 0.96, 1.03, turn=8), **lift(30, 35), **SHUT}),
        (5, {"all": dict(f=-9, d=-3), **sq(0.93, 1.05, turn=6), **lift(38, 45), **SHUT}),
        (9, {"all": dict(f=-7, d=-2), **sq(1.04, 0.96, 1.02, 0.98), **lift(15, 20), **SHUT}),
        (13, {"all": dict(f=-6, d=-1), **lift(5), **SHUT}),
        (18, {"all": dict(f=-3), **droop(6)}),
        (23, {"all": dict(f=-1), **droop(2)}),
        (27, REST)]),
    "Faint": dict(length=60, what="its puffs go limp, it drops onto them on the floor and its head puff flops over", poses=[
        (0, REST),
        (4, {"all": dict(f=-2), **sq(1.04, 0.95), **droop(12), **SHUT}),
        (9, {**fall(-2), **droop(22, 10), **SHUT}),
        (14, {**fall(3), **limp(30, 8), **SHUT}),
        (18, {**fall(8), **sq(0.96, 1.04, turn=-25), **limp(40, 8), **SHUT}),
        (21, {**fall(13), **sq(1.1, 0.9, turn=-55), **limp(50, 6), **SHUT}),
        (24, {**fall(11), **sq(1.0, 1.0, turn=-80), **limp(46, 6), **SHUT}),
        (27, {**fall(13), **sq(1.06, 0.94, turn=-90), **limp(52, 5), **SHUT}),
        (33, {**fall(13), **sq(1.05, 0.95, turn=-90), **limp(54, 5), **SHUT})]),
}
