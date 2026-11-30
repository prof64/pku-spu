SPRITE = "black2-white2/0003-venusaur.spu"
# Venusaur: a huge four-legged toad carrying a flower on a trunk above a ring of leaves. It sinks back,
# heaves its front off the ground and stomps down so the flower crashes and bounces; struck, it is shoved
# back with the flower whipping; fainting, its forelegs buckle, it drops on its belly and the flower wilts.
# Nothing big is turned: the trunk of the body, the head and the plant slide and squash; only leaves and
# petals turn.
PETALS_L = ["flower-1l", "flower-2l", "flower-3l"]
GROUPS = {
    "trunk": dict(front=["body"], back=["body"], pivot=dict(front=(15, -10), back=(-4, -6))),
    "head": dict(front=["head", "head2"], back=["head"], pivot=dict(front=(8, -18), back=(30, -24))),
    # each leg folds about its own foot; the forelegs and their feet can also lift
    "fl": dict(front=["leg-r2"], back=[], pivot=dict(front=(-13, -10), back=(0, 0))),
    "fr": dict(front=["leg-r1"], back=["leg-fr"], pivot=dict(front=(34, -8), back=(30, -11))),
    "hl": dict(front=["leg-b"], back=["leg-bl"], pivot=dict(front=(44, -17), back=(-25, -6))),
    "hr": dict(front=[], back=["leg-br"], pivot=dict(front=(0, 0), back=(12, -3))),
    "forefeet": dict(front=["foot-r2", "foot-r1"], back=["foot-fr"], pivot=dict(front=(0, 0), back=(0, 0))),
    # the plant on its back: leaves, then the trunk ("miki") with the petals and the crown
    "plant": dict(front=["leaf-f", "leaf-l", "leaf-r", "miki", "kannmuri", "flower-3r", "flower-1r", "flower-2r"] + PETALS_L,
                  back=["leaf-a", "leaf-b", "leaf-c", "leaf-d", "miki", "meshibe", "flowe-3r", "flower-1r", "flower-2r"] + PETALS_L,
                  pivot=dict(front=(13, -36), back=(-1, -30))),
    "leaf-l": dict(front=["leaf-l"], back=["leaf-a"], pivot=dict(front=(8, -38), back=(-4, -36)), parent="plant"),
    "leaf-r": dict(front=["leaf-r"], back=["leaf-c", "leaf-d"], pivot=dict(front=(20, -38), back=(4, -36)), parent="plant"),
    "leaf-f": dict(front=["leaf-f"], back=["leaf-b"], pivot=dict(front=(7, -42), back=(-8, -35)), parent="plant"),
    "bloom": dict(front=["miki", "kannmuri", "flower-3r", "flower-1r", "flower-2r"] + PETALS_L,
                  back=["miki", "meshibe", "flowe-3r", "flower-1r", "flower-2r"] + PETALS_L,
                  pivot=dict(front=(13, -42), back=(-1, -36)), parent="plant"),
    "petals-l": dict(front=PETALS_L, back=PETALS_L, pivot=dict(front=(12, -55), back=(-2, -52)), parent="bloom"),
    "petals-r": dict(front=["flower-1r", "flower-2r", "flower-3r"], back=["flower-1r", "flower-2r", "flowe-3r"],
                     pivot=dict(front=(15, -55), back=(1, -52)), parent="bloom"),
}
SWAPS = {
    "mouth": dict(front=("head", {"shut": "head", "open": "head-2"})),
    "eyes": dict(front=("head2-overlay", {"open": "head2-eyes-open", "closed": "head2-eyes-closed"})),
}
REST = {}

def pose(f=0, drop=0, legs=1.0, lift=0, head=(0, 0), plant=(0, 0), psy=1.0, tsy=1.0, bloom=0, leaf=0, petal=0, **swaps):
    """One pose. f: the whole animal toward the foe. drop: the body lowered onto legs squashed to `legs`.
    lift: forelegs and their feet raised. head, plant: (toward the foe, down) on top of the body's own drop.
    psy: the plant squashed; tsy: the body stretched; bloom: the flower lowered on its trunk;
    leaf, petal: degrees lifted (negative: drooping)."""
    fore = dict(sy=1.0 if lift else legs, d=-lift)
    return {"all": dict(f=f), "trunk": dict(d=drop, sy=tsy), "head": dict(f=head[0], d=drop + head[1]),
            "fl": fore, "fr": fore, "hl": dict(sy=legs), "hr": dict(sy=legs), "forefeet": dict(d=-lift),
            "plant": dict(f=plant[0], d=drop + plant[1], sy=psy), "bloom": dict(d=bloom),
            "leaf-l": dict(rot=leaf), "leaf-r": dict(rot=-leaf), "leaf-f": dict(sy=1 - leaf / 100),
            "petals-l": dict(rot=petal), "petals-r": dict(rot=-petal), **swaps}

ROAR = dict(mouth="open")
PAIN = dict(mouth="open", eyes="closed")
OUT = dict(eyes="closed")

MOVES = {
    "Attack": dict(length=56, what="sinks back, heaves its front up and stomps down, the flower crashing and bouncing", poses=[
        (0, REST),
        (4, pose(f=-2, drop=2, legs=0.92)),
        (8, pose(f=-4, drop=5, legs=0.8, plant=(0, 1), psy=0.96, leaf=-5, petal=-4)),
        (15, pose(f=-5, drop=6, legs=0.76, plant=(0, 1), psy=0.93, leaf=-8, petal=-6)),
        (18, pose(f=-3, drop=-1, lift=5, head=(0, -5), plant=(-2, -2), tsy=1.08, leaf=6, petal=5, **ROAR)),
        (21, pose(f=-2, drop=-2, lift=9, head=(1, -8), plant=(-4, -2), tsy=1.12, leaf=10, petal=8, **ROAR)),
        (25, pose(f=8, drop=5, legs=0.8, head=(2, 2), plant=(-2, -3), leaf=14, petal=10, **ROAR)),
        (28, pose(f=10, drop=7, legs=0.72, head=(2, 1), plant=(1, 3), psy=0.88, bloom=2, leaf=-14, petal=-12, **ROAR)),
        (32, pose(f=10, drop=3, legs=0.88, head=(1, 0), plant=(0, -2), psy=1.04, leaf=8, petal=8)),
        (37, pose(f=8, drop=4, legs=0.84, plant=(0, 1), psy=0.96, leaf=-4, petal=-4)),
        (42, pose(f=4, drop=1, legs=0.95)),
        (47, pose(f=1, drop=2, legs=0.92, leaf=-2)),
        (51, REST)]),
    "Hit": dict(length=32, what="is shoved back, eyes shut, mouth open, the flower whipping", poses=[
        (0, REST),
        (2, pose(f=-3, drop=2, legs=0.92, head=(-2, -2), plant=(3, 0), leaf=10, petal=8, **PAIN)),
        (5, pose(f=-6, drop=4, legs=0.84, head=(-3, -1), plant=(-3, 1), psy=0.95, leaf=14, petal=-8, **PAIN)),
        (9, pose(f=-5, drop=2, legs=0.92, head=(-1, 0), plant=(-4, 0), leaf=-8, petal=-10, **PAIN)),
        (13, pose(f=-6, drop=3, legs=0.88, head=(-2, 0), plant=(1, 1), psy=0.97, leaf=-10, petal=5, **PAIN)),
        (17, pose(f=-4, drop=2, legs=0.92, plant=(-1, 0), leaf=-4, petal=-3, **OUT)),
        (22, pose(f=-2, drop=1, legs=0.96, **OUT)),
        (26, pose(f=-1)),
        (28, REST)]),
    "Faint": dict(length=64, what="sways, its forelegs buckle, it drops on its belly and the flower wilts over it", poses=[
        (0, REST),
        (6, pose(f=-2, drop=1, legs=0.96, head=(-1, 0), plant=(2, 0), **OUT)),
        (12, pose(f=1, drop=2, legs=0.92, head=(1, 1), plant=(-2, 0), leaf=-4, petal=-4, **OUT)),
        (18, pose(f=-1, drop=3, legs=0.88, head=(0, 2), plant=(1, 0), leaf=-6, petal=-6, **OUT)),
        (24, pose(drop=4, legs=0.84, head=(1, 5), plant=(-1, 0), leaf=-8, petal=-8, **OUT)),
        (28, pose(drop=7, legs=0.7, head=(2, 5), plant=(0, -1), leaf=-2, petal=4, **OUT)),
        (31, pose(drop=11, legs=0.5, head=(3, 2), plant=(0, 3), psy=0.86, bloom=3, leaf=-22, petal=-24, **OUT)),
        (35, pose(drop=9, legs=0.58, head=(3, 3), plant=(0, 0), psy=0.96, bloom=1, leaf=-12, petal=-12, **OUT)),
        (40, pose(drop=10, legs=0.54, head=(3, 3), plant=(0, 2), psy=0.9, bloom=3, leaf=-20, petal=-26, **OUT)),
        (46, pose(drop=10, legs=0.54, head=(3, 3), plant=(0, 2), psy=0.9, bloom=5, leaf=-22, petal=-32, **OUT))]),
}
