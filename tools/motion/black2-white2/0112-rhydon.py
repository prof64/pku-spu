SPRITE = "black2-white2/0112-rhydon.spu"
# Rhydon: a heavy two-legged rhino with a drill horn and a thick tail. It rears back and drives its horn
# forward with a swipe of its arm, is knocked back when struck, and topples forward onto its belly.
PIVOT = dict(front=(14, 0), back=(-14, 0))
GROUPS = {
    # trunk and thighs: slide and squash above the planted feet
    "upper": dict(front=["munakazari", "onaka", "body", "foot-r2", "foot-l2"], back=["body", "body2", "toge", "toge2", "hiza"],
                  pivot=dict(front=(5, -6), back=(10, -5))),
    "head": dict(front=["head", "mouse", "mimi-r", "mimi-l", "kazari"], back=["atama", "ago", "r-mimi", "l-mimi", "r-hire2", "r-hire", "l-hire"],
                 pivot=dict(front=(0, -38), back=(8, -38)), parent="upper"),
    # the arm held out toward the foe, and the one on the far side
    "arm-near": dict(front=["hand-l", "hand-l2"], back=["r-kata", "r-ude"], pivot=dict(front=(-9, -36), back=(12, -32)), parent="upper"),
    "arm-far": dict(front=["hand-r", "hand-r2"], back=["l-kata", "l-ude"], pivot=dict(front=(17, -40), back=(-6, -36)), parent="upper"),
    # the far foot, which would stick up over the back once it lies down (front view only)
    "foot-far": dict(front=["foot-r"], pivot=dict(front=(22, -5))),
    "tail": dict(front=["tail"], back=["o3", "o2", "o1"], pivot=dict(front=(17, -13), back=(-6, -10)), parent="upper"),
}
SWAPS = {"eyes": dict(front=("head-overlay", {"open": "head-eyes-open", "closed": "head-eyes-closed"}),
                      back=("atama-overlay", {"open": "atama-eyes-open", "closed": "atama-eyes-closed"}))}
REST = {}
SHUT = {"eyes": "closed"}

def rear(f, sy, hf, hd, arm, tail):
    return {"upper": dict(f=f, sy=sy), "head": dict(f=hf, d=hd), "arm-near": dict(turn=arm), "tail": dict(turn=tail)}

def topple(a, lf, lb, head_f=0, arm=90, bf=0):
    """Toppling toward the foe by `a` degrees: the head stays level, the tail drops behind, the near arm tucks under."""
    return {"all": dict(front=dict(turn=a, d=lf), back=dict(turn=a, d=lb, f=bf)), "head": dict(turn=-a, f=head_f),
            "tail": dict(turn=-2 * a), "arm-near": dict(turn=arm), "foot-far": dict(x=-5 * a / 90), **SHUT}

MOVES = {
    "Attack": dict(length=56, what="rears back with its arm raised, then drives its horn forward and swipes down", poses=[
        (0, REST), (3, rear(-2, 0.97, -1, 1, -15, 4)), (6, rear(-4, 0.94, -3, 2, -35, 10)), (11, rear(-5, 0.92, -3, 3, -45, 14)),
        (16, {"all": dict(f=4, d=-2), "upper": dict(f=1, sy=1.03), "head": dict(f=3), "arm-near": dict(turn=-20), "tail": dict(turn=4)}),
        (19, {"all": dict(f=9, d=-1), "upper": dict(f=2), "head": dict(front=dict(f=5, d=-1), back=dict(f=3)), "arm-near": dict(front=dict(turn=20), back=dict(turn=12)), "tail": dict(turn=-10)}),
        (22, {"all": dict(f=11), "upper": dict(f=3, sy=0.97), "head": dict(front=dict(f=8, d=-2), back=dict(f=4)), "arm-near": dict(front=dict(turn=38), back=dict(turn=22)), "tail": dict(turn=-14)}),
        (28, {"all": dict(f=11), "upper": dict(f=2, sy=0.98), "head": dict(front=dict(f=6, d=-1), back=dict(f=3)), "arm-near": dict(front=dict(turn=30), back=dict(turn=18)), "tail": dict(turn=-8)}),
        (34, {"all": dict(f=7), "upper": dict(f=1), "head": dict(f=3), "arm-near": dict(turn=14), "tail": dict(turn=-3)}),
        (40, {"all": dict(f=3), "upper": dict(sy=0.97), "head": dict(f=1), "arm-near": dict(turn=5)}),
        (45, {"all": dict(f=1), "upper": dict(sy=0.98)}), (49, REST)]),
    "Hit": dict(length=30, what="is knocked back, head snapping away, arms flung up, eyes shut", poses=[
        (0, REST),
        (2, {"all": dict(f=-3), "upper": dict(f=-2, sy=0.96), "head": dict(f=-3, d=-2), "arm-near": dict(turn=-20), "arm-far": dict(turn=-10), "tail": dict(turn=-6), **SHUT}),
        (5, {"all": dict(f=-5), "upper": dict(f=-3, sy=0.94), "head": dict(f=-4, d=-3), "arm-near": dict(turn=-35), "arm-far": dict(turn=-16), "tail": dict(turn=-12), **SHUT}),
        (9, {"all": dict(f=-5), "upper": dict(f=-2, sy=0.96), "head": dict(f=-3, d=-1), "arm-near": dict(turn=-25), "arm-far": dict(turn=-10), "tail": dict(turn=-8), **SHUT}),
        (13, {"all": dict(f=-5), "upper": dict(f=-3, sy=0.95), "head": dict(f=-4, d=-2), "arm-near": dict(turn=-30), "arm-far": dict(turn=-12), "tail": dict(turn=-10), **SHUT}),
        (17, {"all": dict(f=-4), "upper": dict(f=-1), "head": dict(f=-2), "arm-near": dict(turn=-12), "tail": dict(turn=-4), **SHUT}),
        (21, {"all": dict(f=-2), "upper": dict(sy=0.98), "arm-near": dict(turn=-4)}), (25, REST)]),
    "Faint": dict(length=62, what="sways with its head hanging, then topples forward onto its belly, chin on the floor, tail limp", poses=[
        (0, REST),
        (5, {"upper": dict(f=-2), "head": dict(d=2), "arm-near": dict(turn=20), **SHUT}),
        (11, {"upper": dict(f=2, sy=0.97), "head": dict(d=4, f=1), "arm-near": dict(turn=45), "tail": dict(turn=-8), **SHUT}),
        (17, {"upper": dict(f=-1, sy=0.94), "head": dict(d=5, f=1), "arm-near": dict(turn=70), "tail": dict(turn=-14), **SHUT}),
        (22, topple(30, -11, -16, 2)), (25, topple(60, -24, -30, 5, bf=-6)), (28, topple(90, -31, -37, 9)),
        (31, topple(90, -34, -40, 7)), (35, topple(90, -31, -37, 9))]),
}
