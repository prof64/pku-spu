SPRITE = "black2-white2/0039-jigglypuff.spu"
# Jigglypuff: a balloon on two small feet. It crouches and bounces into the foe, is knocked back with a
# squash, and tips over backward onto its back with its feet toward the foe.
#
# Every part of this sprite is joined to a carrier part ("whole-sprite"). Moving "all" would move the
# carrier AND each part on it, twice over, so nothing here poses "all": the root is the group "body".
GROUPS = {
    "body": dict(front=["r-leg01", "l-leg01"], back=["r-leg01", "l-leg01"], pivot=dict(front=(3, 0), back=(2, 0))),
    # the ball and what grows on it; the feet stay on the floor when it squashes or leans
    "upper": dict(front=["mouth01", "l-arm01", "parts01", "l-ear01", "head01", "r-ear01", "r-arm01"],
                  back=["r-ear01", "head01", "parts01", "l-ear01", "r-arm01", "l-arm01"],
                  pivot=dict(front=(3, -5), back=(2, -5)), parent="body"),
    "ear-foe": dict(front=["r-ear01"], back=["r-ear01"], pivot=dict(front=(-8, -24), back=(9, -27)), parent="upper"),
    "ear-far": dict(front=["l-ear01"], back=["l-ear01"], pivot=dict(front=(11, -26), back=(-9, -25)), parent="upper"),
    "arm-foe": dict(front=["r-arm01"], back=["r-arm01"], pivot=dict(front=(-7, -13), back=(14, -17)), parent="upper"),
    "arm-far": dict(front=["l-arm01"], back=["l-arm01"], pivot=dict(front=(12, -15), back=(-7, -13)), parent="upper"),
}
SWAPS = {"eyes": dict(front=("head01-overlay", {"open": "head01-eyes-open", "closed": "head01-eyes-closed"})),
         "mouth": dict(front=("mouth01", {"shut": "mouth01", "open": "mouth01-2"}))}

def ears(a, b=None): return {"ear-foe": dict(turn=a), "ear-far": dict(turn=a if b is None else b)}
def arms(a, b): return {"arm-foe": dict(turn=a), "arm-far": dict(turn=b)}
REST = {}
SHUT = {"eyes": "closed"}
OUCH = {"eyes": "closed", "mouth": "open"}
YELL = {"mouth": "open"}
# on its back: the whole body turned a quarter away from the foe, lifted so its flank rests on the floor
def down(lift, ear=-30, flat=1.0, f=0):
    return {"body": dict(turn=-90, d=lift, f=f), "upper": dict(sx=flat), **SHUT, **ears(ear, -ear), **arms(-35, 35)}

MOVES = {
    "Attack": dict(length=48, what="crouches, bounces into the foe and squashes against it, bounces back", poses=[
        (0, REST),
        (3, {"upper": dict(sy=0.94), **ears(-10)}),
        (6, {"body": dict(f=-2), "upper": dict(sy=0.87, sx=1.06), **ears(-25), **arms(-30, 30)}),
        (13, {"body": dict(f=-3), "upper": dict(sy=0.82, sx=1.09), **ears(-30), **arms(-40, 40)}),
        (17, {"body": dict(f=4, d=-4), "upper": dict(sy=1.08, sx=0.96), **YELL, **ears(15), **arms(30, -20)}),
        (20, {"body": dict(f=11, d=-6), "upper": dict(sy=1.06, turn=8), **YELL, **ears(25), **arms(50, -30)}),
        (23, {"body": dict(f=12), "upper": dict(sy=0.86, sx=1.08), **YELL, **ears(10), **arms(40, -20)}),
        (28, {"body": dict(f=11), "upper": dict(sy=0.95), **ears(-5)}),
        (32, {"body": dict(f=5, d=-4), "upper": dict(sy=1.04), **ears(-12)}),
        (37, {"upper": dict(sy=0.92), **ears(-6)}),
        (41, REST)]),
    "Hit": dict(length=28, what="knocked back and squashed, eyes shut, then puffs back out", poses=[
        (0, REST),
        (2, {"body": dict(f=-4), "upper": dict(turn=-10, sy=0.93, sx=1.05), **OUCH, **ears(-30), **arms(-40, 40)}),
        (5, {"body": dict(f=-7, d=-2), "upper": dict(turn=-14, sy=0.9, sx=1.08), **OUCH, **ears(-40), **arms(-50, 50)}),
        (8, {"body": dict(f=-6), "upper": dict(sy=0.88, sx=1.1), **OUCH, **ears(-30), **arms(-40, 40)}),
        (12, {"body": dict(f=-5), "upper": dict(sy=1.03), **SHUT, **ears(-20), **arms(-20, 20)}),
        (16, {"body": dict(f=-3), "upper": dict(sy=0.96), **SHUT, **ears(-10)}),
        (20, {"body": dict(f=-1), **ears(-5)}),
        (24, REST)]),
    "Faint": dict(length=60, what="wobbles, tips over backward onto its back, sags and lies still", poses=[
        (0, REST),
        (5, {"upper": dict(turn=-6), **SHUT, **ears(-15)}),
        (11, {"upper": dict(turn=5), **SHUT, **ears(-25)}),
        (17, {"upper": dict(turn=-9, sy=0.95), **OUCH, **ears(-35)}),
        (23, {"body": dict(turn=-35, d=-3), **OUCH, **ears(-40), **arms(-30, 30)}),
        (27, {"body": dict(turn=-70, d=-9), **OUCH, **ears(-40), **arms(-45, 45)}),
        (31, down(-15, -40)),
        (35, down(-18, -35)),
        (39, down(-15, -30)),
        (44, down(-14, -25, flat=0.93)),
        (49, down(-13, -20, flat=0.86))]),
}
