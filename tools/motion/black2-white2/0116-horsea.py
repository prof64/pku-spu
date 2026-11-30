SPRITE = "black2-white2/0116-horsea.spu"
# Horsea: a small floating seahorse. It darts back, then jabs forward snout first; flinches when struck;
# and when it faints it rolls belly-up and sinks to the floor.
PIVOT = dict(front=(2, -32), back=(-2, -31))        # it floats: it turns about its middle, not the floor
GROUPS = {
    "head": dict(front=["head", "mouse1", "mouse2", "hear-r", "hear-l"], back=["head", "mouth-a", "mouth-b", "ear-r", "ear-l"],
                 pivot=dict(front=(3, -35), back=(-3, -33))),
    "snout": dict(front=["mouse1", "mouse2"], back=["mouth-a", "mouth-b"], pivot=dict(front=(1, -39), back=(3, -38)), parent="head"),
    "crest": dict(front=["hear-r"], back=["ear-l"], pivot=dict(front=(10, -37), back=(-9, -37)), parent="head"),
    "fin": dict(front=["wing"], back=["wing"], pivot=dict(front=(7, -28), back=(-5, -26))),
    "tail": dict(front=["tail"], back=["tail"], pivot=dict(front=(-3, -21), back=(6, -20))),
}
SWAPS = {"eyes": dict(front=("head-overlay", {"open": "head-eyes-open", "closed": "head-eyes-closed"}),
                      back=("head-overlay", {"open": "head-eyes-open", "closed": "head-eyes-closed"}))}

REST = {}
SHUT = {"eyes": "closed"}
def snout(s): return {"snout": dict(sx=s)}
# flat on the floor: the whole body tipped a quarter turn forward, dropped until belly, snout and tail rest on the ground
def down(extra=0, fin=80, curl=1.0):
    return {"all": dict(front=dict(turn=90, f=2, d=21 + extra), back=dict(turn=90, f=2, d=19 + extra)),
            **SHUT, "tail": dict(front=dict(turn=-25 * curl), back=dict(turn=-45 * curl)), "fin": dict(turn=fin)}

MOVES = {
    "Attack": dict(length=46, what="darts back, then jabs forward snout first", poses=[
        (0, REST),
        (3, {"all": dict(f=-2, d=-1), "head": dict(f=-1), **snout(0.9), "tail": dict(turn=-10)}),
        (6, {"all": dict(f=-5, d=-2), "head": dict(f=-1), **snout(0.8), "tail": dict(turn=-22), "fin": dict(turn=15), "crest": dict(turn=12)}),
        (13, {"all": dict(f=-6, d=-3), "head": dict(f=-2), **snout(0.75), "tail": dict(turn=-28), "fin": dict(turn=20), "crest": dict(turn=15)}),
        (16, {"all": dict(f=4, d=-1), "head": dict(f=1), **snout(1.2), "tail": dict(turn=15), "fin": dict(turn=-20), "crest": dict(turn=-15)}),
        (18, {"all": dict(f=11), "head": dict(f=2), **snout(1.45), "tail": dict(turn=35), "fin": dict(turn=-35), "crest": dict(turn=-25)}),
        (21, {"all": dict(f=12), "head": dict(f=2), **snout(1.3), "tail": dict(turn=28), "fin": dict(turn=-28), "crest": dict(turn=-20)}),
        (27, {"all": dict(f=10), "head": dict(f=1), **snout(1.1), "tail": dict(turn=12), "fin": dict(turn=-10)}),
        (31, {"all": dict(f=5, d=-1), "tail": dict(turn=-8), "fin": dict(turn=8)}),
        (35, {"all": dict(f=1, d=-1), "tail": dict(turn=-5)}),
        (39, REST)]),
    "Hit": dict(length=28, what="knocked back with its eyes shut, tail and fin flung forward", poses=[
        (0, REST),
        (2, {"all": dict(f=-5, d=-1, turn=-8), "head": dict(f=-2), **SHUT, **snout(0.8), "tail": dict(turn=-25), "fin": dict(turn=25), "crest": dict(turn=20)}),
        (5, {"all": dict(f=-9, d=-2, turn=-12), "head": dict(f=-3), **SHUT, **snout(0.75), "tail": dict(turn=-38), "fin": dict(turn=35), "crest": dict(turn=28)}),
        (8, {"all": dict(f=-7, d=-1, turn=-6), "head": dict(f=-1), **SHUT, **snout(0.85), "tail": dict(turn=-15), "fin": dict(turn=15), "crest": dict(turn=12)}),
        (12, {"all": dict(f=-8, d=-2, turn=-9), "head": dict(f=-2), **SHUT, **snout(0.8), "tail": dict(turn=-25), "fin": dict(turn=22), "crest": dict(turn=18)}),
        (17, {"all": dict(f=-3), "head": dict(f=-1), "tail": dict(turn=8), "fin": dict(turn=-8)}),
        (22, REST)]),
    "Faint": dict(length=60, what="wobbles, tips forward and sinks flat onto the floor", poses=[
        (0, REST),
        (5, {"all": dict(turn=-6, d=-1), **SHUT, "tail": dict(turn=10)}),
        (11, {"all": dict(turn=6, d=1), **SHUT, "tail": dict(turn=-10)}),
        (17, {"all": dict(turn=-8, d=3), **SHUT, "tail": dict(turn=12)}),
        (23, {"all": dict(turn=30, d=7, f=1), **SHUT, "tail": dict(turn=-15)}),
        (27, {"all": dict(turn=60, d=12, f=2), **SHUT, "tail": dict(turn=-20)}),
        (31, down(-4, fin=0, curl=0.5)), (35, down(0, fin=30)), (38, down(-2, fin=55)), (42, down(0))]),
}
