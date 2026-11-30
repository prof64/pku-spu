import math
SPRITE = "black2-white2/0149-dragonite.spu"
# Dragonite: a big round-bellied dragon on two feet, small wings, a thick tail behind. It rears back with its
# near arm raised and wings up, lunges and swings the arm down; staggers back with its head snapped away; and
# topples forward flat on its belly, wings and tail dropping.
# "near" is its own right side (the left of the front view, the right of the back view), "far" its own left.
GROUPS = {
    # everything above the legs: squashes about the hips
    "upper": dict(front=["karada", "atama", "tuno1", "tuno2", "ude1", "ude2", "hane1", "hane2", "o1", "o2"],
                  back=["body", "head", "ear-l", "ear-r", "hand-l", "hand-r", "wing-l", "wing-r", "tail-a", "tail-b"],
                  pivot=dict(front=(3, -14), back=(-2, -14))),
    "head": dict(front=["atama", "tuno1", "tuno2"], back=["head", "ear-l", "ear-r"], pivot=dict(front=(2, -55), back=(5, -52)), parent="upper"),
    "arm-near": dict(front=["ude1"], back=["hand-r"], pivot=dict(front=(3, -50), back=(6, -46)), parent="upper"),
    "arm-far": dict(front=["ude2"], back=["hand-l"], pivot=dict(front=(9, -52), back=(-4, -50)), parent="upper"),
    "wing-near": dict(front=["hane2"], back=["wing-r"], pivot=dict(front=(8, -52), back=(2, -47)), parent="upper"),
    "wing-far": dict(front=["hane1"], back=["wing-l"], pivot=dict(front=(9, -50), back=(-5, -47)), parent="upper"),
    "tail": dict(front=["o1", "o2"], back=["tail-a", "tail-b"], pivot=dict(front=(10, -22), back=(0, -18)), parent="upper"),
    "tip": dict(front=["o2"], back=["tail-b"], pivot=dict(front=(30, -38), back=(-30, -28)), parent="tail"),
}
SWAPS = {"eyes": dict(front=("atama-overlay", {"open": "atama-eyes-open", "closed": "atama-eyes-closed"}),
                      back=("head-overlay", {"open": "head-eyes-open", "closed": "head-eyes-closed"}))}

REST = {}
SHUT = {"eyes": "closed"}
def arms(near, far=0): return {"arm-near": dict(turn=-near), "arm-far": dict(turn=far)}     # degrees raised
def wings(a): return {"wing-near": dict(turn=-a), "wing-far": dict(turn=a)}                 # degrees raised
def tail(a, b=None): return {"tail": dict(turn=a), "tip": dict(turn=a if b is None else b)}  # degrees raised

MOVES = {
    "Attack": dict(length=54, what="rears back with its arm raised and wings up, lunges and swings the arm down", poses=[
        (0, REST),
        (4, {"all": dict(f=-2), "upper": dict(sy=1.02), "head": dict(d=-1), **arms(25), **wings(8), **tail(-4)}),
        (8, {"all": dict(f=-4), "upper": dict(sy=1.04), "head": dict(f=-2, d=-2), **arms(55, 12), **wings(18), **tail(-8)}),
        (14, {"all": dict(f=-5), "upper": dict(sy=1.05), "head": dict(f=-3, d=-3), **arms(72, 16), **wings(24), **tail(-11)}),
        (18, {"all": dict(f=5), "head": dict(f=2), **arms(45, 6), **wings(10), **tail(4)}),
        (21, {"all": dict(f=13), "upper": dict(sy=0.95), "head": dict(f=4, d=3), **arms(-18, -8), **wings(-14), **tail(12)}),
        (26, {"all": dict(f=13), "upper": dict(sy=0.93), "head": dict(f=4, d=4), **arms(-24, -10), **wings(-18), **tail(8)}),
        (32, {"all": dict(f=8), "head": dict(f=2, d=1), **arms(-8), **wings(-8), **tail(-3)}),
        (38, {"all": dict(f=3), "upper": dict(sy=0.98), **tail(3)}),
        (44, REST)]),
    "Hit": dict(length=32, what="staggers back, head snapped away, eyes shut, arms and wings flung up", poses=[
        (0, REST),
        (2, {"all": dict(f=-4), "upper": dict(sy=0.97), "head": dict(f=-3, d=-2), **arms(18, 18), **wings(14), **tail(6), **SHUT}),
        (5, {"all": dict(f=-8), "upper": dict(sy=0.94), "head": dict(f=-4, d=-3), **arms(32, 30), **wings(24), **tail(11), **SHUT}),
        (9, {"all": dict(f=-7), "upper": dict(sy=0.98), "head": dict(f=-3, d=-1), **arms(20, 20), **wings(14), **tail(5), **SHUT}),
        (13, {"all": dict(f=-7), "upper": dict(sy=0.95), "head": dict(f=-4, d=-2), **arms(26, 25), **wings(19), **tail(8), **SHUT}),
        (18, {"all": dict(f=-4), "head": dict(f=-2), **arms(10, 10), **wings(8), **tail(3), **SHUT}),
        (23, {"all": dict(f=-1), **arms(3, 3)}),
        (27, REST)]),
    "Faint": dict(length=62, what="sways, then topples forward flat on its belly and lies still", poses=[
        (0, REST),
        (5, {"all": dict(f=-3), "head": dict(f=-2, d=-1), **arms(10, 10), **SHUT}),
        (11, {"all": dict(f=1), "upper": dict(sy=0.97), "head": dict(f=1, d=2), **arms(-6, -6), **wings(-8), **SHUT}),
        (17, {"all": dict(f=-2), "head": dict(d=1), **arms(4, 4), **wings(-12), **SHUT}),
        (23, {"upper": dict(sy=0.95), "head": dict(f=2, d=4), **arms(-10, -8), **wings(-18), **tail(-6), **SHUT}),
        (27, {"all": dict(front=dict(turn=30, x=12, y=-5), back=dict(turn=30, x=-10, y=-5)), **SHUT}),
        (30, {"all": dict(front=dict(turn=60, x=33, y=-10), back=dict(turn=60, x=-27, y=-18)), **SHUT}),
        (33, {"all": dict(front=dict(turn=90, x=42, y=-14), back=dict(turn=90, x=-30, y=-29)), **SHUT}),
        ]),
}
