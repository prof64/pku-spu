SPRITE = "black2-white2/0073-tentacruel.spu"
# Tentacruel: a big jellyfish that floats, a mass of tentacles under the bell. It gathers its tentacles and
# lashes them at the foe, is knocked back with them flung forward, and drops to the floor in a limp heap.
GROUPS = {
    "bell": dict(front=["body2"], back=["body1"], pivot=dict(front=(7, -31), back=(-8, -44))),
    # the long tentacles that reach toward the foe, in two fans
    "lash-a": dict(front=["l1"], back=["asi10", "asi9"], pivot=dict(front=(0, -29), back=(-1, -39))),
    "lash-b": dict(front=["l2", "l3", "l4"], back=["asi8", "asi7"], pivot=dict(front=(1, -31), back=(-3, -38))),
    # the ones under the middle, and the ones hanging behind
    "mid": dict(front=["o1", "o2", "o3"], back=["asi4", "asi5", "asi6"], pivot=dict(front=(15, -33), back=(-12, -37))),
    "trail-a": dict(front=["r2", "r3"], back=["asi1", "asi2"], pivot=dict(front=(14, -34), back=(-20, -40))),
    "trail-b": dict(front=["r1"], back=["asi3"], pivot=dict(front=(10, -33), back=(-17, -39))),
    # the two thick blue feelers
    "fang-near": dict(front=["mouse"], back=["kuchi2"], pivot=dict(front=(2, -34), back=(1, -37))),
    "fang-far": dict(front=["body"], back=["kuchi1"], pivot=dict(front=(15, -38), back=(-16, -41))),
}
# the back view shows no eyes
SWAPS = {"eyes": dict(front=("body2-overlay", {"open": "body2-eyes-open", "closed": "body2-eyes-closed"}))}

def V(front, back): return dict(front=front, back=back)
# a hanging tentacle: a negative turn swings its tip toward the foe, a positive one away
def P(f=0, d=0, sy=1.0, sx=1.0, a=0, b=0, mid=0, trail=0, fang=0, la=1.0, eyes=None):
    """a, b: the two lashing fans (a number, or (front, back)); la: how far they stretch."""
    t = lambda v: V(dict(turn=v[0], sx=la), dict(turn=v[1], sx=la)) if isinstance(v, tuple) else dict(turn=v, sx=la)
    p = {"all": dict(f=f, d=d), "bell": dict(sy=sy, sx=sx), "lash-a": t(a), "lash-b": t(b), "mid": dict(turn=mid),
         "trail-a": dict(turn=trail), "trail-b": dict(turn=trail * 0.7), "fang-near": dict(turn=fang), "fang-far": dict(turn=fang * 0.6)}
    if eyes: p["eyes"] = eyes
    return p
REST = {}
SHUT = "closed"
# dropped to the floor: the bell sagging, every tentacle swung out flat (k: how far along), the feelers lying over
def heap(drop, sy, flat, k=1.0, sx=1.0, fang=90):
    t = lambda front, back: V(dict(turn=front * k, sy=flat), dict(turn=back * k, sy=flat))
    return {"all": V(dict(d=drop[0]), dict(d=drop[1])), "bell": dict(sy=sy, sx=sx), "eyes": SHUT,
            "lash-a": t(-30, -28), "lash-b": t(-3, -22), "mid": t(-38, -30), "trail-a": t(50, 55), "trail-b": t(78, -70),
            "fang-near": V(dict(turn=-fang, d=4 * k), dict(turn=-fang, d=-1 * k)),
            "fang-far": V(dict(turn=fang, d=5 * k), dict(turn=fang, d=3 * k))}

MOVES = {
    "Attack": dict(length=52, what="rises and gathers its tentacles, then darts in and lashes them out", poses=[
        (0, REST), (4, P(-2, -2, 0.96, a=12, b=8, la=0.95, mid=5)),
        (8, P(-5, -5, 0.90, 1.04, a=30, b=22, la=0.86, mid=12, trail=-10, fang=10)),
        (14, P(-6, -6, 0.86, 1.06, a=38, b=28, la=0.80, mid=16, trail=-14, fang=14)),
        (19, P(2, -4, 1.06, 0.97, a=5, b=2, mid=-5, trail=10)),
        (22, P(9, -3, 1.08, 0.96, a=(-12, -38), b=(-6, -24), la=1.12, mid=-18, trail=22, fang=-15)),
        (25, P(10, -3, 1.0, a=(-18, -48), b=(-10, -32), la=1.16, mid=-24, trail=28, fang=-20)),
        (31, P(9, -2, 0.96, 1.02, a=(-8, -32), b=(-4, -20), la=1.06, mid=-14, trail=16, fang=-10)),
        (36, P(5, -1, a=4, b=3, mid=-4, trail=6)), (41, P(2, -1, a=10, b=6, la=0.97, mid=4, trail=-5)), (46, REST)]),
    "Hit": dict(length=30, what="knocked back, bell squashed, eyes shut, tentacles flung forward", poses=[
        (0, REST), (2, P(-5, -1, 0.92, 1.04, a=-8, b=-5, la=1.05, mid=-12, trail=-16, fang=-10, eyes=SHUT)),
        (5, P(-8, -3, 0.86, 1.07, a=-14, b=-9, la=1.10, mid=-20, trail=-26, fang=-16, eyes=SHUT)),
        (9, P(-6, -2, 0.94, 1.02, a=-6, b=-4, la=1.04, mid=-10, trail=-12, fang=-8, eyes=SHUT)),
        (13, P(-7, -3, 0.90, 1.05, a=-10, b=-7, la=1.07, mid=-15, trail=-18, fang=-12, eyes=SHUT)),
        (18, P(-3, -1, a=-3, b=-2, mid=-5, trail=-6, fang=-4)), (23, REST)]),
    "Faint": dict(length=62, what="shudders, drops to the floor and lies in a heap of limp tentacles", poses=[
        (0, REST), (5, P(0, -2, 1.04, a=6, b=4, mid=4, trail=-6, eyes=SHUT)),
        (11, P(-2, 1, 0.95, 1.03, a=-5, b=-3, mid=-5, trail=6, eyes=SHUT)),
        (17, P(1, -1, 1.03, a=5, b=3, mid=3, trail=-5, eyes=SHUT)),
        (23, heap((7, 9), 1.06, 0.95, 0.3, 0.97, fang=20)), (27, heap((16, 19), 1.06, 0.88, 0.6, 0.97, fang=50)),
        (31, heap((24, 28), 0.82, 0.78, 0.95, 1.08)), (35, heap((26, 30), 0.72, 0.68, 1.05, 1.12)),
        (41, heap((26, 30), 0.78, 0.75, 1.0, 1.09))]),
}
