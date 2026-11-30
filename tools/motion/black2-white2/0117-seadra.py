SPRITE = "black2-white2/0117-seadra.spu"
# Seadra: a spiny seahorse resting on its coiled tail. It rears back and stabs forward with its snout, fins swept
# back; flinches with its fins thrown forward; and when it faints it topples over backward and lies still.
PIVOT = dict(front=(7, -2), back=(-11, -2))          # the bottom of the coil it rests on
GROUPS = {
    "head": dict(front=["head", "mouse1", "mouse2", "hear-r"], back=["head01", "mouth01", "ear01"],
                 pivot=dict(front=(0, -27), back=(-1, -27))),
    "snout": dict(front=["mouse1", "mouse2"], back=["mouth01"], pivot=dict(front=(-8, -24), back=(6, -26)), parent="head"),
    "fin-big": dict(front=["wing-r"], back=["l-wings01"], pivot=dict(front=(8, -28), back=(-6, -26))),
    "fin-small": dict(front=["wing-l"], back=["r-wings01"], pivot=dict(front=(4, -27), back=(0, -24))),
}
SWAPS = {"eyes": dict(front=("head-overlay", {"open": "head-eyes-open", "closed": "head-eyes-closed"}),
                      back=("head01-overlay", {"open": "head01-eyes-open", "closed": "head01-eyes-closed"}))}

REST = {}
SHUT = {"eyes": "closed"}
def fins(a, b=None): return {"fin-big": dict(turn=a), "fin-small": dict(turn=a if b is None else b)}
def snout(s): return {"snout": dict(sx=s)}
# on its back: the whole body a quarter turn away from the foe, lifted so it rests on the floor, the fins fallen flat
def down(extra=0, fin=90, small=0):
    return {"all": dict(front=dict(turn=-90, f=-2, d=-7 + extra), back=dict(turn=-90, f=-2, d=-9 + extra)), **SHUT, **fins(fin, small)}

MOVES = {
    "Attack": dict(length=50, what="rears back, then stabs forward with its snout", poses=[
        (0, REST),
        (3, {"all": dict(f=-2, sy=0.96), "head": dict(f=-1), **snout(0.9), **fins(8)}),
        (6, {"all": dict(f=-4, sy=0.92), "head": dict(f=-2, d=1), **snout(0.82), **fins(16)}),
        (14, {"all": dict(f=-5, sy=0.9), "head": dict(f=-3, d=1), **snout(0.78), **fins(20)}),
        (17, {"all": dict(f=4, d=-2, sy=1.04), "head": dict(f=2), **snout(1.15), **fins(-12)}),
        (19, {"all": dict(f=11, d=-2, sy=1.04), "head": dict(f=4), **snout(1.35), **fins(-25)}),
        (22, {"all": dict(f=12), "head": dict(f=4), **snout(1.25), **fins(-20)}),
        (28, {"all": dict(f=10, sy=0.96), "head": dict(f=2), **snout(1.1), **fins(-8)}),
        (33, {"all": dict(f=5, d=-1), "head": dict(f=1), **fins(6)}),
        (38, {"all": dict(f=1, sy=0.97), **fins(3)}),
        (42, REST)]),
    "Hit": dict(length=30, what="jolted back with its eyes shut, fins thrown forward", poses=[
        (0, REST),
        (2, {"all": dict(f=-5, turn=-6), "head": dict(f=-2), **SHUT, **snout(0.85), **fins(18)}),
        (5, {"all": dict(f=-8, turn=-10), "head": dict(f=-3), **SHUT, **snout(0.78), **fins(28)}),
        (8, {"all": dict(f=-6, turn=-5), "head": dict(f=-1), **SHUT, **snout(0.88), **fins(12)}),
        (12, {"all": dict(f=-7, turn=-8), "head": dict(f=-2), **SHUT, **snout(0.82), **fins(20)}),
        (18, {"all": dict(f=-3), "head": dict(f=-1), **fins(-6)}),
        (24, REST)]),
    "Faint": dict(length=60, what="sways, topples over backward and lies still", poses=[
        (0, REST),
        (5, {"all": dict(turn=-5), **SHUT, **fins(-6)}),
        (11, {"all": dict(turn=5), **SHUT, **fins(8)}),
        (17, {"all": dict(turn=-9, sy=0.96), **SHUT, **fins(-10), "head": dict(d=1)}),
        (23, {"all": dict(turn=-35, d=-3, f=-1), **SHUT, **fins(20, 10)}),
        (27, {"all": dict(turn=-65, d=-7, f=-2), **SHUT, **fins(50, 15)}),
        (31, down(-3, fin=75, small=10)), (35, down(0)), (38, down(-2)), (42, down(0))]),
}
