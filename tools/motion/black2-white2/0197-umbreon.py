SPRITE = "black2-white2/0197-umbreon.spu"
# Umbreon: a lean, dark fox-cat with long ears, a pointed tail and glowing rings.
# It crouches low with its ears pinned and lunges head first (a bite or a feint attack); jerks back
# with its eyes shut when struck; and when it faints its legs give way and it lies flat, chin down.
GROUPS = {
    # the body and everything it carries (head, tail); seen from behind it is two halves
    "upper": dict(front=["body"], back=["body-a", "body-b"], pivot=dict(front=(-1, -1), back=(1, -1))),
    "head": dict(front=["head"], back=["head"], pivot=dict(front=(-9, -26), back=(11, -26)), parent="upper"),
    "ear-l": dict(front=["ear-l"], back=["ear-l"], pivot=dict(front=(-13, -39), back=(10, -36)), parent="head"),
    "ear-r": dict(front=["ear-r"], back=["ear-r"], pivot=dict(front=(-8, -36), back=(16, -35)), parent="head"),
    "tail": dict(front=["tail"], back=["tail"], pivot=dict(front=(8, -25), back=(-9, -22)), parent="upper"),
    # the legs stay on the floor and shorten as the body sinks; seen from behind all four are one drawing
    "fore": dict(front=["foot-f"], back=["foot"], pivot=dict(front=(-10, -1), back=(1, -1))),
    "hind": dict(front=["foot-b"], back=[], pivot=dict(front=(8, -3), back=(1, -1))),
}
# the back view shows no face
SWAPS = {"eyes": dict(front=("head-overlay", {"open": "head-eyes-open", "closed": "head-eyes-closed"}))}

def sink(d, **more):
    """The body lowered d pixels on bending legs (seen from behind its rear hangs lower, so it sinks less)."""
    b = round(d * 0.7)
    f = lambda d, L: round(max(0.15, 1 - d / L), 2)
    return {"upper": dict(front=dict(d=d, **more), back=dict(d=b, **more)),
            "fore": dict(front=dict(sy=f(d, 11)), back=dict(sy=f(b, 13))), "hind": dict(front=dict(sy=f(d, 10)))}
def head(f=0, d=0): return {"head": dict(f=f, d=d)}
def ears(a, b=None): return {"ear-l": dict(turn=a), "ear-r": dict(turn=a if b is None else b)}
def tail(a, **more): return {"tail": dict(turn=a, **more)}
REST = {}
SHUT = {"eyes": "closed"}
def flat(drop, chin, droop, ear=-40):
    """Down on its belly: legs folded under, chin on the floor, ears and tail fallen.
    The near ear seen from behind stands straight up at rest, so it has further to fall."""
    return {**sink(drop), **head(2, chin), **SHUT, "ear-l": dict(front=dict(turn=ear + 12), back=dict(turn=ear - 6)),
            "ear-r": dict(front=dict(turn=ear + 6), back=dict(turn=ear - 24)), **tail(droop)}

MOVES = {
    "Attack": dict(length=50, what="crouches with its ears pinned, lunges head first at the foe, hops back", poses=[
        (0, REST),
        (4, {**sink(2), "all": dict(f=-2), **head(-1, 1), **ears(-12), **tail(10)}),
        (8, {**sink(4), "all": dict(f=-4), **head(-2, 2), **ears(-24), **tail(18)}),
        (15, {**sink(5), "all": dict(f=-5), **head(-2, 3), **ears(-30), **tail(22)}),
        (18, {"all": dict(f=3, d=-3), "upper": dict(sx=1.05), **head(2, 1), **ears(-34), **tail(-6)}),
        (21, {"all": dict(f=10, d=-3), "upper": dict(sx=1.07), **head(4, 1), **ears(-38), **tail(-20)}),
        (24, {**sink(2, sx=1.04), "all": dict(f=14), **head(5, 2), **ears(-30), **tail(-24)}),
        (30, {**sink(2), "all": dict(f=13), **head(3, 2), **ears(-20), **tail(-14)}),
        (35, {"all": dict(f=7, d=-4), **head(1, 0), **ears(-6), **tail(4)}),
        (40, {**sink(2), "all": dict(f=2), **ears(-4), **tail(2)}),
        (45, REST)]),
    "Hit": dict(length=28, what="jerks back with its eyes shut and ears pinned, then steadies", poses=[
        (0, REST),
        (2, {"all": dict(f=-5, d=-1), "upper": dict(sx=0.95), **head(-3, -2), **SHUT, **ears(-30), **tail(18)}),
        (5, {**sink(2), "all": dict(f=-8), **head(-2, -1), **SHUT, **ears(-38), **tail(26)}),
        (8, {**sink(1), "all": dict(f=-6), **head(-1, 0), **SHUT, **ears(-26), **tail(14)}),
        (12, {**sink(2), "all": dict(f=-7), **head(-2, 0), **SHUT, **ears(-32), **tail(20)}),
        (17, {"all": dict(f=-3), **SHUT, **ears(-14), **tail(8)}),
        (22, {"all": dict(f=-1), **ears(-5), **tail(3)}),
        (25, REST)]),
    "Faint": dict(length=58, what="sways, its legs give way, and it sinks flat on its belly, chin down, ears and tail fallen", poses=[
        (0, REST),
        (5, {"all": dict(f=-2), **head(0, 1), **SHUT, **ears(-12), **tail(-8)}),
        (11, {**sink(1), "all": dict(f=1), **head(1, 2), **SHUT, **ears(-20), **tail(-14)}),
        (17, {**sink(3), "all": dict(f=-1), **head(0, 4), **SHUT, **ears(-28), **tail(-24)}),
        (22, {**sink(6), **head(1, 6), **SHUT, **ears(-36), **tail(-40)}),
        (26, flat(8, 7, -60, ear=-44)),
        (30, flat(10, 9, -75, ear=-54)),
        (34, flat(9, 8, -70, ear=-48)),
        (38, flat(10, 9, -75, ear=-54))]),
}
