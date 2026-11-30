SPRITE = "black2-white2/0080-slowbro.spu"
# Slowbro: stands upright with a Shellder clamped on its tail. It attacks with a lumbering headbutt,
# reels back when struck, and faints by staggering and toppling forward onto its belly, shell on top.
GROUPS = {
    # everything above the feet: squashes and leans as one, about the hips
    "upper": dict(front=["atama", "ude01", "ude02", "momo02", "hara", "mune", "momo01", "o1"],
                  back=["shell", "tail", "leg-r", "body", "hand-r", "head", "leg-l"],
                  pivot=dict(front=(3, -8), back=(11, -6))),
    "head": dict(front=["atama"], back=["head"], pivot=dict(front=(1, -40), back=(18, -38)), parent="upper"),
    # its right arm shows in both views; its left only from the front
    "arm-r": dict(front=["ude02"], back=["hand-r"], pivot=dict(front=(-8, -36), back=(25, -36)), parent="upper"),
    "arm-l": dict(front=["ude01"], back=[], pivot=dict(front=(8, -34), back=(0, 0)), parent="upper"),
    "shell": dict(front=["o1"], back=["shell", "tail"], pivot=dict(front=(18, -14), back=(5, -16)), parent="upper"),
}
PIVOT = dict(front=(3, 0), back=(11, 0))
SWAPS = {
    "eyes": dict(front=("atama-overlay", {"open": "atama-eyes-open", "closed": "atama-eyes-closed"}),
                 back=("head-overlay", {"open": "head-eyes-open", "closed": "head-eyes-closed"})),
    "shell-eyes": dict(front=("o1-overlay", {"open": "o1-eyes-open", "closed": "o1-eyes-closed"})),
}

# arms hang down from the shoulder, so a negative turn swings the hands toward the foe
def arms(a): return {"arm-r": dict(turn=a), "arm-l": dict(turn=a)}
REST = {}
SHUT = {"eyes": "closed", "shell-eyes": "closed"}
# face down on the floor: the whole body turned a quarter toward the foe, slid back and lifted so the belly
# rests on the ground (each view has its own frame to stay inside)
def down(lift=0, arm=-20): return {"all": dict(front=dict(turn=90, x=24, y=-18 + lift), back=dict(turn=90, x=-14, y=-20 + lift)),
                                    "head": dict(front=dict(x=0), back=dict(x=-4)), **SHUT, **arms(arm)}

MOVES = {
    "Attack": dict(length=52, what="sinks back on its haunches, then lunges into a headbutt and steps back", poses=[
        (0, REST),
        (3, {"all": dict(f=-1), "upper": dict(sy=0.96), **arms(8)}),
        (7, {"all": dict(f=-3), "upper": dict(sy=0.90, turn=-4), "head": dict(f=-2), **arms(18), "shell": dict(f=1)}),
        (15, {"all": dict(f=-4), "upper": dict(sy=0.88, turn=-6), "head": dict(f=-2), **arms(22), "shell": dict(f=1)}),
        (18, {"all": dict(f=4, d=-2), "upper": dict(sy=1.03, turn=5), "head": dict(f=2), **arms(-10), "shell": dict(f=-1)}),
        (21, {"all": dict(f=12, d=-3), "upper": dict(sy=1.04, turn=10), "head": dict(f=4, d=1), **arms(-30), "shell": dict(f=-2)}),
        (25, {"all": dict(f=12), "upper": dict(sy=0.92, turn=8), "head": dict(f=4, d=2), **arms(-36), "shell": dict(f=-1)}),
        (31, {"all": dict(f=11), "upper": dict(sy=0.96, turn=3), "head": dict(f=1), **arms(-15)}),
        (36, {"all": dict(f=6, d=-2), "upper": dict(turn=-3), **arms(6)}),
        (41, {"all": dict(f=2), "upper": dict(sy=0.95), **arms(8)}),
        (46, REST)]),
    "Hit": dict(length=30, what="reels back with its eyes shut and its arms thrown up", poses=[
        (0, REST),
        (2, {"all": dict(f=-4), "upper": dict(turn=-7, sy=0.96), "head": dict(f=-2), **SHUT, **arms(-25), "shell": dict(f=1)}),
        (5, {"all": dict(f=-7), "upper": dict(turn=-11, sy=0.94), "head": dict(f=-3), **SHUT, **arms(-40), "shell": dict(f=2)}),
        (9, {"all": dict(f=-5), "upper": dict(turn=-6), "head": dict(f=-2), **SHUT, **arms(-25), "shell": dict(f=1)}),
        (13, {"all": dict(f=-6), "upper": dict(turn=-9), "head": dict(f=-2), **SHUT, **arms(-30), "shell": dict(f=1)}),
        (18, {"all": dict(f=-3), "upper": dict(turn=-4), "head": dict(f=-1), **SHUT, **arms(-12)}),
        (23, {"all": dict(f=-1), "upper": dict(sy=0.97)}),
        (26, REST)]),
    "Faint": dict(length=62, what="staggers back, sways, then topples forward onto its belly and lies still", poses=[
        (0, REST),
        (5, {"all": dict(f=-4), "upper": dict(turn=-7), "head": dict(f=-1), **SHUT, **arms(-15)}),
        (11, {"all": dict(f=-8), "upper": dict(turn=-3, sy=0.97), **SHUT, **arms(-5)}),
        (17, {"all": dict(f=-10), "upper": dict(turn=6, sy=0.95), "head": dict(f=2, d=2), **SHUT, **arms(-10)}),
        (23, {"all": dict(front=dict(turn=30, x=12, y=-6), back=dict(turn=30, x=-10, y=-4)), "head": dict(f=2, d=2), **SHUT, **arms(-20)}),
        (27, {"all": dict(front=dict(turn=62, x=19, y=-13), back=dict(turn=62, x=-13, y=-12)), "head": dict(f=1, d=1), **SHUT, **arms(-10)}),
        (31, down(0, 0)),
        (35, down(-3, 10)),
        (39, down(0, 4))]),
}
