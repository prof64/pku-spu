SPRITE = "black2-white2/0185-sudowoodo.spu"
# Sudowoodo: a rock that poses as a tree. It attacks with Wood Hammer (both branch-arms up, a hop in,
# the arms slammed down on the foe), flinches stiffly when struck, and topples over like a felled tree.
GROUPS = {
    # the trunk and everything on it: squashes and stretches about the base of the trunk, above the feet
    "upper": dict(front=["head01", "body01", "body02", "r-arm01", "l-arm01"],
                  back=["head01", "body01", "body02", "r-arm01", "l-arm01"],
                  pivot=dict(front=(-6, -7), back=(2, -5))),
    # the branch-arm on the foe's side and the one away from it (the same arm names in both views)
    "arm-near": dict(front=["r-arm01"], back=["r-arm01"], pivot=dict(front=(-5, -30), back=(4, -28)), parent="upper"),
    "arm-far": dict(front=["l-arm01"], back=["l-arm01"], pivot=dict(front=(3, -27), back=(-6, -26)), parent="upper"),
    # the feet, about where they join the trunk: planted, except when it lies on its side
    "foot-near": dict(front=["r-leg01"], back=["r-leg01"], pivot=dict(front=(-11, -12), back=(9, -12))),
    "foot-far": dict(front=["l-leg01"], back=["l-leg01"], pivot=dict(front=(-3, -11), back=(-3, -9))),
}
# the back view has no face, so only the front shuts its eyes
SWAPS = {"eyes": dict(front=("head01-overlay", {"open": "head01-eyes-open", "closed": "head01-eyes-closed"}))}


def arms(near, far): return {"arm-near": dict(turn=near), "arm-far": dict(turn=far)}
def feet(near, far): return {"foot-near": dict(turn=near), "foot-far": dict(turn=far)}
REST = {}
SHUT = {"eyes": "closed"}

MOVES = {
    "Attack": dict(length=50, what="raises both branch-arms, hops in and slams them down on the foe, hops back", poses=[
        (0, REST),
        (3, {"upper": dict(sy=0.95), **arms(-15, 0)}),
        (6, {"all": dict(f=-2), "upper": dict(sy=0.9), **arms(-30, -8)}),
        (10, {"all": dict(f=-3), "upper": dict(sy=0.88, turn=-6), **arms(-38, -12)}),
        (13, {"all": dict(f=-3), "upper": dict(sy=0.88), **arms(-38, -12)}),
        (17, {"all": dict(f=5, d=-5), "upper": dict(sy=1.06), **arms(-20, 0)}),
        (19, {"all": dict(f=11, d=-2), "upper": dict(sy=1.0, turn=10), **arms(45, 15)}),
        (21, {"all": dict(f=12), "upper": dict(sy=0.88, turn=6), **arms(90, 25)}),
        (24, {"all": dict(f=12), "upper": dict(sy=0.92), **arms(90, 22)}),
        (30, {"all": dict(f=12), "upper": dict(sy=0.96), **arms(90, 18)}),
        (33, {"all": dict(f=7, d=-3), "upper": dict(sy=1.02), **arms(40, 5)}),
        (37, {"all": dict(f=2), "upper": dict(sy=0.94), **arms(8, 0)}),
        (41, {"upper": dict(sy=0.97)}),
        (44, REST)]),
    "Hit": dict(length=30, what="jolts back stiffly with its eyes shut, arms flung up", poses=[
        (0, REST),
        (2, {"all": dict(f=-6), "upper": dict(sy=0.94, turn=-10), **SHUT, **arms(-22, 25)}),
        (5, {"all": dict(f=-8, d=-1), "upper": dict(sy=1.02), **SHUT, **arms(-28, 32)}),
        (9, {"all": dict(f=-6), "upper": dict(sy=0.96), **SHUT, **arms(-16, 20)}),
        (13, {"all": dict(f=-7), "upper": dict(sy=0.98), **SHUT, **arms(-22, 26)}),
        (17, {"all": dict(f=-4), **arms(-8, 10)}),
        (21, {"all": dict(f=-2), **arms(-3, 4)}),
        (25, REST)]),
    "Faint": dict(length=60, what="sways, then topples over like a felled tree and lies still", poses=[
        (0, REST),
        (5, {"upper": dict(sy=0.96), **SHUT, **arms(15, -15)}),
        (11, {"all": dict(turn=-5), **SHUT, **arms(20, -20)}),
        (15, {"all": dict(turn=5), **SHUT, **arms(20, -20)}),
        (19, {"all": dict(turn=20, d=-2), **SHUT, **arms(10, -25)}),
        (22, {"all": dict(turn=45, d=-10), **SHUT, **arms(0, -30)}),
        (25, {"all": dict(turn=70, d=-14), **SHUT, **arms(-40, -40), **feet(20, -15)}),
        (28, {"all": dict(turn=90, d=-12), **SHUT, **arms(-70, -60), **feet(40, -40)}),
        (31, {"all": dict(turn=90, d=-14), **SHUT, **arms(-80, -75), **feet(40, -40)}),
        (34, {"all": dict(turn=90, d=-12), **SHUT, **arms(-90, -90), **feet(40, -40)})]),
}
