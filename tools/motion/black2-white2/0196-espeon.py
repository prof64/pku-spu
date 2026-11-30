SPRITE = "black2-white2/0196-espeon.spu"
# Espeon: a slender psychic cat with big ears and a forked tail, one forepaw already raised.
# It crouches and pounces, raking the foe with that forepaw; flinches back with its ears pinned;
# and when it faints its legs fold, it sinks flat on its belly with its chin down and its tail fallen.
GROUPS = {
    # the body and everything it carries (head, tail, the raised forepaw)
    "upper": dict(front=["body"], back=["body"], pivot=dict(front=(3, -1), back=(-2, -1))),
    "head": dict(front=["head", "fur-l", "fur-r"], back=["head", "fur-l", "fur-r"],
                 pivot=dict(front=(-5, -21), back=(5, -20)), parent="upper"),
    "ear-l": dict(front=["ear-l"], back=["ear-l"], pivot=dict(front=(-13, -32), back=(5, -29)), parent="head"),
    "ear-r": dict(front=["ear-r"], back=["ear-r"], pivot=dict(front=(-4, -29), back=(10, -30)), parent="head"),
    "tail": dict(front=["tail-4"], back=["tail-c"], pivot=dict(front=(11, -22), back=(-10, -19)), parent="upper"),
    "tail-mid": dict(front=["tail-3"], back=["tail-b"], pivot=dict(front=(16, -30), back=(-16, -24)), parent="tail"),
    "tail-tip": dict(front=["tail-1", "tail-2"], back=["tail-a"], pivot=dict(front=(15, -42), back=(-16, -36)), parent="tail-mid"),
    # the near forepaw, raised in both views: it swings from the shoulder
    "paw": dict(front=["leg-fl"], back=["leg-fr"], pivot=dict(front=(-9, -15), back=(8, -14)), parent="upper"),
    # the legs on the floor stay planted and shorten as the body sinks
    "fore": dict(front=["leg-fr"], back=["leg-fl", "foot-fl"], pivot=dict(front=(-3, -1), back=(6, -4))),
    "hind": dict(front=["leg-b"], back=["leg-br", "leg-bl", "foot-b"], pivot=dict(front=(11, -4), back=(-6, -1))),
}
# the back view shows no face
SWAPS = {"eyes": dict(front=("head-overlay", {"open": "head-eyes-open", "closed": "head-eyes-closed"}))}

def sink(d, **more):
    """The body lowered d pixels on bending legs."""
    f = lambda L: round(max(0.15, 1 - d / L), 2)
    return {"upper": dict(d=d, **more),
            "fore": dict(front=dict(sy=f(11)), back=dict(sy=f(8))),
            "hind": dict(front=dict(sy=f(11)), back=dict(sy=f(15)))}
def head(f=0, d=0): return {"head": dict(f=f, d=d)}
def ears(a, b=None): return {"ear-l": dict(turn=a), "ear-r": dict(turn=a if b is None else b)}
def tail(a, b=0, c=0): return {"tail": dict(turn=a), "tail-mid": dict(turn=b), "tail-tip": dict(turn=c)}
def paw(a, **more): return {"paw": dict(turn=a, **more)}
REST = {}
SHUT = {"eyes": "closed"}
def flat(drop, chin, droop, ear=-40, reach=-55):
    """Down on its belly: legs folded under, forepaw out in front, chin on the floor, tail fallen.
    Seen from behind the tail falls the other way round its base, so its tip lifts instead of dropping."""
    return {**sink(drop), **head(2, chin), **SHUT, **paw(reach, sy=0.8),
            "ear-l": dict(turn=ear), "ear-r": dict(front=dict(turn=ear + 10), back=dict(turn=ear - 22)),
            "tail": dict(front=dict(turn=droop), back=dict(turn=droop + 5)),
            "tail-mid": dict(front=dict(turn=-25), back=dict(turn=12)),
            "tail-tip": dict(front=dict(turn=-20), back=dict(turn=14))}

MOVES = {
    "Attack": dict(length=52, what="crouches, pounces and rakes the foe with its forepaw, springs back", poses=[
        (0, REST),
        (4, {**sink(2), "all": dict(f=-1), **head(0, 1), **ears(-10), **tail(-6), **paw(10)}),
        (8, {**sink(4), "all": dict(f=-3), **head(-1, 2), **ears(-20), **tail(-10, -6), **paw(18)}),
        (15, {**sink(5), "all": dict(f=-4), **head(-1, 3), **ears(-26), **tail(-14, -8, -6), **paw(22)}),
        (19, {"all": dict(f=4, d=-5), "upper": dict(sx=1.04), **head(1, 0), **ears(-30), **tail(-22, -12, -8), **paw(-45)}),
        (22, {"all": dict(f=10, d=-7), "upper": dict(sx=1.05), **head(1, 0), **ears(-30), **tail(-26, -14, -10), **paw(-62)}),
        (25, {"all": dict(f=13, d=-2), **head(2, 1), **ears(-12), **tail(-12, 4, 4), **paw(-15)}),
        (28, {**sink(3), "all": dict(f=13), **head(2, 2), **ears(4), **tail(2, 6, 4), **paw(12)}),
        (34, {**sink(1), "all": dict(f=12), **head(1, 1), **ears(0), **tail(0, 3), **paw(6)}),
        (40, {"all": dict(f=6, d=-3), **ears(-8), **tail(-5), **paw(-10)}),
        (44, {**sink(1), "all": dict(f=2), **ears(-4), **paw(4)}),
        (48, REST)]),
    "Hit": dict(length=30, what="knocked back with its eyes shut and ears pinned, then steadies", poses=[
        (0, REST),
        (2, {"all": dict(f=-5, d=-1), "upper": dict(sx=0.95), **head(-3, -2), **SHUT, **ears(-35), **tail(-20, -10), **paw(25)}),
        (5, {**sink(2), "all": dict(f=-8), **head(-2, 0), **SHUT, **ears(-40), **tail(-28, -14, -8), **paw(30)}),
        (9, {**sink(1), "all": dict(f=-6), **head(-1, 0), **SHUT, **ears(-30), **tail(-15, -6), **paw(20)}),
        (13, {**sink(2), "all": dict(f=-7), **head(-1, 1), **SHUT, **ears(-35), **tail(-20, -8), **paw(24)}),
        (18, {"all": dict(f=-4), **SHUT, **ears(-18), **tail(-8), **paw(12)}),
        (23, {"all": dict(f=-1), **ears(-6), **tail(-3), **paw(4)}),
        (27, REST)]),
    "Faint": dict(length=60, what="sways, its legs fold and it sinks flat on its belly, chin down, tail fallen", poses=[
        (0, REST),
        (5, {"all": dict(f=-2), **head(0, 1), **SHUT, **ears(-12), **tail(-8), **paw(10)}),
        (11, {**sink(1), "all": dict(f=1), **head(1, 2), **SHUT, **ears(-20), **tail(-12, -8), **paw(0)}),
        (17, {**sink(3), "all": dict(f=-1), **head(0, 3), **SHUT, **ears(-28), **tail(-20, -14, -8), **paw(-10)}),
        (22, {**sink(5), **head(1, 5), **SHUT, **ears(-34), **tail(-40, -20, -10), **paw(-25)}),
        (26, flat(7, 5, -65, ear=-40, reach=-40)),
        (30, flat(9, 7, -90, ear=-48)),
        (34, flat(8, 6, -86, ear=-44)),
        (38, flat(9, 7, -90, ear=-48))]),
}
