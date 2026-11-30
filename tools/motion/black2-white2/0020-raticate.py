SPRITE = "black2-white2/0020-raticate.spu"
# Raticate: a stout rat standing upright, all teeth. It attacks by rearing back and lunging in with a
# bite, reels back when struck, and faints by toppling over onto its back.
GROUPS = {
    # everything above the feet: slides and squashes as one, about the feet
    "upper": dict(front=["body", "nose", "mouse1", "mouse2", "fusafusa", "hige-r", "hige-l", "mimi-r", "mimi-l", "hand-r", "hand-l", "tail"],
                  back=["body", "head", "ear-r", "ear-l", "hige", "nose", "mouth-t", "mouth-b", "hand", "tal-b", "tail-a"],
                  pivot=dict(front=(5, -3), back=(3, -3))),
    # the back view has its head as a part of its own; in the front view the head is drawn into the body
    "head": dict(front=[], back=["head", "ear-r", "ear-l", "hige", "nose", "mouth-t", "mouth-b"],
                 pivot=dict(front=(0, -25), back=(8, -26)), parent="upper"),
    "jaw-top": dict(front=["mouse1", "nose"], back=["mouth-t", "nose"], pivot=dict(front=(-12, -30), back=(24, -38)), parent="head"),
    "jaw-bot": dict(front=["mouse2"], back=["mouth-b"], pivot=dict(front=(-10, -18), back=(23, -27)), parent="head"),
    "ear-near": dict(front=["mimi-r"], back=["ear-r"], pivot=dict(front=(4, -32), back=(18, -36)), parent="head"),
    "ear-far": dict(front=["mimi-l"], back=["ear-l"], pivot=dict(front=(-15, -37), back=(4, -37)), parent="head"),
    "arm-near": dict(front=["hand-r"], back=["hand"], pivot=dict(front=(4, -18), back=(15, -20)), parent="upper"),
    "arm-far": dict(front=["hand-l"], back=[], pivot=dict(front=(-9, -15), back=(15, -20)), parent="upper"),
    "tail": dict(front=["tail"], back=["tal-b", "tail-a"], pivot=dict(front=(19, -15), back=(-8, -12)), parent="upper"),
}
SWAPS = {"eyes": dict(front=("body-overlay", {"open": "body-eyes-open", "closed": "body-eyes-closed"}),
                      back=("head-overlay", {"open": "head-eyes-open", "closed": "head-eyes-closed"}))}

def ears(a): return {"ear-near": dict(turn=a), "ear-far": dict(turn=a)}
def arms(a): return {"arm-near": dict(turn=a), "arm-far": dict(turn=a)}
def jaws(n): return {"jaw-top": dict(d=-n), "jaw-bot": dict(d=n)}      # positive: wider open; negative: snapped shut
REST = {}
SHUT = {"eyes": "closed"}
# slumped on the floor: the body sags onto its feet and spreads, the head sinks, the arms and ears hang,
# the jaws fall shut and the tail drops flat behind it
def slump(sy, sx, drop, f, head_d, ear, arm, tail_front, tail_back, bite=0):
    return {"all": dict(f=f), "upper": dict(sy=sy, sx=sx, d=drop),
            "head": dict(back=dict(d=head_d, f=head_d * 0.6, sy=min(1.25, 0.88 / sy))), **SHUT, **ears(ear), **arms(arm), **jaws(bite),
            "tail": dict(front=dict(turn=tail_front, y=tail_front / 12), back=tail_back)}

MOVES = {
    "Attack": dict(length=52, what="rears back with jaws wide, lunges and bites, hops back", poses=[
        (0, REST),
        (3, {"all": dict(f=-1), "upper": dict(sy=0.95), **ears(-10), "tail": dict(turn=-8)}),
        (6, {"all": dict(f=-3), "upper": dict(sy=0.9), **ears(-20), **arms(-15), "tail": dict(turn=-18)}),
        (10, {"all": dict(f=-4), "upper": dict(sy=1.05, d=-1), **jaws(1), **ears(-25), **arms(-25), "tail": dict(turn=-25)}),
        (15, {"all": dict(f=-5), "upper": dict(sy=1.07, d=-1), **jaws(2), **ears(-28), **arms(-30), "tail": dict(turn=-28)}),
        (18, {"all": dict(f=4, d=-4), "upper": dict(sy=1.03), **jaws(2), **ears(-15), **arms(20), "tail": dict(turn=5)}),
        (21, {"all": dict(f=12, d=-3), **jaws(1), **ears(-20), **arms(30), "tail": dict(turn=8)}),
        (23, {"all": dict(f=13), "upper": dict(sy=0.94), **jaws(-3), **ears(10), **arms(30), "tail": dict(turn=10)}),
        (29, {"all": dict(f=12), "upper": dict(sy=0.96), **jaws(-3), **ears(5), **arms(20), "tail": dict(turn=6)}),
        (33, {"all": dict(f=7, d=-3), **jaws(-1), **ears(-8), "tail": dict(turn=-10)}),
        (38, {"all": dict(f=2, d=-2), **ears(-5), "tail": dict(turn=-6)}),
        (42, {"upper": dict(sy=0.95), "tail": dict(turn=5)}),
        (46, REST)]),
    "Hit": dict(length=30, what="reels back with its eyes shut, ears flat and tail thrown out", poses=[
        (0, REST),
        (2, {"all": dict(f=-4, d=-1), "upper": dict(sy=0.94), "head": dict(f=-1), **SHUT, **ears(-25), **arms(-25), "tail": dict(turn=-20)}),
        (5, {"all": dict(f=-8), "upper": dict(sy=0.9), "head": dict(f=-2), **SHUT, **ears(-35), **arms(-40), "tail": dict(turn=-30)}),
        (9, {"all": dict(f=-6), "upper": dict(sy=0.95), "head": dict(f=-1), **SHUT, **ears(-20), **arms(-25), "tail": dict(turn=-15)}),
        (13, {"all": dict(f=-7), "upper": dict(sy=0.92), "head": dict(f=-2), **SHUT, **ears(-28), **arms(-32), "tail": dict(turn=-24)}),
        (18, {"all": dict(f=-4), "head": dict(f=-1), **SHUT, **ears(-14), **arms(-15), "tail": dict(turn=-10)}),
        (22, {"all": dict(f=-1), **ears(-6), "tail": dict(turn=-4)}),
        (26, REST)]),
    "Faint": dict(length=60, what="sways, its legs give way and it slumps to the floor in a heap, tail flat", poses=[
        (0, REST),
        (5, {"all": dict(f=-2), "upper": dict(sy=0.96), **SHUT, **ears(-12), **arms(-10), "tail": dict(turn=-8)}),
        (11, {"all": dict(f=1), "upper": dict(sy=0.98), **SHUT, **ears(-18), **arms(10), "tail": dict(turn=6)}),
        (17, {"all": dict(f=-3), "upper": dict(sy=0.93), **SHUT, **ears(-25), **arms(15), "tail": dict(turn=-12)}),
        (23, slump(0.86, 1.02, 1, -1, 1, -30, 25, -30, dict(sy=0.85, turn=-8))),
        (27, slump(0.76, 1.05, 2, 1, 3, -40, 35, -55, dict(sy=0.65, turn=-14), -1)),
        (31, slump(0.64, 1.1, 2, 3, 5, -50, 45, -85, dict(sy=0.45, turn=-18), -3)),
        (35, slump(0.71, 1.07, 2, 3, 4, -42, 40, -78, dict(sy=0.5, turn=-16), -3)),
        (39, slump(0.67, 1.09, 2, 3, 5, -50, 45, -85, dict(sy=0.45, turn=-18), -3))]),
}
