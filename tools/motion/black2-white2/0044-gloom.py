SPRITE = "black2-white2/0044-gloom.spu"
# Gloom: a round body on two feet under a heavy flower with drooping petals, drooling. It rocks back and
# butts with its flower, is knocked back with the flower lagging, and topples forward onto its side.
PIVOT = dict(front=(1, 0), back=(-1, 0))
GROUPS = {
    # everything above the feet: squashes about the bottom of the body
    "upper": dict(front=["body2", "mouth", "yodare", "yodare2", "hand", "hand-r", "flower", "hear1", "hear2", "hear3"],
                  back=["body", "hand-r", "hand-l", "head", "leaf-c", "leaf-l", "leaf-r"],
                  pivot=dict(front=(1, -7), back=(-1, -7))),
    # the flower and its petals: slides on top of the body
    "head": dict(front=["flower", "hear1", "hear2", "hear3"], back=["head", "leaf-c", "leaf-l", "leaf-r"],
                 pivot=dict(front=(1, -24), back=(-1, -24)), parent="upper"),
    "collar": dict(front=["hear1"], back=["leaf-c"], pivot=dict(front=(1, -24), back=(-1, -24)), parent="head"),
    # near = the foe's side
    "petal-near": dict(front=["hear2"], back=["leaf-r"], pivot=dict(front=(-9, -29), back=(9, -27)), parent="head"),
    "petal-far": dict(front=["hear3"], back=["leaf-l"], pivot=dict(front=(8, -25), back=(-10, -26)), parent="head"),
    "hand-near": dict(front=["hand"], back=["hand-r"], pivot=dict(front=(-9, -11), back=(7, -12)), parent="upper"),
    "hand-far": dict(front=["hand-r"], back=["hand-l"], pivot=dict(front=(9, -14), back=(-10, -12)), parent="upper"),
}
# its eyes are always shut; the mouth opens wide
SWAPS = {"mouth": dict(front=("mouth", {"shut": "mouth", "open": "mouth-2"}))}

def petals(a): return {"petal-near": dict(turn=a), "petal-far": dict(turn=a)}
def hands(a): return {"hand-near": dict(turn=a), "hand-far": dict(front=dict(), back=dict(turn=a))}
REST = {}
OPEN = {"mouth": "open"}
def down(lift=0, limp=1.0):
    # on its side, flower toward the foe: the collar pressed to the body, the petal and hand underneath
    # folded along the floor, the petal on top sagging
    return {"all": dict(front=dict(turn=90, d=-12 + lift), back=dict(turn=90, d=-13 + lift)),
            "collar": dict(sx=0.68), "petal-near": dict(front=dict(turn=74), back=dict(turn=88)),
            "hand-near": dict(turn=85), "petal-far": dict(turn=30 * limp), "hand-far": dict(front=dict(), back=dict(turn=25 * limp)),
            "head": dict(d=1), **OPEN}

MOVES = {
    "Attack": dict(length=48, what="rocks back, then lunges and butts with its flower", poses=[
        (0, REST), (3, {"upper": dict(sy=0.95), "head": dict(f=-1)}),
        (7, {"all": dict(f=-3), "upper": dict(sy=0.88), "head": dict(f=-3, d=1), **petals(-12), **hands(-25)}),
        (14, {"all": dict(f=-4), "upper": dict(sy=0.84), "head": dict(f=-4, d=1), **petals(-18), **hands(-35)}),
        (17, {"all": dict(f=4, d=-3), "upper": dict(sy=1.06), "head": dict(f=1, d=-1), **OPEN, **petals(-20), **hands(15)}),
        (20, {"all": dict(f=10, d=-4), "upper": dict(sy=1.04), "head": dict(f=4), **OPEN, **petals(-10), **hands(30)}),
        (23, {"all": dict(f=13), "upper": dict(sy=0.9), "head": dict(f=5, d=1), **OPEN, **petals(24), **hands(40)}),
        (28, {"all": dict(f=12), "upper": dict(sy=0.88), "head": dict(f=4, d=1), **OPEN, **petals(12), **hands(25)}),
        (33, {"all": dict(f=6, d=-2), "head": dict(f=1), **petals(-10)}),
        (38, {"upper": dict(sy=0.94), **petals(-4)}), (42, REST)]),
    "Hit": dict(length=30, what="knocked back, the flower lagging, petals and arms thrown up", poses=[
        (0, REST), (2, {"all": dict(f=-4), "upper": dict(sy=0.93), "head": dict(f=3), **OPEN, **petals(22), **hands(30)}),
        (5, {"all": dict(f=-7), "upper": dict(sy=0.88), "head": dict(f=4, d=1), **OPEN, **petals(32), **hands(45)}),
        (8, {"all": dict(f=-7), "upper": dict(sy=0.94), "head": dict(f=-2), **OPEN, **petals(-14), **hands(20)}),
        (12, {"all": dict(f=-6), "upper": dict(sy=0.9), "head": dict(f=-3, d=1), **OPEN, **petals(-20), **hands(-15)}),
        (17, {"all": dict(f=-4), "head": dict(f=-1), **petals(-8)}),
        (22, {"all": dict(f=-2), **petals(4)}), (26, REST)]),
    "Faint": dict(length=60, what="sways, sags, then topples forward onto its side and lies still", poses=[
        (0, REST), (5, {"all": dict(f=-2), "head": dict(f=2), **OPEN, **petals(10)}),
        (11, {"all": dict(f=1), "head": dict(f=-2), **OPEN, **petals(-10), **hands(-15)}),
        (17, {"all": dict(f=-1), "upper": dict(sy=0.93), "head": dict(f=2, d=1), **OPEN, **petals(8), **hands(-30)}),
        (24, {"upper": dict(sy=0.85), "head": dict(f=3, d=2), **OPEN, **petals(14), **hands(-45)}),
        (30, {"all": dict(turn=28, d=-1), "head": dict(f=3, d=1), **OPEN, **petals(16)}),
        (33, {"all": dict(turn=60, d=-6), "head": dict(f=2, d=1), "collar": dict(sx=0.85), **OPEN, **petals(24), "hand-near": dict(turn=50)}),
        (36, down(0, 0)), (39, down(-2, 0.3)), (42, down(0, 0.6)), (47, down(0, 1.0))]),
}
