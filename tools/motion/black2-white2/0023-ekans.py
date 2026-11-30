SPRITE = "black2-white2/0023-ekans.spu"
# Ekans: a coiled snake, head up on its neck, rattle tail raised behind. It strikes with a bite,
# flinches its head back when struck, and goes limp: neck and tail drop flat and the head lies on the floor.
GROUPS = {
    # the raised neck with the head on it: turns about where it leaves the coil
    "neck": dict(front=["karada", "atama", "ago"], back=["body-a", "head", "jaw"], pivot=dict(front=(-4, -3), back=(15, -5))),
    # the head rides the top of the neck; it is turned back the other way so its pixels stay whole
    "head": dict(front=["atama", "ago"], back=["head", "jaw"], pivot=dict(front=(6, -28), back=(4, -33)), parent="neck"),
    "jaw": dict(front=["ago"], back=["jaw"], pivot=dict(front=(8, -27), back=(6, -34)), parent="head"),
    "tail": dict(front=["karada4", "o"], back=["body-c", "body-d", "tail"], pivot=dict(front=(20, -5), back=(-17, -5))),
    "tip": dict(front=["o"], back=["body-d", "tail"], pivot=dict(front=(19, -22), back=(-15, -19)), parent="tail"),
}
SWAPS = {"eyes": dict(front=("atama-overlay", {"open": "atama-eyes-open", "closed": "atama-eyes-closed"}),
                      back=("head-overlay", {"open": "head-eyes-open", "closed": "head-eyes-closed"}))}

def neck(a, sy=1.0, **head):
    """The neck leaning a degrees toward the foe, the head kept level on top of it."""
    return {"neck": dict(turn=a, sy=sy), "head": dict(turn=-a, **head)}
def tail(a, b=0, back_sy=1.0): return {"tail": dict(front=dict(turn=a), back=dict(turn=a, sy=back_sy)), "tip": dict(turn=b)}
SHUT = {"eyes": "closed", "jaw": dict(turn=-18)}
BITE, GAPE = {"jaw": dict(turn=-18)}, {"jaw": dict(turn=22)}
REST = {}
# limp on the floor: neck and tail each a quarter turn down, the head level at the end of the neck
def flat(lift=0, a=-90, b=0):
    return {"all": dict(front=dict(f=-3), back=dict(f=-8)), "neck": dict(front=dict(turn=90, sy=0.8), back=dict(turn=90, sy=0.55)),
            "head": dict(front=dict(turn=-90, d=lift + 3), back=dict(turn=-90, d=lift + 4)), "tail": dict(front=dict(turn=a, sy=0.9), back=dict(turn=a, sy=0.7)), "tip": dict(turn=b), **SHUT}

MOVES = {
    "Attack": dict(length=52, what="draws its head back, strikes forward with a bite, recoils to rest", poses=[
        (0, REST),
        (3, {**neck(-7), **BITE, **tail(-2, -4)}),
        (7, {"all": dict(f=-2), **neck(-15, 0.95), **BITE, **tail(-4, -8)}),
        (13, {"all": dict(f=-3), **neck(-19, 0.93), **BITE, **tail(-5, -10)}),
        (19, {"all": dict(front=dict(f=4), back=dict(f=3)), **neck(8, 1.05), **GAPE, **tail(-8, -12)}),
        (21, {"all": dict(front=dict(f=9), back=dict(f=6)), **neck(21, 1.08, f=2), **GAPE, **tail(-16, -26)}),
        (25, {"all": dict(front=dict(f=10), back=dict(f=7)), **neck(19, 1.06, f=2), **BITE, **tail(-12, -18)}),
        (31, {"all": dict(front=dict(f=9), back=dict(f=6)), **neck(17, 1.04, f=1), **BITE, **tail(-8, -8)}),
        (35, {"all": dict(f=4), **neck(8), **tail(-4, -4)}),
        (40, {"all": dict(f=1), **neck(-5), **tail(2, 4)}),
        (45, REST)]),
    "Hit": dict(length=30, what="head thrown back with its eyes shut, tail flicking, then steadies", poses=[
        (0, REST),
        (2, {"all": dict(f=-4), **neck(-13), **SHUT, **tail(-7, -14)}),
        (5, {"all": dict(f=-6), **neck(-20, 0.94), **SHUT, **tail(-12, -24)}),
        (9, {"all": dict(f=-5), **neck(-15, 0.97), **SHUT, **tail(-8, -12)}),
        (13, {"all": dict(f=-6), **neck(-18, 0.95), **SHUT, **tail(-10, -18)}),
        (17, {"all": dict(f=-3), **neck(-9), **SHUT, **tail(-5, -8)}),
        (21, {"all": dict(f=-1), **neck(-3), **tail(-2, -2)}),
        (25, REST)]),
    "Faint": dict(length=60, what="sways, goes limp, neck and tail drop flat and it lies still", poses=[
        (0, REST),
        (5, {**neck(-8), **SHUT, **tail(-3, -6)}),
        (11, {**neck(6), **SHUT, **tail(-6, -10)}),
        (17, {**neck(-11, 0.95), **SHUT, **tail(-10, -18)}),
        (23, {**neck(4, 0.9), **SHUT, **tail(-20, -30)}),
        (27, {"all": dict(front=dict(f=-1), back=dict(f=-3)), "neck": dict(front=dict(turn=30, sy=0.9), back=dict(turn=30, sy=0.8)), "head": dict(turn=-30), **SHUT, **tail(-35, -25, 0.9)}),
        (30, {"all": dict(front=dict(f=-2), back=dict(f=-6)), "neck": dict(front=dict(turn=60, sy=0.85), back=dict(turn=60, sy=0.65)), "head": dict(turn=-60), **SHUT, **tail(-60, -15, 0.8)}),
        (33, flat()),
        (36, flat(lift=-2, a=-82, b=-8)),
        (40, flat())]),
}
