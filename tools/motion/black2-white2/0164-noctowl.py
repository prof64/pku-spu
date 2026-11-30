SPRITE = "black2-white2/0164-noctowl.spu"
# Noctowl: a tall owl, big head with a feather crest, long folded wings, tail behind.
# It rears back, sweeps in with its wings spread and jabs with its head; staggers back when struck;
# sags, then falls over backward and lies on its side.
PIVOT = dict(front=(-3, -1), back=(-1, -3))
GROUPS = {
    # everything above the feet
    "upper": dict(front=["body", "head", "wing-l", "wing-r", "o"],
                  back=["body", "atama", "hane-r", "hane-l1", "hane-l2", "o"],
                  pivot=dict(front=(-3, -12), back=(-2, -12))),
    "head": dict(front=["head"], back=["atama"], pivot=dict(front=(-5, -38), back=(-1, -38)), parent="upper"),
    "wing-l": dict(front=["wing-l"], back=["hane-l1", "hane-l2"], pivot=dict(front=(5, -35), back=(-10, -36)), parent="upper"),
    "wing-r": dict(front=["wing-r"], back=["hane-r"], pivot=dict(front=(-10, -36), back=(7, -36)), parent="upper"),
    "tail": dict(front=["o"], back=["o"], pivot=dict(front=(4, -14), back=(-5, -14)), parent="upper"),
}
SWAPS = {"eyes": dict(front=("head-overlay", {"open": "head-eyes-open", "closed": "head-eyes-closed"}))}

def wings(a, b=None):
    """Both wings swung out from the shoulder by a degrees; b for the right wing if it differs."""
    b = a if b is None else b
    return {"wing-l": dict(front=dict(rot=-a), back=dict(rot=a)), "wing-r": dict(front=dict(rot=b), back=dict(rot=-b))}
def head(f=0, d=0): return {"head": dict(f=f, d=d)}
REST = {}
SHUT = {"eyes": "closed"}
# on its side: the tail swung round to lie along the floor, the wing on top hanging open
def down(lift, wl=10, wr=35, hd=0):
    return {"all": dict(front=dict(rot=90, x=-19, y=lift), back=dict(rot=-90, x=25, y=lift - 3)), **SHUT, **wings(wl, wr), **head(0, hd),
            "tail": dict(front=dict(rot=65))}

MOVES = {
    "Attack": dict(length=52, what="rears back, sweeps in with wings spread and jabs with its head", poses=[
        (0, REST),
        (3, {"upper": dict(sy=0.96), **head(-1, 1), **wings(6)}),
        (7, {"all": dict(f=-2), "upper": dict(sy=0.9), **head(-3, 2), **wings(14)}),
        (14, {"all": dict(f=-3), "upper": dict(sy=0.87), **head(-4, 3), **wings(20)}),
        (18, {"all": dict(f=4, d=-5), "upper": dict(sy=1.04), **head(1, -1), **wings(50)}),
        (21, {"all": dict(f=11, d=-6), **head(4, 1), **wings(70)}),
        (24, {"all": dict(f=13, d=-2), **head(6, 3), **wings(40)}),
        (29, {"all": dict(f=12), "upper": dict(sy=0.92), **head(4, 3), **wings(12)}),
        (35, {"all": dict(f=6, d=-3), **head(0, 0), **wings(30)}),
        (40, {"upper": dict(sy=0.95), **head(-1, 1), **wings(8)}),
        (45, REST)]),
    "Hit": dict(length=30, what="staggers back, eyes shut, head thrown back, wings jolted open", poses=[
        (0, REST),
        (2, {"all": dict(f=-4), "upper": dict(sy=0.95), **SHUT, **head(-3, -1), **wings(22)}),
        (5, {"all": dict(f=-8), "upper": dict(sy=0.92), **SHUT, **head(-5, -2), **wings(38)}),
        (9, {"all": dict(f=-8), "upper": dict(sy=0.9), **SHUT, **head(-3, 2), **wings(24)}),
        (13, {"all": dict(f=-7), "upper": dict(sy=0.95), **SHUT, **head(-4, 0), **wings(10)}),
        (17, {"all": dict(f=-6), "upper": dict(sy=0.93), **SHUT, **head(-2, 1), **wings(16)}),
        (21, {"all": dict(f=-3), **head(-1, 0), **wings(6)}),
        (25, REST)]),
    "Faint": dict(length=62, what="sags with its head sinking, falls over backward and lies on its side", poses=[
        (0, REST),
        (5, {"upper": dict(sy=0.96), **SHUT, **head(0, 2), **wings(8)}),
        (11, {"upper": dict(sy=0.9), **SHUT, **head(1, 5), **wings(16)}),
        (18, {"upper": dict(sy=0.86), **SHUT, **head(-2, 6), **wings(22)}),
        (23, {"all": dict(front=dict(rot=20, x=-4), back=dict(rot=-20, x=5)), **SHUT, **head(-2, 3), **wings(30), "tail": dict(front=dict(rot=15))}),
        (26, {"all": dict(front=dict(rot=45, x=-9, y=-3), back=dict(rot=-45, x=12, y=-3)), **SHUT, **head(-2, 0), **wings(40), "tail": dict(front=dict(rot=35))}),
        (29, {"all": dict(front=dict(rot=70, x=-15, y=-8), back=dict(rot=-70, x=20, y=-10)), **SHUT, **wings(48), "tail": dict(front=dict(rot=50))}),
        (32, down(-12, 30, 55)),
        (35, down(-15, 20, 45)),
        (39, down(-12))]),
}
