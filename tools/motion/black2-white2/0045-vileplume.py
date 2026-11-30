SPRITE = "black2-white2/0045-vileplume.spu"
# Vileplume: a small body under a huge, heavy flower. It rears up and slams the flower down on the foe,
# is knocked back with the flower rocking, and buckles until the flower drops to the floor on top of it.
PIVOT = dict(front=(3, 0), back=(0, 0))
GROUPS = {
    # everything above the feet
    "upper": dict(front=["body1", "hand-l1", "hand-r1", "flower1"], back=["body01", "l-arm01", "r-arm01", "parts01"],
                  pivot=dict(front=(2, -6), back=(-1, -5))),
    # the body and arms, squashing about the bottom of the body
    "torso": dict(front=["body1", "hand-l1", "hand-r1"], back=["body01", "l-arm01", "r-arm01"],
                  pivot=dict(front=(2, -6), back=(-1, -5)), parent="upper"),
    # the flower, about the middle of its lower rim
    "flower": dict(front=["flower1"], back=["parts01"], pivot=dict(front=(-2, -17), back=(0, -16)), parent="upper"),
    # near = the foe's side
    "arm-near": dict(front=["hand-l1"], back=["r-arm01"], pivot=dict(front=(-7, -12), back=(8, -13)), parent="torso"),
    "arm-far": dict(front=["hand-r1"], back=["l-arm01"], pivot=dict(front=(11, -13), back=(-8, -13)), parent="torso"),
}
SWAPS = {"eyes": dict(front=("body1-overlay", {"open": "body1-eyes-open", "closed": "body1-eyes-closed"}))}

def arms(up): return {"arm-near": dict(turn=-up), "arm-far": dict(turn=up)}     # positive: both raised
REST = {}
SHUT = {"eyes": "closed"}
def sunk(drop, sy, tsy=0.7):
    # the body sat on the floor and squashed, the flower dropped on top of it, a little toward the foe
    return {"upper": dict(d=6), "torso": dict(sy=tsy), "flower": dict(f=3, sy=sy, front=dict(f=3, sy=sy, d=drop), back=dict(f=3, sy=sy, d=drop + 2)),
            **SHUT, **arms(-50)}

MOVES = {
    "Attack": dict(length=50, what="crouches back, rears up and slams its flower down on the foe", poses=[
        (0, REST), (3, {"upper": dict(sy=0.95), **arms(-10)}),
        (7, {"all": dict(f=-3), "upper": dict(sy=0.87), "flower": dict(f=-1), **arms(-30)}),
        (14, {"all": dict(f=-4), "upper": dict(sy=0.82), "flower": dict(f=-2), **arms(-40)}),
        (17, {"all": dict(f=2, d=-4), "upper": dict(sy=1.1), "flower": dict(f=-1, d=-3), **arms(40)}),
        (20, {"all": dict(f=7, d=-5), "upper": dict(sy=1.08), "flower": dict(f=2, d=-3), **arms(55)}),
        (23, {"all": dict(f=10), "upper": dict(sy=0.86), "flower": dict(f=5, d=5), **SHUT, **arms(-20)}),
        (26, {"all": dict(f=10), "upper": dict(sy=0.8), "flower": dict(f=5, d=6, sy=0.92), **SHUT, **arms(-35)}),
        (31, {"all": dict(f=9), "upper": dict(sy=0.9), "flower": dict(f=4, d=3), **arms(-15)}),
        (36, {"all": dict(f=5, d=-2), "flower": dict(f=1), **arms(10)}),
        (41, {"upper": dict(sy=0.94)}), (45, REST)]),
    "Hit": dict(length=30, what="knocked back, eyes shut, the flower rocking forward then back", poses=[
        (0, REST), (2, {"all": dict(f=-4), "upper": dict(sy=0.93), "flower": dict(f=4, d=1), **SHUT, **arms(35)}),
        (5, {"all": dict(f=-8), "upper": dict(sy=0.88), "flower": dict(f=5, d=2), **SHUT, **arms(50)}),
        (8, {"all": dict(f=-7), "upper": dict(sy=0.95), "flower": dict(f=-3, d=-1), **SHUT, **arms(25)}),
        (12, {"all": dict(f=-6), "upper": dict(sy=0.91), "flower": dict(f=-4), **SHUT, **arms(-15)}),
        (17, {"all": dict(f=-4), "flower": dict(f=-1), **SHUT}),
        (22, {"all": dict(f=-2), "flower": dict(f=1)}), (26, REST)]),
    "Faint": dict(length=60, what="sways, its legs give way and the flower drops to the floor on top of it", poses=[
        (0, REST), (5, {"all": dict(f=-2), "flower": dict(f=3), **SHUT}),
        (11, {"all": dict(f=1), "flower": dict(f=-3), **SHUT, **arms(-15)}),
        (17, {"all": dict(f=-1), "torso": dict(sy=0.93), "flower": dict(f=3, d=1), **SHUT, **arms(-30)}),
        (24, {"torso": dict(sy=0.86), "flower": dict(f=-2, d=3), **SHUT, **arms(-40)}),
        (30, {"upper": dict(d=2), "torso": dict(sy=0.8), "flower": dict(f=2, d=3, turn=9), **SHUT, **arms(20)}),
        (33, {"upper": dict(d=5), "torso": dict(sy=0.74), "flower": dict(f=3, d=5, turn=13), **SHUT, **arms(45)}),
        (36, sunk(9, 0.74)), (39, sunk(6, 0.96)), (43, sunk(8, 0.82)), (48, sunk(8, 0.86))]),
}
