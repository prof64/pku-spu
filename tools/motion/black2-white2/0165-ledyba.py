SPRITE = "black2-white2/0165-ledyba.spu"
# Ledyba: a round ladybug on two small feet, six ball-tipped limbs. It attacks with a hopping tackle,
# flinches back with its limbs thrown up, and topples backward onto its shell with its legs in the air.
ARMS = ["l-arm01", "r-arm01", "l-arm02", "r-arm02"]
GROUPS = {
    # everything above the feet squashes about the feet
    "upper": dict(front=["body01", "head01", "mouth01"] + ARMS, back=["body01", "head01", "mouth01"] + ARMS,
                  pivot=dict(front=(1, -4), back=(2, -4))),
    "head": dict(front=["head01", "mouth01"], back=["head01", "mouth01"], pivot=dict(front=(0, -24), back=(4, -25)), parent="upper"),
    # the r limbs are on the foe's side in both views ("fore"), the l limbs on the far side ("rear")
    "arm-fu": dict(front=["r-arm01"], back=["r-arm01"], pivot=dict(front=(-11, -16), back=(16, -20)), parent="upper"),
    "arm-fl": dict(front=["r-arm02"], back=["r-arm02"], pivot=dict(front=(-10, -12), back=(13, -13)), parent="upper"),
    "arm-ru": dict(front=["l-arm01"], back=["l-arm01"], pivot=dict(front=(6, -15), back=(-4, -20)), parent="upper"),
    "arm-rl": dict(front=["l-arm02"], back=["l-arm02"], pivot=dict(front=(8, -11), back=(-7, -10)), parent="upper"),
    "leg-f": dict(front=["r-leg01"], back=["r-leg01"], pivot=dict(front=(-6, -7), back=(9, -8))),
    "leg-r": dict(front=["l-leg01"], back=["l-leg01"], pivot=dict(front=(7, -7), back=(-4, -8))),
}
SWAPS = {"eyes": dict(front=("head01-overlay", {"open": "head01-eyes-open", "closed": "head01-eyes-closed"}),
                      back=("head01-overlay", {"open": "head01-eyes-open", "closed": "head01-eyes-closed"}))}

# a fore limb points at the foe: a positive turn swings it down, a negative one up. A rear limb is the other way round.
def arms(fore, rear, low=None):
    lf, lr = (fore, rear) if low is None else low
    return {"arm-fu": dict(turn=fore), "arm-ru": dict(turn=rear), "arm-fl": dict(turn=lf), "arm-rl": dict(turn=lr)}
def legs(fore, rear): return {"leg-f": dict(turn=fore), "leg-r": dict(turn=rear)}
REST = {}
SHUT = {"eyes": "closed"}
UP = arms(-40, 40)            # every limb thrown up
BACK = arms(-30, -25)         # limbs trailing behind a lunge

# on its back: the whole body turned a quarter away from the foe; the rear limbs, now underneath, stick out along the floor
def down(lift=0, kick=0, fore=0, slide=0):
    return {"all": dict(front=dict(turn=-90, f=11 + slide, d=-20 + lift), back=dict(turn=-90, f=10 + slide, d=-9 + lift)), **SHUT,
            "arm-ru": dict(turn=-90), "arm-rl": dict(turn=-90), "arm-fu": dict(turn=fore), "arm-fl": dict(turn=fore), **legs(kick, kick)}

MOVES = {
    "Attack": dict(length=46, what="crouches, springs at the foe body first, hops back", poses=[
        (0, REST),
        (3, {"upper": dict(sy=0.94), **arms(-12, 12)}),
        (6, {"all": dict(f=-2), "upper": dict(sy=0.87), **arms(-30, 30)}),
        (13, {"all": dict(f=-3), "upper": dict(sy=0.82), "head": dict(d=1), **arms(-40, 40)}),
        (17, {"all": dict(f=5, d=-5), "upper": dict(sy=1.06), "head": dict(f=1), **BACK, **legs(-25, -25)}),
        (20, {"all": dict(f=12, d=-7), "upper": dict(sy=1.04), "head": dict(f=2), **arms(-45, -35), **legs(-35, -35)}),
        (24, {"all": dict(f=13, d=-3), "head": dict(f=2), **arms(-35, -30), **legs(-20, -20)}),
        (27, {"all": dict(f=12), "upper": dict(sy=0.88), **arms(15, -15)}),
        (31, {"all": dict(f=6, d=-4), **arms(10, -10), **legs(15, 15)}),
        (35, {"all": dict(f=1), "upper": dict(sy=0.93), **arms(-10, 10)}),
        (39, REST)]),
    "Hit": dict(length=28, what="knocked back with its eyes shut and limbs thrown up", poses=[
        (0, REST),
        (2, {"all": dict(f=-4, d=-1), "upper": dict(sy=0.94), "head": dict(f=-1), **SHUT, **arms(-30, 30)}),
        (5, {"all": dict(f=-7, d=-2), "upper": dict(sy=0.9), "head": dict(f=-2), **SHUT, **UP, **legs(20, 20)}),
        (9, {"all": dict(f=-6), "upper": dict(sy=0.92), "head": dict(f=-2), **SHUT, **arms(-50, 50)}),
        (13, {"all": dict(f=-6), "upper": dict(sy=0.96), "head": dict(f=-1), **SHUT, **arms(-30, 30)}),
        (17, {"all": dict(f=-3, d=-1), **SHUT, **arms(-15, 15)}),
        (20, {"all": dict(f=-1), "upper": dict(sy=0.96), **arms(8, -8)}),
        (24, REST)]),
    "Faint": dict(length=58, what="sags, topples backward onto its shell, legs kick in the air and go limp", poses=[
        (0, REST),
        (4, {"upper": dict(sy=0.95), "head": dict(d=1), **SHUT, **arms(15, -15)}),
        (10, {"upper": dict(sy=0.9), "head": dict(d=2), **SHUT, **arms(30, -30)}),
        (16, {"all": dict(turn=-12), "upper": dict(sy=0.96), **SHUT, **arms(-10, 10)}),
        (20, {"all": dict(front=dict(turn=-40, f=4, d=-6), back=dict(turn=-40, f=4, d=-3)), **SHUT, **arms(-30, 10)}),
        (23, {"all": dict(front=dict(turn=-68, f=8, d=-14), back=dict(turn=-68, f=8, d=-7)), **SHUT, **arms(-40, -40)}),
        (26, down(0, kick=-25, fore=-30)),
        (29, down(-3, kick=-35, fore=-40)),
        (32, down(0, kick=20, fore=10)),
        (37, down(0, kick=-15, fore=-15)),
        (42, down(0, kick=10, fore=15)),
        (48, down(0, kick=30, fore=35))]),
}
