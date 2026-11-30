SPRITE = "black2-white2/0151-mew.spu"
# Mew: a small kitten that floats in the air, long tail looped up behind it. It curls up, then darts at the foe paw
# first (Pound), is knocked back tumbling with its eyes shut, and when it faints it sags, drops out of the air and
# lands on its side on the floor, tail limp.
# It floats, so "all" turns and squashes about the middle of its body rather than about the floor.
PIVOT = dict(front=(-1, -36), back=(1, -36))
GROUPS = {
    "head": dict(front=["head"], back=["atama"], pivot=dict(front=(-6, -40), back=(5, -41))),
    # the paw reaching toward the foe, and the other one
    "arm-fore": dict(front=["hand-l"], back=["ude-r"], pivot=dict(front=(-7, -38), back=(6, -39))),
    "arm-back": dict(front=["hand-r"], back=["ude-l"], pivot=dict(front=(-1, -39), back=(1, -40))),
    "leg-fore": dict(front=["foot-l"], back=["asi-r1", "asi-r2"], pivot=dict(front=(-5, -31), back=(2, -33))),
    "leg-back": dict(front=["foot-r"], back=["asi-l"], pivot=dict(front=(2, -34), back=(-5, -31))),
    # the tail from its root, then each stretch of the loop from the bend before it
    "tail": dict(front=["tail-a1", "tail-a2", "tail-a3", "tail-a4"], back=["o1", "o2", "o3", "o4"], pivot=dict(front=(5, -33), back=(-5, -34))),
    "tail-2": dict(front=["tail-a2", "tail-a3", "tail-a4"], back=["o2", "o3", "o4"], pivot=dict(front=(12, -48), back=(-11, -52)), parent="tail"),
    "tail-3": dict(front=["tail-a3", "tail-a4"], back=["o3", "o4"], pivot=dict(front=(25, -57), back=(-18, -61)), parent="tail-2"),
    "tail-4": dict(front=["tail-a4"], back=["o4"], pivot=dict(front=(29, -36), back=(-26, -38)), parent="tail-3"),
}
# the back view shows the back of its head, so only the front shuts its eyes
SWAPS = {"eyes": dict(front=("head-overlay", {"open": "head-eyes-open", "closed": "head-eyes-closed"}))}

def pv(front, back): return dict(front=front, back=back)
# the tail: positive swings it over toward the foe, negative lets it stream out behind
def tail(a, b=0, c=0, e=0): return {"tail": dict(turn=a), "tail-2": dict(turn=b), "tail-3": dict(turn=c), "tail-4": dict(turn=e)}
def arms(fore, back=0): return {"arm-fore": dict(turn=fore), "arm-back": dict(turn=back)}
# legs: positive swings them back away from the foe (tucked up under it), negative kicks them out toward the foe
def legs(fore, back=None): return {"leg-fore": dict(turn=fore), "leg-back": dict(turn=fore if back is None else back)}

REST = {}
SHUT = {"eyes": "closed"}

# fainting: it falls out of the air forward and lands on its side, head toward the foe: the body turned by `a`, dropped
# `d` (it lies on the floor at d=24, slid a little toward the foe so its tail fits in the frame), the head turned on
# with it until it lies flat on its cheek (a quarter turn in all), and the tail flopping down behind it onto the floor
# (k from 0 to 1, per stretch of it: still up, to laid out along the floor in a few loose waves; each view by its own
# numbers, the back view's tail being drawn differently)
def drop(a, d, k, head=0, fore=10, back=-40, leg=0, x=0):
    k = (k, k, k, k) if not isinstance(k, tuple) else k
    tf = [round(v * q) for v, q in zip((-170, 80, 124, 73), k)]; tb = [round(v * q) for v, q in zip((-182, 74, 133, 68), k)]
    return {"all": pv(dict(turn=a, d=d, x=-x), dict(turn=a, d=d, x=x)), "head": dict(turn=head), **SHUT, **arms(fore, back), **legs(leg),
            **{g: pv(dict(turn=f), dict(turn=b)) for g, f, b in zip(("tail", "tail-2", "tail-3", "tail-4"), tf, tb)}}

MOVES = {
    "Attack": dict(length=50, what="curls up and draws back, then darts at the foe paw first and floats back", poses=[
        (0, REST),
        (3, {"all": dict(f=-2, d=-1, sx=1.03, sy=0.97), **arms(-15, -8), **legs(10), **tail(-6)}),
        (6, {"all": dict(f=-5, d=-3, sx=1.03, sy=0.94), **SHUT, **arms(-35, -20), **legs(20), **tail(-14, -6)}),
        (12, {"all": dict(f=-7, d=-4, sx=1.04, sy=0.92), **SHUT, **arms(-40, -24), **legs(24), **tail(-18, -8, -4)}),
        (16, {"all": dict(f=5, d=-1, sx=0.97, sy=1.04), **arms(0, -10), **legs(20), **tail(-22, -8)}),
        (19, {"all": dict(f=13, sx=0.95, sy=1.06), **arms(18, 5), **legs(30), **tail(-26, -12, -6)}),
        (22, {"all": dict(f=14, d=1), **arms(22, 8), **legs(24), **tail(-10, -6)}),
        (28, {"all": dict(f=11), **arms(12), **legs(12), **tail(8, 6, 4)}),
        (33, {"all": dict(f=6, d=-1), **arms(4), **legs(4), **tail(4)}),
        (38, {"all": dict(f=2), **tail(-2)}), (43, REST)]),
    "Hit": dict(length=30, what="is knocked back tumbling, eyes shut, then rights itself", poses=[
        (0, REST),
        (2, {"all": dict(f=-7, d=-2, sx=0.94, sy=1.04), **SHUT, **arms(-30, -20), **legs(-20), **tail(18, 10, 6)}),
        (5, {"all": dict(f=-11, d=-3, sx=0.96, sy=1.02), **SHUT, **arms(-38, -26), **legs(-26), **tail(24, 14, 8)}),
        (9, {"all": dict(f=-9, d=-2), **SHUT, **arms(-24, -16), **legs(-14), **tail(10, 6)}),
        (13, {"all": dict(f=-10, d=-3), **SHUT, **arms(-30, -20), **legs(-18), **tail(16, 8, 4)}),
        (18, {"all": dict(f=-5, d=-1), **arms(-12, -8), **legs(-6), **tail(4)}),
        (22, {"all": dict(f=-2), **tail(-3)}), (26, REST)]),
    "Faint": dict(length=60, what="sags in the air, drops out of it and lands on its side on the floor, tail limp", poses=[
        (0, REST),
        (3, {"all": dict(f=-3, d=-2), **SHUT, **arms(-15, -10), **legs(-10), **tail(8, 4)}),
        (8, {"all": dict(d=3, sx=1.03, sy=0.96), "head": dict(d=1), **SHUT, **arms(25, 15), **legs(-15), **tail(-10, -6)}),
        (13, {"all": dict(d=6, sx=1.04, sy=0.95), "head": dict(d=2), **SHUT, **arms(35, 25), **legs(-20), **tail(-18, -10, 6)}),
        (18, {"all": dict(d=3), "head": dict(d=1), **SHUT, **arms(20, 10), **legs(-12), **tail(-6, -4)}),
        (21, {"all": dict(turn=20, d=12), **SHUT, **arms(-25, -20), **legs(-25), **tail(10, 6, 4)}),
        (24, {"all": dict(turn=40, d=19, f=2), "head": dict(turn=15), **SHUT, **arms(-30, -25), **legs(-20), **tail(15, 10, 6)}),
        (27, drop(55, 24, (0.35, 0.2, 0.1, 0.1), head=35, fore=0, back=-20, leg=-10, x=6)),
        (30, drop(55, 21, (0.6, 0.5, 0.4, 0.3), head=35, fore=-10, back=-50, leg=8, x=6)),
        (34, drop(55, 24, 1.0, head=35, fore=10, back=-65, leg=0, x=6)),
        (40, drop(55, 24, 1.0, head=35, fore=10, back=-75, leg=4, x=6))]),
}
