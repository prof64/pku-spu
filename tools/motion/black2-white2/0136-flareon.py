SPRITE = "black2-white2/0136-flareon.spu"
# Flareon: a stocky, fluffy fox-dog on four short legs with a big mane and a big plume of a tail.
# It rears back and pounces, coming down head first; flinches back with its head thrown up;
# and when it faints its legs give way and it sinks into its own fur, chin on the floor, tail fallen.
PIVOT = dict(front=(8, -1), back=(-4, -1))
GROUPS = {
    # everything the legs carry: body, mane, head, ears, tail
    "upper": dict(front=["hip1", "neck", "head", "mimi", "mimi-l", "tail2"],
                  back=["karada", "ke", "atama", "atama-ke", "mimi-r", "mimi-l", "o"],
                  pivot=dict(front=(8, -2), back=(-4, -2))),
    "head": dict(front=["head", "mimi", "mimi-l"], back=["atama", "atama-ke", "mimi-r", "mimi-l"],
                 pivot=dict(front=(-1, -24), back=(5, -24)), parent="upper"),
    "ear-a": dict(front=["mimi"], back=["mimi-l"], pivot=dict(front=(3, -29), back=(1, -34)), parent="head"),
    "ear-b": dict(front=["mimi-l"], back=["mimi-r"], pivot=dict(front=(-4, -32), back=(10, -32)), parent="head"),
    "mane": dict(front=["neck"], back=["ke"], pivot=dict(front=(2, -10), back=(3, -10)), parent="upper"),
    "tail": dict(front=["tail2"], back=["o"], pivot=dict(front=(14, -16), back=(-10, -16)), parent="upper"),
    # the legs stay on the floor and shorten as the body sinks
    "flegs": dict(front=["foot1", "foot2"], back=["maeasi-r", "maeasi-l"], pivot=dict(front=(2, -1), back=(4, -2))),
    "hlegs": dict(front=["foot-r", "foot-r2", "foot31"], back=["asi-r", "asi-r2", "asi-l", "asi-l2"],
                  pivot=dict(front=(17, -3), back=(-9, -1))),
}
# the back view shows no face
SWAPS = {"eyes": dict(front=("head-overlay", {"open": "head-eyes-open", "closed": "head-eyes-closed"}))}

def sink(d, **more):
    """The body lowered d pixels on bending legs."""
    f = lambda L: round(max(0.4, 1 - d / L), 2)
    return {"upper": dict(d=d, **more),
            "flegs": dict(front=dict(sy=f(16)), back=dict(sy=f(12))),
            "hlegs": dict(front=dict(sy=f(18)), back=dict(sy=f(14)))}
def head(f=0, d=0): return {"head": dict(f=f, d=d)}
def ears(a): return {"ear-a": dict(turn=a), "ear-b": dict(turn=a)}
def tail(a, s=1.0): return {"tail": dict(turn=a, sx=s, sy=s)}
REST = {}
SHUT = {"eyes": "closed"}
def flat(drop, chin, splay, droop, sy=1.0, ear=-40):
    """Down on its belly: sunk into its fur, feet pushed out fore and aft, chin `chin` pixels lower, tail fallen."""
    # seen from behind the mane hides a head that drops far, so it drops less there
    return {"upper": dict(d=drop), "mane": dict(sy=sy), "head": dict(front=dict(f=3, d=chin), back=dict(f=2, d=round(chin * 0.7))),
            **SHUT, **ears(ear), "tail": dict(front=dict(turn=droop, sy=0.86, d=-4), back=dict(turn=droop, sy=0.86, d=-6)),
            "flegs": dict(front=dict(sy=0.45, f=splay), back=dict(sy=0.5, f=splay)),
            "hlegs": dict(front=dict(sy=0.45, f=-splay), back=dict(sy=0.5, f=-splay))}

MOVES = {
    "Attack": dict(length=50, what="rears back, springs up and comes down on the foe head first, hops back", poses=[
        (0, REST),
        (3, {**sink(2), "all": dict(f=-2), **head(-1, -1), **tail(6)}),
        (6, {**sink(4), "all": dict(f=-4), **head(-2, -2), **ears(-14), **tail(12)}),
        (14, {**sink(5), "all": dict(f=-5), **head(-3, -3), **ears(-20), **tail(16, 1.05)}),
        (17, {"all": dict(f=2, d=-7), **head(1, -2), **ears(-10), **tail(-10)}),
        (20, {"all": dict(f=9, d=-9), **head(3, 1), **ears(-24), **tail(-22)}),
        (23, {"all": dict(f=14, d=-3), **head(4, 4), **ears(-32), **tail(-28)}),
        (26, {**sink(4), "all": dict(f=14), **head(3, 5), **ears(-14), **tail(-12)}),
        (31, {**sink(2), "all": dict(f=13), **head(1, 2), **tail(4)}),
        (35, {"all": dict(f=7, d=-4), **ears(10), **tail(10)}),
        (40, {**sink(2), "all": dict(f=1), **tail(4)}),
        (44, REST)]),
    "Hit": dict(length=28, what="knocked back with its head thrown up and eyes shut, then steadies", poses=[
        (0, REST),
        (2, {"all": dict(f=-5, d=-2), **head(-2, -2), **SHUT, **ears(-18), **tail(12)}),
        (5, {**sink(2), "all": dict(f=-9), **head(-3, -4), **SHUT, **ears(-32), **tail(24, 1.06)}),
        (8, {**sink(1), "all": dict(f=-7), **head(-2, -1), **SHUT, **ears(-18), **tail(12)}),
        (12, {**sink(2), "all": dict(f=-8), **head(-3, -2), **SHUT, **ears(-24), **tail(18)}),
        (17, {"all": dict(f=-3), **head(-1, 0), **ears(-8), **tail(6)}),
        (22, REST)]),
    "Faint": dict(length=58, what="sways, its legs give way, and it sinks flat on its belly with its chin down and its tail fallen", poses=[
        (0, REST),
        (5, {"all": dict(f=-2), **head(-1, 1), **SHUT, **ears(-10), **tail(-6)}),
        (11, {**sink(1), "all": dict(f=1), **head(1, 3), **SHUT, **ears(-18), **tail(-10)}),
        (17, {**sink(3), "all": dict(f=-1), **head(0, 5), **SHUT, **ears(-26), **tail(-16)}),
        (22, {**sink(5), **head(1, 7), **SHUT, **ears(-32), **tail(-22)}),
        (26, flat(8, 6, 3, -30, ear=-22)),
        (29, flat(9, 9, 4, -40, sy=0.88, ear=-34)),
        (33, flat(8, 7, 4, -32, ear=-24)),
        (37, flat(8, 8, 4, -36, sy=0.94, ear=-28))]),
}
