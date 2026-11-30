SPRITE = "black2-white2/0087-dewgong.spu"
# Dewgong: a sea lion sat upright, its tail curled up behind with the fluke over its back. It rears back
# and rams with its horn, jolts back when struck, and sinks down flat with its head and fluke dropped.
GROUPS = {
    "head": dict(front=["atama", "ago"], back=["head01", "jaw01"], pivot=dict(front=(2, -36), back=(0, -38))),
    "jaw": dict(front=["ago"], back=["jaw01"], pivot=dict(front=(-6, -37), back=(7, -36)), parent="head"),
    "fluke": dict(front=["o"], back=["tail01"], pivot=dict(front=(26, -49), back=(-21, -47))),
}
SWAPS = {"eyes": dict(front=("atama-overlay", {"open": "atama-eyes-open", "closed": "atama-eyes-closed"}),
                      back=("head01-overlay", {"open": "body01-2-eyes-open", "closed": "body01-2-eyes-closed"}))}

REST = {}
SHUT = {"eyes": "closed"}
def fluke(a): return {"fluke": dict(turn=a)}

# sunk: the body flattens about the floor, the head keeps its shape and drops chin first, the fluke flops over
def flat(sy, sx, drop, fl):
    keep = dict(sy=1 / sy, sx=1 / sx)
    return {"all": dict(sy=sy, sx=sx), "head": dict(front=dict(f=5, d=drop, **keep), back=dict(f=9, d=drop, **keep)),
            "fluke": dict(turn=fl, **keep), **SHUT}

MOVES = {
    "Attack": dict(length=52, what="rears back, lunges and rams with its horn, slides back", poses=[
        (0, REST),
        (3, {"all": dict(f=-2, sy=0.97), "head": dict(f=-1, d=-1), **fluke(6)}),
        (7, {"all": dict(f=-5, sy=0.93, sx=1.03), "head": dict(f=-3, d=-2), **fluke(12)}),
        (15, {"all": dict(f=-6, sy=0.91, sx=1.04), "head": dict(f=-4, d=-2), **fluke(16)}),
        (18, {"all": dict(f=4, d=-3, sy=1.03), "head": dict(f=2, d=1), **fluke(-8)}),
        (21, {"all": dict(f=13, d=-4, sx=1.06, sy=0.97), "head": dict(f=5, d=4), "jaw": dict(d=1), **fluke(-20)}),
        (27, {"all": dict(f=13, sx=1.04, sy=0.94), "head": dict(f=4, d=5), "jaw": dict(d=1), **fluke(-10)}),
        (32, {"all": dict(f=8, sy=0.97), "head": dict(f=1, d=1), **fluke(6)}),
        (37, {"all": dict(f=4, d=-2), **fluke(10)}),
        (42, {"all": dict(sy=0.96), **fluke(4)}),
        (46, REST)]),
    "Hit": dict(length=30, what="jolts back with its eyes shut, head thrown back", poses=[
        (0, REST),
        (2, {"all": dict(f=-5, sx=0.96), "head": dict(f=-3, d=-2), **SHUT, **fluke(12)}),
        (5, {"all": dict(f=-8, sx=0.93, sy=1.03), "head": dict(f=-5, d=-3), **SHUT, **fluke(20)}),
        (9, {"all": dict(f=-6, sx=0.96), "head": dict(f=-3, d=-1), **SHUT, **fluke(10)}),
        (13, {"all": dict(f=-7, sx=0.94), "head": dict(f=-4, d=-2), **SHUT, **fluke(15)}),
        (18, {"all": dict(f=-4), "head": dict(f=-2), **SHUT, **fluke(6)}),
        (22, {"all": dict(f=-1), **fluke(2)}),
        (26, REST)]),
    "Faint": dict(length=60, what="sways, then sinks flat: head and fluke drop to the floor", poses=[
        (0, REST),
        (5, {"head": dict(f=-2, d=-2), **SHUT, **fluke(-6)}),
        (11, {"all": dict(sy=0.97), "head": dict(f=2, d=1), **SHUT, **fluke(5)}),
        (17, {"head": dict(f=-3, d=-2), **SHUT, **fluke(-8)}),
        (23, {"all": dict(sy=0.93, sx=1.02), "head": dict(f=1, d=3), **SHUT, **fluke(8)}),
        (27, flat(0.84, 1.04, 10, 18)),
        (30, flat(0.74, 1.07, 18, 32)),
        (33, flat(0.64, 1.10, 27, 46)),
        (37, flat(0.69, 1.08, 24, 40)),
        (41, flat(0.64, 1.10, 27, 46))]),
}
