SPRITE = "black2-white2/0166-ledian.spu"
# Ledian: a ladybug that hovers, four fists, wings under two wing cases. It attacks with a flying punch,
# is knocked back in the air with its fists thrown up, and drops out of the air to lie on its back.
GROUPS = {
    "head": dict(front=["head"], back=["atama"], pivot=dict(front=(4, -34), back=(-2, -33))),
    # "fore" is the foe's side in both views, "rear" the far side
    "arm-fu": dict(front=["arm-rue"], back=["hand-r1"], pivot=dict(front=(0, -27), back=(5, -26))),
    "arm-fl": dict(front=["arm-lshi"], back=["hand-r2"], pivot=dict(front=(-2, -22), back=(6, -23))),
    "arm-ru": dict(front=["arm-lue"], back=["hand-l1"], pivot=dict(front=(8, -27), back=(-7, -26))),
    "arm-rl": dict(front=["arm-rshi"], back=["hand-l2"], pivot=dict(front=(8, -24), back=(-7, -20))),
    "foot-f": dict(front=["foot-r"], back=["foot-r"], pivot=dict(front=(1, -19), back=(3, -17))),
    "foot-r": dict(front=["foot-l"], back=["foot-l"], pivot=dict(front=(7, -18), back=(-8, -15))),
    "case-f": dict(front=["hanekara-r"], back=["kara-r"], pivot=dict(front=(3, -30), back=(-6, -29))),
    "case-r": dict(front=["hanekara-l"], back=["kara-l"], pivot=dict(front=(5, -30), back=(-5, -29))),
    "wing-f": dict(front=["hane-r"], back=["hane-r"], pivot=dict(front=(2, -30), back=(-6, -29))),
    "wing-r": dict(front=["hane-l"], back=["hane-l"], pivot=dict(front=(7, -30), back=(-7, -29))),
}
SWAPS = {"eyes": dict(front=("head-overlay", {"open": "head-eyes-open", "closed": "head-eyes-closed"}),
                      back=("atama-overlay", {"open": "atama-eyes-open", "closed": "atama-eyes-closed"}))}

# a fore limb points at the foe: a positive turn swings it down, a negative one up. A rear limb is the other way round.
def arms(fu, fl, ru, rl): return {"arm-fu": dict(turn=fu), "arm-fl": dict(turn=fl), "arm-ru": dict(turn=ru), "arm-rl": dict(turn=rl)}
def feet(f, r): return {"foot-f": dict(turn=f), "foot-r": dict(turn=r)}
def wings(a): return {"case-f": dict(turn=-a), "case-r": dict(turn=a), "wing-f": dict(turn=-a), "wing-r": dict(turn=a)}   # positive: raised
REST = {}
SHUT = {"eyes": "closed"}

# on its back on the floor: the whole body turned a quarter away from the foe
def down(lift=0, limbs=0, w=-20):
    return {"all": dict(front=dict(turn=-90, x=-25, y=-27 + lift), back=dict(turn=-90, x=25, y=-21 + lift)), **SHUT,
            **arms(limbs, limbs, 0, 0), **feet(limbs, limbs), **wings(w)}

MOVES = {
    "Attack": dict(length=48, what="draws a fist back, darts in and punches, flies back", poses=[
        (0, REST),
        (3, {"all": dict(f=-2, d=-1), **arms(-20, -10, 0, 0), **wings(10)}),
        (6, {"all": dict(f=-4, d=-2), "head": dict(f=-1), **arms(-45, -25, 10, 10), **wings(20), **feet(10, 10)}),
        (13, {"all": dict(f=-5, d=-3), "head": dict(f=-1), **arms(-60, -35, 15, 15), **wings(28), **feet(15, 15)}),
        (16, {"all": dict(f=4, d=-1), **arms(0, -20, -20, -15), **wings(-10), **feet(-25, -25)}),
        (19, {"all": dict(f=13), "head": dict(f=1), "arm-fu": dict(turn=25, f=3), "arm-fl": dict(turn=-15), "arm-ru": dict(turn=-30), "arm-rl": dict(turn=-20), **wings(-20), **feet(-35, -35)}),
        (25, {"all": dict(f=12), "head": dict(f=1), "arm-fu": dict(turn=20, f=2), "arm-fl": dict(turn=-10), "arm-ru": dict(turn=-20), "arm-rl": dict(turn=-15), **wings(-10), **feet(-20, -20)}),
        (30, {"all": dict(f=7, d=-2), **arms(5, 0, -10, -5), **wings(15), **feet(10, 10)}),
        (35, {"all": dict(f=2, d=-2), **wings(20), **feet(10, 10)}),
        (39, {"all": dict(d=-1), **wings(8)}),
        (43, REST)]),
    "Hit": dict(length=30, what="knocked back in the air, eyes shut, fists thrown up", poses=[
        (0, REST),
        (2, {"all": dict(f=-4, d=-1), "head": dict(f=-1), **SHUT, **arms(-25, -20, 25, 20), **wings(15)}),
        (5, {"all": dict(f=-8, d=-3), "head": dict(f=-2), **SHUT, **arms(-50, -40, 45, 40), **wings(30), **feet(25, 25)}),
        (9, {"all": dict(f=-7, d=-1), "head": dict(f=-2), **SHUT, **arms(-40, -30, 35, 30), **wings(20), **feet(15, 15)}),
        (13, {"all": dict(f=-7, d=1), "head": dict(f=-1), **SHUT, **arms(-25, -20, 25, 20), **wings(-10), **feet(10, 10)}),
        (17, {"all": dict(f=-5), **SHUT, **arms(-15, -10, 15, 10), **wings(10)}),
        (21, {"all": dict(f=-2, d=-1), **arms(-5, 0, 5, 0), **wings(15)}),
        (26, REST)]),
    "Faint": dict(length=60, what="wings give out, it drops to the floor and tips over onto its back", poses=[
        (0, REST),
        (4, {"all": dict(d=-2), **SHUT, **wings(20), **arms(-15, -10, 15, 10)}),
        (9, {"all": dict(d=1), "head": dict(d=1), **SHUT, **wings(-10), **arms(15, 15, -15, -15)}),
        (14, {"all": dict(d=-1), "head": dict(d=1), **SHUT, **wings(15), **arms(20, 20, -20, -20)}),
        (19, {"all": dict(d=3), "head": dict(d=2), **SHUT, **wings(-25), **arms(30, 30, -30, -30), **feet(10, -10)}),
        (22, {"all": dict(d=8), "head": dict(d=1), **SHUT, **wings(30), **arms(-30, -20, 30, 20), **feet(-10, 10)}),
        (25, {"all": dict(d=9), "head": dict(d=3), **SHUT, **wings(-25), **arms(35, 35, -35, -35)}),
        (30, {"all": dict(front=dict(turn=-30, x=-4, y=6), back=dict(turn=-30, x=4, y=7)), **SHUT, **wings(-25), **arms(0, 0, -20, -20)}),
        (33, {"all": dict(front=dict(turn=-62, x=-14, y=-8), back=dict(turn=-62, x=14, y=-5)), **SHUT, **wings(-10), **arms(-30, -30, 0, 0)}),
        (36, down(0, -30, 10)),
        (39, down(-3, -40, 20)),
        (42, down(0, -10, -10)),
        (48, down(0, 25, -25))]),
}
