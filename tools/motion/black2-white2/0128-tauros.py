SPRITE = "black2-white2/0128-tauros.spu"
# Tauros: a bull. It paws the ground, drops its horns and charges; flinches back with its head thrown up;
# and its legs give way so it drops onto its belly, chin on the floor, tails limp.
GROUPS = {
    # mane and skull slide as one about the shoulder; the skull nods a little further on its own
    "head": dict(front=["kubi", "atama"], back=["fur", "head"], pivot=dict(front=(0, -30), back=(12, -32))),
    "skull": dict(front=["atama"], back=["head"], pivot=dict(front=(-10, -29), back=(19, -32)), parent="head"),
    # the lifted foreleg (it paws), the standing foreleg, both hind legs: each about its top
    "paw": dict(front=["asi", "asi03"], back=["foot-fr"], pivot=dict(front=(-11, -17), back=(12, -27))),
    "fore": dict(front=["asi02-a", "asi02-b"], back=["leg-fl", "foot-fl"], pivot=dict(front=(4, -22), back=(5, -20))),
    "hind": dict(front=["usiroasi-a", "usiroasi-b"], back=["leg-b", "foot-b"], pivot=dict(front=(18, -38), back=(-12, -30))),
    # three tails, each about its root on the rump
    "tail-hi": dict(front=["o01"], back=["tail-a"], pivot=dict(front=(27, -38), back=(-17, -31))),
    "tail-mid": dict(front=["o03"], back=["tail-c"], pivot=dict(front=(24, -37), back=(-18, -31))),
    "tail-lo": dict(front=["o02"], back=["tail-b"], pivot=dict(front=(24, -40), back=(-18, -30))),
}
SWAPS = {"eyes": dict(front=("atama-overlay", {"open": "atama-eyes-open", "closed": "atama-eyes-closed"}))}

REST = {}
SHUT = {"eyes": "closed"}
def tails(a, b=None, c=None):
    b = a if b is None else b; c = a if c is None else c
    return {"tail-hi": dict(turn=a), "tail-mid": dict(turn=b), "tail-lo": dict(turn=c)}
def head(f=0, d=0, nod=0):
    # seen from behind the mane is the bull's shoulder line: when the head goes UP only the horns rise there
    up = min(d, 0)
    return {"head": dict(front=dict(f=f, d=d), back=dict(f=f, d=d - up)), "skull": dict(front=dict(d=nod), back=dict(d=nod + up))}

# belly on the floor: the whole bull drops and every leg folds short under it, by k from 0 to 1
DROP = 12
def fold(k, lift=0):
    s = lambda front, back: dict(front=dict(sy=1 - (1 - front) * k), back=dict(sy=1 - (1 - back) * k))
    return {"all": dict(d=DROP * k + lift), "hind": s(0.60, 0.59), "fore": s(0.43, 0.30), "paw": s(0.50, 0.45)}
# tails fallen behind it on the floor, by k from 0 to 1 (each view its own way round)
def limp(k):
    return {"tail-hi": dict(front=dict(rot=125 * k), back=dict(rot=-100 * k)),
            "tail-mid": dict(front=dict(rot=195 * k), back=dict(rot=-10 * k)),
            "tail-lo": dict(front=dict(rot=20 * k), back=dict(rot=40 * k))}

MOVES = {
    "Attack": dict(length=54, what="paws the ground with its horns lowered, charges, tosses its head, trots back", poses=[
        (0, REST),
        (3, {"all": dict(f=-2, sy=0.97), **head(1, 2), "paw": dict(turn=-20), **tails(-10)}),
        (6, {"all": dict(f=-4, sy=0.95), **head(1, 4), "paw": dict(turn=22), **tails(-20)}),
        (10, {"all": dict(f=-5, sy=0.94), **head(2, 5, 1), "paw": dict(turn=-22), **tails(-28)}),
        (14, {"all": dict(f=-6, sy=0.92), **head(2, 5, 2), "paw": dict(turn=22), **tails(-32)}),
        (18, {"all": dict(f=3, d=-2, sx=1.03), **head(3, 4, 2), "paw": dict(turn=-25), "fore": dict(turn=-12), **tails(20)}),
        (21, {"all": dict(f=11, d=-3, sx=1.04), **head(4, 3, 1), "paw": dict(turn=-30), "fore": dict(turn=-16), **tails(35)}),
        (24, {"all": dict(f=13, sy=0.95), **head(4, 1), **tails(40)}),
        (27, {"all": dict(f=13), **head(3, -4, -2), "paw": dict(turn=15), **tails(25)}),
        (32, {"all": dict(f=12), **head(2, -3, -1), **tails(10)}),
        (36, {"all": dict(f=7, d=-2), **head(0, -1), "paw": dict(turn=-12), **tails(-12)}),
        (41, {"all": dict(f=3, sy=0.97), "paw": dict(turn=10), **tails(-6)}),
        (46, REST)]),
    "Hit": dict(length=30, what="knocked back, head thrown up and eyes shut, then steadies", poses=[
        (0, REST),
        (2, {"all": dict(f=-4, sx=0.96), **head(-2, -2), **SHUT, **tails(25)}),
        (5, {"all": dict(f=-8, d=-1, sx=0.94), **head(-4, -4, -1), "paw": dict(f=-2, d=-3), **SHUT, **tails(40)}),
        (9, {"all": dict(f=-7, sy=0.96), **head(-3, -2), "paw": dict(d=-1), **SHUT, **tails(22)}),
        (13, {"all": dict(f=-7), **head(-4, -3, -1), "paw": dict(f=-2, d=-2), **SHUT, **tails(30)}),
        (17, {"all": dict(f=-5), **head(-2, -1), **SHUT, **tails(12)}),
        (21, {"all": dict(f=-2), **head(0, 1), **tails(-6)}),
        (25, REST)]),
    "Faint": dict(length=60, what="sways, its legs give way, drops onto its belly with its chin on the floor, tails fall limp", poses=[
        (0, REST),
        (4, {"all": dict(f=-2), **head(0, 2), **SHUT, **tails(-8)}),
        (10, {"all": dict(f=1), **head(0, 4, 1), **SHUT, **tails(6)}),
        (16, {**fold(0.2), "all": dict(f=-2, d=DROP * 0.2), **head(0, 5, 1), **SHUT, **tails(-10)}),
        (21, {**fold(0.45), **head(1, 5, 2), **SHUT, **tails(8)}),
        (24, {**fold(0.75), **head(1, 3, 1), **SHUT, **tails(12)}),
        (27, {**fold(1.0, 1), "all": dict(d=DROP + 1, sy=0.96), **head(1, 3, 5), **SHUT, **limp(0.15)}),
        (30, {**fold(1.0, -2), **head(1, 1, 3), **SHUT, **limp(0.45)}),
        (34, {**fold(1.0), **head(1, 2, 5), **SHUT, **limp(0.8)}),
        (39, {**fold(1.0), **head(1, 2, 4), **SHUT, **limp(1.0)}),
        (45, {**fold(1.0), **head(1, 2, 5), **SHUT, **limp(1.0)})]),
}
