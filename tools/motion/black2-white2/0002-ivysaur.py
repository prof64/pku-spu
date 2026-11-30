SPRITE = "black2-white2/0002-ivysaur.spu"
# Ivysaur: a four-legged toad with a bud in a ring of leaves on its back. It braces low and lunges with the
# bud snapping forward and the leaves flaring, is knocked back with the leaves thrown up, and its legs
# fold so it drops on its belly, the leaves wilting and the bud toppling over.
GROUPS = {
    # everything the legs carry
    "body": dict(front=["head", "body1", "body2", "leaf-f", "leaf-l", "leaf-r", "flower"],
                 back=["head", "leaf-a", "leaf-b", "leaf-c", "leaf-d", "flower"],
                 pivot=dict(front=(0, -6), back=(0, -6))),
    # the back view's rump is one drawing down to the floor: it squashes instead of dropping
    "rump": dict(front=[], back=["hip"], pivot=dict(front=(0, 0), back=(-5, -3))),
    # each leg folds about its own foot
    "leg-l": dict(front=["leg-l"], back=["leg-bl"], pivot=dict(front=(-17, -4), back=(-16, -6))),
    "leg-r": dict(front=["leg-r"], back=["leg-br"], pivot=dict(front=(9, -2), back=(7, -3))),
    "leg-b": dict(front=["leg-b"], back=["leg-f"], pivot=dict(front=(19, -6), back=(14, -7))),
    "head": dict(front=["head"], back=["head"], pivot=dict(front=(-5, -12), back=(10, -18)), parent="body"),
    "plant": dict(front=["leaf-f", "leaf-l", "leaf-r", "flower"], back=["leaf-a", "leaf-b", "leaf-c", "leaf-d", "flower"],
                  pivot=dict(front=(3, -27), back=(-3, -22)), parent="body"),
    "leaf-l": dict(front=["leaf-l"], back=["leaf-a", "leaf-b"], pivot=dict(front=(-5, -28), back=(-6, -22)), parent="plant"),
    "leaf-r": dict(front=["leaf-r"], back=["leaf-c", "leaf-d"], pivot=dict(front=(8, -27), back=(3, -24)), parent="plant"),
    "leaf-f": dict(front=["leaf-f"], back=[], pivot=dict(front=(2, -30), back=(0, 0)), parent="plant"),
    "bud": dict(front=["flower"], back=["flower"], pivot=dict(front=(4, -29), back=(-3, -23)), parent="plant"),
}
SWAPS = {
    "mouth": dict(front=("head", {"shut": "head", "open": "head-2"})),
    "eyes": dict(front=("head-overlay", {"open": "head-eyes-open", "closed": "head-eyes-closed",
                                         "open2": "head-2-eyes-open", "closed2": "head-2-eyes-closed"})),
}
REST = {}
ROAR = {"mouth": "open", "eyes": "open2"}
WINCE = {"mouth": "open", "eyes": "closed2"}
SHUT = {"eyes": "closed"}

def sit(drop, legs, rump=None):
    """The body lowered `drop` pixels onto legs squashed to `legs`."""
    rump = legs if rump is None else rump
    return {"body": dict(d=drop), "rump": dict(sy=rump, d=min(drop, 2)), "leg-l": dict(sy=legs), "leg-r": dict(sy=legs), "leg-b": dict(sy=legs)}

def leaves(a, front=1.0):
    """Leaves lifted by `a` degrees (negative: drooping); the one facing us flattens or lengthens instead."""
    return {"leaf-l": dict(rot=a), "leaf-r": dict(rot=-a), "leaf-f": dict(sy=front)}

MOVES = {
    "Attack": dict(length=52, what="braces low, lunges with the bud snapping forward and the leaves flaring", poses=[
        (0, REST),
        (3, {"all": dict(f=-2), **sit(1, 0.9), "bud": dict(turn=-6)}),
        (7, {"all": dict(f=-5), **sit(3, 0.75), "bud": dict(turn=-16), **leaves(-8, 1.06)}),
        (14, {"all": dict(f=-6), **sit(4, 0.68), "bud": dict(turn=-22), **leaves(-12, 1.1)}),
        (17, {"all": dict(f=3, d=-2), **sit(1, 1.0), "head": dict(f=2), "bud": dict(turn=8), **leaves(10, 0.94), **ROAR}),
        (20, {"all": dict(f=11), **sit(2, 0.82), "head": dict(f=3), "bud": dict(turn=24, f=2), **leaves(22, 0.85), **ROAR}),
        (24, {"all": dict(f=12), **sit(3, 0.75), "head": dict(f=2), "bud": dict(turn=18, f=1), **leaves(14, 0.9), **ROAR}),
        (30, {"all": dict(f=10), **sit(1, 0.9), "bud": dict(turn=6), **leaves(4)}),
        (35, {"all": dict(f=5, d=-2), **sit(0, 1.0), "bud": dict(turn=-8), **leaves(-5)}),
        (40, {"all": dict(f=1), **sit(2, 0.82), "bud": dict(turn=-4), **leaves(-3)}),
        (44, {**sit(1, 0.92)}),
        (47, REST)]),
    "Hit": dict(length=30, what="is knocked back, eyes shut, leaves thrown up and the bud whipping", poses=[
        (0, REST),
        (2, {"all": dict(f=-4), **sit(1, 0.9), "head": dict(f=-2, d=-1), "bud": dict(turn=12), **leaves(14, 0.92), **WINCE}),
        (5, {"all": dict(f=-8), **sit(3, 0.75), "head": dict(f=-3), "bud": dict(turn=-14), **leaves(20, 0.88), **WINCE}),
        (9, {"all": dict(f=-7), **sit(1, 0.9), "head": dict(f=-1), "bud": dict(turn=-18), **leaves(-6), **WINCE}),
        (13, {"all": dict(f=-8), **sit(2, 0.82), "head": dict(f=-2), "bud": dict(turn=-8), **leaves(-10, 1.06), **SHUT}),
        (17, {"all": dict(f=-5), **sit(1, 0.9), "bud": dict(turn=5), **leaves(-4), **SHUT}),
        (21, {"all": dict(f=-2), **sit(0, 1.0), "bud": dict(turn=-3)}),
        (25, REST)]),
    "Faint": dict(length=60, what="staggers, its legs fold, drops on its belly; the leaves wilt and the bud topples", poses=[
        (0, REST),
        (5, {"all": dict(f=-3), **sit(1, 0.9), "head": dict(f=-1), "bud": dict(turn=8), **SHUT}),
        (11, {"all": dict(f=-1), **sit(0, 1.0), "head": dict(f=1, d=1), "bud": dict(turn=-8), **leaves(-4), **SHUT}),
        (17, {"all": dict(f=-2), **sit(2, 0.82), "head": dict(d=2), "bud": dict(turn=6), **leaves(-8, 1.05), **SHUT}),
        (23, {"all": dict(f=-2), **sit(3, 0.72), "head": dict(f=1, d=3), "bud": dict(turn=-10), **leaves(-12, 1.08), **SHUT}),
        (27, {"all": dict(f=-2), **sit(5, 0.55, 0.8), "head": dict(f=2, d=2), "bud": dict(turn=-25), **leaves(-4, 1.0), **SHUT}),
        (30, {"all": dict(f=-2), **sit(8, 0.4, 0.62), "head": dict(f=3, d=0), "bud": dict(turn=-55, d=1), **leaves(-24, 1.15), **SHUT}),
        (33, {"all": dict(f=-2), **sit(6, 0.46, 0.7), "head": dict(f=3, d=0), "bud": dict(turn=-90, d=2), **leaves(-14, 1.08), **SHUT}),
        (38, {"all": dict(f=-2), **sit(7, 0.42, 0.66), "head": dict(f=3, d=1), "bud": dict(turn=-90, d=4), **leaves(-22, 1.14), **SHUT})]),
}
