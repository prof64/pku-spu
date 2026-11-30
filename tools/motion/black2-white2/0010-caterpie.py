SPRITE = "black2-white2/0010-caterpie.spu"
# Caterpie: a caterpillar reared up on its lower body. It coils and springs head first, flinches back,
# and slumps: chest sinking, head dropping to the floor, tail flopping over.
GROUPS = {
    # everything above the lower body: slides as one
    "body": dict(front=[], back=[], pivot=dict(front=(8, -4), back=(-3, -4))),
    "chest": dict(front=["mune"], back=["body-a"], pivot=dict(front=(6, -3), back=(-2, -3)), parent="body"),
    "head": dict(front=["atama"], back=["head"], pivot=dict(front=(2, -14), back=(0, -14)), parent="body"),
    "horn": dict(front=["tuno"], back=["tsuno"], pivot=dict(front=(-1, -28), back=(4, -29)), parent="head"),
    "tail": dict(front=["o"], back=["tail"], pivot=dict(front=(19, -7), back=(-15, -8))),
}
SWAPS = {"eyes": dict(front=("atama-overlay", {"open": "atama-eyes-open", "closed": "atama-eyes-closed"}),
                      back=("head-overlay", {"open": "head-eyes-open", "closed": "head-eyes-closed"}))}
REST = {}
SHUT = {"eyes": "closed"}

MOVES = {
    "Attack": dict(length=48, what="coils down, springs forward head first, hops back", poses=[
        (0, REST),
        (3, {"chest": dict(sy=0.92), "head": dict(d=2), "horn": dict(turn=-8)}),
        (6, {"body": dict(f=-2), "chest": dict(sy=0.8), "head": dict(d=5, f=-1), "horn": dict(turn=-15), "tail": dict(turn=-12)}),
        (13, {"body": dict(f=-3), "chest": dict(sy=0.74), "head": dict(d=7, f=-1), "horn": dict(turn=-22), "tail": dict(turn=-18)}),
        (16, {"all": dict(f=5, d=-4), "chest": dict(sy=1.08), "head": dict(d=-2, f=2), "horn": dict(turn=10), "tail": dict(turn=15)}),
        (19, {"all": dict(f=13, d=-3), "chest": dict(sy=1.05), "head": dict(d=-1, f=3), "horn": dict(turn=15), "tail": dict(turn=20)}),
        (23, {"all": dict(f=13), "chest": dict(sy=0.88), "head": dict(d=3, f=2), "horn": dict(turn=5), "tail": dict(turn=8)}),
        (28, {"all": dict(f=7, d=-2), "head": dict(f=-1), "horn": dict(turn=-8)}),
        (33, {"all": dict(f=2), "chest": dict(sy=0.94), "head": dict(d=2)}),
        (38, REST)]),
    "Hit": dict(length=28, what="flinches back, head thrown back and antenna flung", poses=[
        (0, REST),
        (2, {"all": dict(f=-5), "chest": dict(sy=0.95), "head": dict(f=-2, d=1), "horn": dict(turn=-25), "tail": dict(turn=-15), **SHUT}),
        (5, {"all": dict(f=-8), "chest": dict(sy=0.9), "head": dict(f=-3, d=3), "horn": dict(turn=-35), "tail": dict(turn=-22), **SHUT}),
        (9, {"all": dict(f=-6), "head": dict(f=-1), "horn": dict(turn=-15), "tail": dict(turn=-10), **SHUT}),
        (13, {"all": dict(f=-7), "chest": dict(sy=0.94), "head": dict(f=-2, d=2), "horn": dict(turn=-25), "tail": dict(turn=-18), **SHUT}),
        (17, {"all": dict(f=-3), "head": dict(f=-1), "horn": dict(turn=-10)}),
        (22, REST)]),
    "Faint": dict(length=58, what="sways, then slumps: chest sinks, head drops to the floor in front of it", poses=[
        (0, REST),
        (5, {"head": dict(f=-2), "horn": dict(turn=-10), **SHUT}),
        (11, {"head": dict(f=2, d=1), "horn": dict(turn=10), **SHUT}),
        (17, {"chest": dict(sy=0.95), "head": dict(f=-2, d=1), "horn": dict(turn=-15), "tail": dict(turn=-8), **SHUT}),
        (23, {"chest": dict(sy=0.85), "head": dict(f=1, d=4), "horn": dict(turn=15), "tail": dict(turn=-12), **SHUT}),
        (27, {"chest": dict(sy=0.7), "head": dict(front=dict(f=3, d=8), back=dict(f=4, d=9)), "horn": dict(turn=25), "tail": dict(turn=-16), **SHUT}),
        (31, {"chest": dict(sy=0.58), "head": dict(front=dict(f=5, d=12), back=dict(f=7, d=15)), "horn": dict(turn=30), "tail": dict(turn=-20, d=2), **SHUT}),
        (34, {"chest": dict(sy=0.62), "head": dict(front=dict(f=5, d=10), back=dict(f=7, d=13)), "horn": dict(turn=25), "tail": dict(turn=-18, d=1), **SHUT}),
        (37, {"chest": dict(sy=0.55), "head": dict(front=dict(f=5, d=12), back=dict(f=7, d=15)), "horn": dict(turn=38), "tail": dict(turn=-22, d=3), **SHUT})]),
}
