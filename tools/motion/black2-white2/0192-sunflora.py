SPRITE = "black2-white2/0192-sunflora.spu"
# Sunflora: a sunflower on two legs with a leaf for each arm. It attacks by crouching with its head and
# leaves pulled back, then hopping in head first and slamming both leaves down on the foe; it is knocked
# back with its head snapped back and leaves flung out when struck; when it faints it wilts, sways and
# topples over onto its side. Its eyes are drawn as happy arcs, open or shut, so the eye swap shows no change.
# The whole body turns about its hips when it falls.
PIVOT = dict(front=(0, -10), back=(-2, -10))
GROUPS = {
    # everything above the legs: squashes about the hips, the legs stay planted
    "upper": dict(front=["head", "body", "hand-l", "hand-r"], back=["head", "neck-a", "neck-b", "body", "hand-l", "hand-r"],
                  pivot=dict(front=(0, -10), back=(-2, -10))),
    # the flower head slides a little on its neck (it is too big to turn)
    "head": dict(front=["head"], back=["head"], pivot=dict(front=(-3, -20), back=(-5, -28)), parent="upper"),
    # the leaf arms, about the shoulders; the near one is on the foe's side
    "arm-near": dict(front=["hand-l"], back=["hand-r"], pivot=dict(front=(-4, -17), back=(1, -20)), parent="upper"),
    "arm-far": dict(front=["hand-r"], back=["hand-l"], pivot=dict(front=(0, -19), back=(-4, -21)), parent="upper"),
    # the legs, about the hips: the near one stands on the floor, the far one is kicked out to the side
    "leg-near": dict(front=["leg-l", "foot-l"], back=["leg-r", "foot-r"], pivot=dict(front=(-1, -11), back=(0, -11))),
    "leg-far": dict(front=["leg-r", "foot-r"], back=["leg-l", "foot-l"], pivot=dict(front=(2, -11), back=(-5, -12))),
}
SWAPS = {"eyes": dict(front=("head-overlay", {"open": "head-eyes-open", "closed": "head-eyes-closed"}))}

REST = {}
SHUT = {"eyes": "closed"}
def arms(near, far): return {"arm-near": dict(turn=near), "arm-far": dict(turn=far)}
def lowered(a): return arms(a, -a)               # both leaves swung down (negative: lifted)
def legs(near, far): return {"leg-near": dict(turn=near), "leg-far": dict(turn=far)}
# on its side, head away from the foe, resting on the floor (bounce: pixels up off it)
def lying(bounce=0): return {"all": dict(front=dict(turn=-90, d=1 + bounce), back=dict(turn=-90, d=-3 + bounce))}

MOVES = {
    "Attack": dict(length=50, what="crouches pulling its head and leaves back, hops in head first and slams its leaves down, hops back", poses=[
        (0, REST),
        (3, {"upper": dict(sy=0.96, f=-1), "head": dict(f=-1), **lowered(15)}),
        (6, {"upper": dict(sy=0.91, f=-2), "head": dict(f=-3, d=1), **SHUT, **lowered(35)}),
        (12, {"upper": dict(sy=0.89, f=-2), "head": dict(f=-4, d=1), **SHUT, **lowered(45)}),
        (15, {"all": dict(f=5, d=-5), "upper": dict(sy=1.08), "head": dict(f=2), **lowered(-8), **legs(-15, -15)}),
        (18, {"all": dict(f=10, d=-3), "upper": dict(sy=1.04), "head": dict(f=4), **lowered(10), **legs(-8, -8)}),
        (21, {"all": dict(f=12), "upper": dict(sy=0.92), "head": dict(f=4), **lowered(48)}),
        (26, {"all": dict(f=12), "upper": dict(sy=0.96), "head": dict(f=3), **lowered(42)}),
        (31, {"all": dict(f=7, d=-3), "upper": dict(sy=1.02), "head": dict(f=1), **lowered(20), **legs(6, 6)}),
        (35, {"all": dict(f=2), "upper": dict(sy=0.95), **lowered(8)}),
        (40, {"upper": dict(sy=0.98), **lowered(3)}),
        (44, REST)]),
    "Hit": dict(length=30, what="knocked back with its eyes shut, head snapped back and leaves flung out, then steadies", poses=[
        (0, REST),
        (2, {"all": dict(f=-5, d=-2), "upper": dict(sy=0.94), "head": dict(f=-3), **SHUT, **lowered(30), **legs(10, 10)}),
        (5, {"all": dict(f=-7), "upper": dict(sy=0.92), "head": dict(f=-4), **SHUT, **lowered(38), **legs(5, 5)}),
        (9, {"all": dict(f=-6), "upper": dict(sy=0.97), "head": dict(f=-2), **SHUT, **lowered(18)}),
        (13, {"all": dict(f=-5), "upper": dict(sy=0.94), "head": dict(f=-3), **SHUT, **lowered(26)}),
        (17, {"all": dict(f=-3), "upper": dict(sy=0.98), "head": dict(f=-1), **lowered(10)}),
        (21, {"all": dict(f=-1), **lowered(3)}),
        (25, REST)]),
    "Faint": dict(length=62, what="wilts with its leaves hanging, sways, then topples over onto its side and lies still", poses=[
        (0, REST),
        (5, {"upper": dict(sy=0.97), "head": dict(d=1), **SHUT, **lowered(20)}),
        (10, {"all": dict(f=-2), "head": dict(f=-1, d=2), **SHUT, **lowered(35)}),
        (15, {"all": dict(f=1), "head": dict(f=1, d=2), **SHUT, **lowered(45)}),
        (20, {"upper": dict(sy=0.9), "head": dict(d=3), **SHUT, **lowered(55), **legs(0, -3)}),
        (25, {"all": dict(front=dict(turn=-30, d=-6), back=dict(turn=-30, d=-3)), "head": dict(d=2), **SHUT, **arms(60, -30), **legs(25, -30)}),
        (28, {"all": dict(front=dict(turn=-60, d=-4), back=dict(turn=-60, d=-1)), **SHUT, **arms(70, 0), **legs(45, -45)}),
        # on its side, head away from the foe: it lands, bounces, and its leaves and legs flop down as it lies still
        (31, {**lying(), **SHUT, **arms(85, 45), **legs(68, -59)}),
        (34, {**lying(-2), **SHUT, **arms(95, 45), **legs(74, -64)}),
        (38, {**lying(), **SHUT, **arms(90, 45), **legs(70, -60)})]),
}
