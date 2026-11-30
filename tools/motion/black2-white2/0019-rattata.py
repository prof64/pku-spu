SPRITE = "black2-white2/0019-rattata.spu"
# Rattata: a small rat on all fours. It attacks with a quick pounce, flinches back when struck, and
# faints by dropping flat on its belly with its tail limp.
GROUPS = {
    # everything above the paws: squashes as one, about the paws
    "upper": dict(front=["body", "hip", "head", "noze", "hige-l", "hige-r", "mimi-l", "mimi-r", "tail"],
                  back=["body", "head", "mimi-l", "mimi-r", "hige", "tail"],
                  pivot=dict(front=(0, -2), back=(0, -3))),
    "head": dict(front=["head", "noze", "hige-l", "hige-r", "mimi-l", "mimi-r"], back=["head", "mimi-l", "mimi-r", "hige"],
                 pivot=dict(front=(0, -13), back=(4, -16)), parent="upper"),
    "ear-near": dict(front=["mimi-r"], back=["mimi-r"], pivot=dict(front=(0, -19), back=(11, -21)), parent="head"),
    "ear-far": dict(front=["mimi-l"], back=["mimi-l"], pivot=dict(front=(-9, -21), back=(0, -21)), parent="head"),
    "tail": dict(front=["tail"], back=["tail"], pivot=dict(front=(12, -19), back=(-11, -18)), parent="upper"),
    # the paws nearer the foe and the ones behind, so they can splay when it drops
    "paws-fore": dict(front=["foot-l"], back=["foot-r", "foot-l"], pivot=dict(front=(-8, 0), back=(6, -5))),
    "paws-hind": dict(front=["foot-r"], back=["b-foot-r1", "b-foot-r", "b-foot-l"], pivot=dict(front=(2, 0), back=(-10, -2))),
}
# the back view shows no face, so only the front shuts its eyes
SWAPS = {"eyes": dict(front=("head-overlay", {"open": "head-eyes-open", "closed": "head-eyes-closed"}))}

def ears(a): return {"ear-near": dict(turn=a), "ear-far": dict(turn=a)}
REST = {}
SHUT = {"eyes": "closed"}

# belly on the floor: the body flattens, the head (kept nearly whole) slides forward and down, the paws splay
def flop(sy, drop, head_f, head_d, ear, tail, splay):
    return {"upper": dict(sy=sy, d=drop), "head": dict(f=head_f, d=head_d, sy=0.9 / sy if sy < 0.9 else 1.0), **SHUT, **ears(ear),
            "tail": dict(turn=tail, sy=1 / sy), "paws-fore": dict(f=splay), "paws-hind": dict(f=-splay * 0.75)}

MOVES = {
    "Attack": dict(length=48, what="crouches back, pounces at the foe, hops back", poses=[
        (0, REST),
        (3, {"all": dict(f=-1), "upper": dict(sy=0.92), **ears(-12), "tail": dict(turn=-10)}),
        (6, {"all": dict(f=-3), "upper": dict(sy=0.84), "head": dict(d=1), **ears(-25), "tail": dict(turn=-22)}),
        (13, {"all": dict(f=-4), "upper": dict(sy=0.8), "head": dict(d=1), **ears(-30), "tail": dict(turn=-28)}),
        (17, {"all": dict(f=4, d=-5), "upper": dict(sy=1.06), "head": dict(f=1), **ears(-20), "tail": dict(turn=20)}),
        (20, {"all": dict(f=12, d=-6), "upper": dict(sy=1.04), "head": dict(f=2), **ears(-30), "tail": dict(turn=32)}),
        (23, {"all": dict(f=13, d=-2), "head": dict(f=3, d=1), **ears(-15), "tail": dict(turn=25)}),
        (28, {"all": dict(f=12), "upper": dict(sy=0.88), "head": dict(f=1), **ears(10), "tail": dict(turn=8)}),
        (32, {"all": dict(f=6, d=-4), **ears(-10), "tail": dict(turn=-12)}),
        (36, {"all": dict(f=1, d=-2), **ears(-6), "tail": dict(turn=-8)}),
        (39, {"upper": dict(sy=0.92), "tail": dict(turn=6)}),
        (43, REST)]),
    "Hit": dict(length=28, what="knocked back with its eyes shut, ears and tail thrown back", poses=[
        (0, REST),
        (2, {"all": dict(f=-4, d=-1), "upper": dict(sy=0.92), "head": dict(f=-2, d=-1), **SHUT, **ears(-30), "tail": dict(turn=-25)}),
        (5, {"all": dict(f=-7), "upper": dict(sy=0.88), "head": dict(f=-3, d=-1), **SHUT, **ears(-40), "tail": dict(turn=-35)}),
        (9, {"all": dict(f=-5), "upper": dict(sy=0.94), "head": dict(f=-2), **SHUT, **ears(-25), "tail": dict(turn=-20)}),
        (13, {"all": dict(f=-6), "upper": dict(sy=0.9), "head": dict(f=-2, d=-1), **SHUT, **ears(-32), "tail": dict(turn=-28)}),
        (17, {"all": dict(f=-3), "head": dict(f=-1), **SHUT, **ears(-15), "tail": dict(turn=-12)}),
        (21, {"all": dict(f=-1), **ears(-6), "tail": dict(turn=-5)}),
        (24, REST)]),
    "Faint": dict(length=58, what="wobbles, its legs give way and it drops flat on its belly, tail limp", poses=[
        (0, REST),
        (5, {"all": dict(f=-2), "upper": dict(sy=0.95), "head": dict(d=1), **SHUT, **ears(-15), "tail": dict(turn=-10)}),
        (11, {"all": dict(f=1), "head": dict(f=1, d=2), **SHUT, **ears(-22), "tail": dict(turn=8)}),
        (17, {"all": dict(f=-2), "upper": dict(sy=0.92), "head": dict(d=2), **SHUT, **ears(-30), "tail": dict(turn=-18)}),
        (23, flop(0.84, 1, 1, 2, -30, -40, 1)),
        (27, flop(0.74, 2, 3, 3, -34, -65, 3)),
        (31, flop(0.62, 3, 4, 4, -38, -90, 4)),
        (35, flop(0.7, 2, 4, 3, -30, -82, 4)),
        (39, flop(0.66, 3, 4, 4, -36, -90, 4))]),
}
