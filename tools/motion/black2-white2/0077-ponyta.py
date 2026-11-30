SPRITE = "black2-white2/0077-ponyta.spu"
# Ponyta: a fire foal on four thin legs. It rears up on its hind legs, paws the air and slams its
# front hooves down at the foe; shies back with its head thrown up when struck; and when it faints
# its legs fold under it, its belly meets the floor, and its neck and head drop down in front of it.
# Legs are named by the foal's own side (L, R): the front view shows its left flank, the back view its right.
GROUPS = {
    # the trunk with its flames, turning about the hips; neck, head, tail and front legs hang off it
    "body": dict(front=["karada", "senaka", "asinohi"], back=["body", "fire-senaka", "fire-ashi"],
                 pivot=dict(front=(13, -24), back=(-8, -24))),
    "neck": dict(front=["kubi"], back=["neck"], pivot=dict(front=(0, -29), back=(5, -31)), parent="body"),
    "head": dict(front=["atama", "mimi"], back=["head", "ear"], pivot=dict(front=(-4, -42), back=(10, -42)), parent="neck"),
    "tail": dict(front=["sipo"], back=["tail"], pivot=dict(front=(15, -31), back=(-10, -30)), parent="body"),
    # front legs: upper from the shoulder, lower from the knee
    "fore-L": dict(front=["mae02"], back=["leg-fl"], pivot=dict(front=(-1, -21), back=(3, -20)), parent="body"),
    "fore-L-low": dict(front=["mae02-2"], back=["foot-fl"], pivot=dict(front=(0, -10), back=(3, -13)), parent="fore-L"),
    "fore-R": dict(front=["mae01-2"], back=["leg-fr"], pivot=dict(front=(-6, -22), back=(9, -22)), parent="body"),
    "fore-R-low": dict(front=["mae01"], back=["foot-fr"], pivot=dict(front=(-5, -13), back=(10, -13)), parent="fore-R"),
    # the hips carry the hind legs down with the rump without turning them: the hind hooves stay put
    "hips": dict(front=[], back=[], pivot=dict(front=(13, -24), back=(-8, -24))),
    "hind-L": dict(front=["usiro01"], back=["leg-bl"], pivot=dict(front=(14, -23), back=(-13, -21)), parent="hips"),
    "hind-L-low": dict(front=["usiro01-2"], back=["foot-bl"], pivot=dict(front=(15, -13), back=(-12, -11)), parent="hind-L"),
    "hind-R": dict(front=["usiro02"], back=["leg-br"], pivot=dict(front=(8, -22), back=(-5, -22)), parent="hips"),
    "hind-R-low": dict(front=[], back=["foot-br"], pivot=dict(front=(8, -12), back=(-4, -10)), parent="hind-R"),
}
SWAPS = {"eyes": dict(front=("atama-overlay", {"open": "atama-eyes-open", "closed": "atama-eyes-closed"}),
                      back=("head-overlay", {"open": "head-eyes-open", "closed": "head-eyes-closed"}))}

REST = {}
SHUT = {"eyes": "closed"}

def rear(a, neck=0, level=True):
    """The trunk turned up about the hips by `a`, the neck bent `neck` more, the head kept level."""
    return {"body": dict(turn=-a), "neck": dict(turn=neck), "head": dict(turn=(a - neck) if level else 0)}
def fore(L, R):
    """Front legs: (upper, lower) each; the upper swings forward (negative), the lower folds back under it."""
    return {"fore-L": dict(turn=L[0]), "fore-L-low": dict(turn=L[1]), "fore-R": dict(turn=R[0]), "fore-R-low": dict(turn=R[1])}
def tail(a): return {"tail": dict(turn=a)}

# how far the legs have folded for the trunk to come down d pixels (front view; the back view's legs are longer)
FOLD = {0: (0, 0), 3: (-22, 45), 6: (-38, 80), 9: (-54, 112), 12: (-80, 170)}
def sink(d, tilt=0, neck=0, stretch=None):
    """The trunk lowered on folding legs, nose-down by `tilt`; the neck dropped by `neck`, the head kept level."""
    up, low = FOLD[d]
    back = round(d * 16 / 12)
    p = {"body": dict(front=dict(d=d, turn=tilt), back=dict(d=back, turn=tilt)),
         "hips": dict(front=dict(d=d), back=dict(d=back)),
         "neck": dict(turn=neck), "head": dict(turn=-neck - tilt),
         "fore-L": dict(turn=up - tilt), "fore-L-low": dict(turn=low if stretch is None else stretch),
         "fore-R": dict(turn=up - tilt), "fore-R-low": dict(turn=low),
         "hind-L": dict(turn=up), "hind-L-low": dict(turn=low),
         # the right hind leg is one drawing in the front view: it shortens there, and folds in the back view
         "hind-R": dict(front=dict(sy=1 - 0.6 * d / 12), back=dict(turn=up)), "hind-R-low": dict(turn=low)}
    return p

MOVES = {
    # lengths: the flames keep the Idle's flicker, and only from tick 36 do they look as they do at rest
    "Attack": dict(length=44, what="rears up on its hind legs, paws the air, and slams its front hooves down at the foe", poses=[
        (0, REST),
        (3, {"all": dict(f=-1), "neck": dict(turn=8), "head": dict(turn=-8), **tail(-8)}),
        (6, {"all": dict(f=-2), **rear(10, -4), **fore((-18, 35), (-10, 20)), **tail(10)}),
        (9, {"all": dict(f=-3), **rear(22, -10), **fore((-45, 90), (-25, 60)), **tail(22)}),
        (13, {"all": dict(f=-3), **rear(26, -12), **fore((-25, 60), (-55, 100)), **tail(28)}),
        (16, {"all": dict(f=-3), **rear(24, -10), **fore((-55, 100), (-25, 55)), **tail(24)}),
        (19, {"all": dict(f=4, d=-2), **rear(10, 0), **fore((-50, 40), (-40, 30)), **tail(-10)}),
        (21, {"all": dict(f=11), **rear(-6, 10), **tail(-30)}),
        (24, {"all": dict(f=12), **rear(-8, 14), **tail(-36)}),
        (28, {"all": dict(f=10), **rear(0, 6), **tail(-14)}),
        (32, {"all": dict(f=6, d=-1), **fore((-12, 24), (0, 0)), **tail(6)}),
        (36, {"all": dict(f=2), **fore((0, 0), (-12, 24))}),
        (39, REST)]),
    "Hit": dict(length=37, what="shies back with its head thrown up and its eyes shut, a front hoof off the floor", poses=[
        (0, REST),
        (2, {"all": dict(f=-5), **rear(8, -14), **fore((-25, 50), (0, 0)), **SHUT, **tail(18)}),
        (5, {"all": dict(f=-9), **rear(13, -24), **fore((-48, 90), (-14, 28)), **SHUT, **tail(32)}),
        (9, {"all": dict(f=-8), **rear(0, -16), **fore((-30, 60), (0, 0)), **SHUT, **tail(16)}),
        (13, {"all": dict(f=-9), **rear(0, -22), **fore((-36, 70), (0, 0)), **SHUT, **tail(24)}),
        (17, {"all": dict(f=-8), **rear(0, -14), **fore((-20, 40), (0, 0)), **SHUT, **tail(12)}),
        (22, {"all": dict(f=-5), **rear(0, -6), **tail(4)}),
        (26, {"all": dict(f=-2, d=-1)}),
        (30, REST)]),
    "Faint": dict(length=60, what="sways, its legs fold under it, its belly meets the floor and its head drops down in front of it", poses=[
        (0, REST),
        (5, {"all": dict(f=-2), "neck": dict(turn=-8), "head": dict(turn=8), **SHUT, **tail(8)}),
        (11, {"all": dict(f=1), **sink(0, 0, 10), **SHUT, **tail(-6)}),
        (16, {**sink(3, 0, 16), **SHUT, **tail(-10)}),
        (20, {**sink(6, 8, 20), **SHUT, **tail(-14)}),
        (23, {**sink(9, 6, 28), **SHUT, **tail(-20)}),
        (26, {**sink(12, 0, 40, stretch=20), **SHUT, **tail(-26)}),
        (30, {**sink(12, 0, 66, stretch=0), **SHUT, **tail(-32)}),
        (33, {**sink(12, 0, 90, stretch=0), **SHUT, **tail(-38)}),
        (37, {**sink(12, 0, 78, stretch=0), **SHUT, **tail(-34)}),
        (41, {**sink(12, 0, 90, stretch=0), **SHUT, **tail(-38)})]),
}
