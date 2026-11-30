SPRITE = "black2-white2/0187-hoppip.spu"
# Hoppip: a pink puff that floats under two leaves. It rams the foe, is knocked back with its leaves
# flung forward, and when it faints it drops to the floor and squashes flat, its leaves wilting down.
GROUPS = {
    # the round body with its feet and tail: squashes about its underside
    "body": dict(front=["head03", "r-foot03", "l-foot03", "tail02"], back=["head03", "l-foot03", "r-foot03", "tail02"],
                 pivot=dict(front=(-2, -10), back=(1, -10))),
    # the tall leaf on the foe's side and the long leaf on the far side, each turning at its stem
    "leaf-near": dict(front=["parts01"], back=["parts01"], pivot=dict(front=(1, -27), back=(-2, -26)), parent="body"),
    "leaf-far": dict(front=["parts02"], back=["parts02"], pivot=dict(front=(0, -27), back=(-1, -26)), parent="body"),
}
# the back view has no face, so only the front shuts its eyes
SWAPS = {"eyes": dict(front=("head03-overlay", {"open": "head03-eyes-open", "closed": "head03-eyes-closed"}))}

REST = {}
SHUT = {"eyes": "closed"}
def leaves(a, b=None): return {"leaf-near": dict(turn=a), "leaf-far": dict(turn=a if b is None else b)}   # lean toward the foe (+) or away (-)
def droop(near, far): return {"leaf-near": dict(turn=near), "leaf-far": dict(turn=-far)}                    # both sag outward and down
def fold(a): return {"leaf-near": dict(turn=-a), "leaf-far": dict(turn=a)}                                    # both lift together
def body(sx, sy): return {"body": dict(sx=sx, sy=sy)}

MOVES = {
    "Attack": dict(length=48, what="pulls back and squashes, then rams the foe and bounces back", poses=[
        (0, REST),
        (3, {**body(1.05, 0.94), **fold(10)}),
        (6, {"all": dict(f=-3, d=-2), **body(1.08, 0.9), **leaves(-15)}),
        (10, {"all": dict(f=-6, d=-4), **body(1.1, 0.87), **leaves(-24)}),
        (16, {"all": dict(f=3, d=-1), **body(1.1, 0.92), **leaves(-34)}),
        (19, {"all": dict(f=13, d=1), **body(0.88, 1.07), **leaves(18)}),
        (23, {"all": dict(f=12, d=1), **body(0.95, 1.03), **leaves(30)}),
        (28, {"all": dict(f=5, d=-2), **body(1.02, 0.98), **leaves(4)}),
        (33, {"all": dict(f=1, d=-1), **leaves(-10)}),
        (38, leaves(-4)),
        (42, REST)]),
    "Hit": dict(length=30, what="is knocked back with its eyes shut, its leaves flung forward", poses=[
        (0, REST),
        (2, {"all": dict(f=-7, d=-2), **body(0.88, 1.08), **leaves(28), **SHUT}),
        (5, {"all": dict(f=-9, d=-3), **body(0.92, 1.05), **leaves(36), **SHUT}),
        (9, {"all": dict(f=-7, d=-2), **body(1.03, 0.97), **leaves(18), **SHUT}),
        (13, {"all": dict(f=-6, d=-1), **leaves(8), **SHUT}),
        (18, {"all": dict(f=-3), **leaves(-8)}),
        (23, {"all": dict(f=-1), **leaves(-3)}),
        (27, REST)]),
    "Faint": dict(length=60, what="its leaves wilt, it drops to the floor and squashes flat", poses=[
        (0, REST),
        (4, {"all": dict(f=-2), **body(1.04, 0.95), **droop(12, 8), **SHUT}),
        (9, {"all": dict(d=-2), **droop(22, 12), **SHUT}),
        (14, {"all": dict(d=1), **droop(32, 18), **SHUT}),
        (19, {"all": dict(d=4), **body(0.95, 1.05), **droop(45, 24), **SHUT}),
        (22, {"all": dict(d=8), **body(1.14, 0.82), **droop(70, 34), **SHUT}),
        (26, {"all": dict(d=5), **body(0.98, 1.02), **droop(62, 30), **SHUT}),
        (30, {"all": dict(d=7), **body(1.1, 0.86), **droop(82, 38), **SHUT}),
        (36, {"all": dict(d=7), **body(1.08, 0.88), **droop(86, 40), **SHUT})]),
}
