SPRITE = "black2-white2/0145-zapdos.spu"
# Zapdos: a spiky thunderbird that hovers. It attacks with a drill peck (rises back with its wings up, then
# darts beak first with the wings swept down), is knocked back in the air when struck, and faints by
# dropping out of the air onto the floor with its wings limp.
# The wings are named by the side of the screen they are on (the same side in both views), so a flap is
# one number: up for both.
GROUPS = {
    "wl": dict(front=["hane04", "hane03"], back=["hane-l1", "hane-l2"], pivot=dict(front=(-2, -51), back=(-6, -50))),
    "wr": dict(front=["hane01", "hane02", "kage"], back=["hane-r1", "hane-r2"], pivot=dict(front=(3, -51), back=(-2, -49))),
    "head": dict(front=["atama"], back=["atama"], pivot=dict(front=(-2, -50), back=(-2, -53))),
    "tail": dict(front=["o"], back=["o"], pivot=dict(front=(4, -38), back=(-6, -40))),
    # the leg on the foe's side, and the other one
    "legf": dict(front=["asi2"], back=["asi-r"], pivot=dict(front=(1, -37), back=(-3, -41))),
    "legb": dict(front=["asi1"], back=["asi-l"], pivot=dict(front=(8, -39), back=(-10, -42))),
}
SWAPS = {"eyes": dict(front=("atama-overlay", {"open": "atama-eyes-open", "closed": "atama-eyes-closed"}))}

def flap(a, b=None, **more):
    """Both wings up by a degrees (down if negative); b for the right one if it differs."""
    return {"wl": dict(rot=a, **more), "wr": dict(rot=-(a if b is None else b), **more)}
def legs(a, b=None): return {"legf": dict(turn=a), "legb": dict(turn=a if b is None else b)}
REST = {}
SHUT = {"eyes": "closed"}

MOVES = {
    "Attack": dict(length=48, what="rises back with its wings up, then darts beak first, wings swept down", poses=[
        (0, REST),
        (3, {"all": dict(f=-2, d=-1), **flap(7), **legs(6)}),
        (6, {"all": dict(f=-5, d=-3), **flap(13), "head": dict(f=-1), **legs(12), "tail": dict(turn=8)}),
        (10, {"all": dict(f=-7, d=-4), **flap(16), "head": dict(f=-2), **legs(16), "tail": dict(turn=12)}),
        (16, {"all": dict(f=1, d=-2), **flap(-8), "head": dict(f=2), **legs(-6)}),
        (18, {"all": dict(f=8, d=0), **flap(-26), "head": dict(f=3), **legs(-18), "tail": dict(turn=-12)}),
        (20, {"all": dict(f=14, d=1), **flap(-36), "head": dict(f=4), **legs(-26), "tail": dict(turn=-18)}),
        (23, {"all": dict(f=13, d=1), **flap(-32), "head": dict(f=3), **legs(-22), "tail": dict(turn=-14)}),
        (28, {"all": dict(f=9, d=0), **flap(-14), "head": dict(f=1), **legs(-10), "tail": dict(turn=-6)}),
        (32, {"all": dict(f=4, d=-2), **flap(10), **legs(4)}),
        (36, {"all": dict(f=1, d=-1), **flap(5)}),
        (40, REST)]),
    "Hit": dict(length=30, what="knocked back in the air, eyes shut, wings thrown up", poses=[
        (0, REST),
        (2, {"all": dict(f=-5, d=-1), **flap(10), "head": dict(f=-2), **SHUT, **legs(14), "tail": dict(turn=10)}),
        (5, {"all": dict(f=-9, d=-1), **flap(16), "head": dict(f=-3), **SHUT, **legs(22), "tail": dict(turn=16)}),
        (8, {"all": dict(f=-7), **flap(6), "head": dict(f=-2), **SHUT, **legs(12), "tail": dict(turn=8)}),
        (11, {"all": dict(f=-8), **flap(12), "head": dict(f=-3), **SHUT, **legs(18), "tail": dict(turn=12)}),
        (15, {"all": dict(f=-5, d=1), **flap(-10), "head": dict(f=-1), **SHUT, **legs(6)}),
        (19, {"all": dict(f=-2, d=1), **flap(-5)}),
        (23, {"all": dict(f=-1), **flap(4)}),
        (26, REST)]),
    "Faint": dict(length=60, what="beats its wings weakly, drops out of the air and lies on the floor, wings limp", poses=[
        (0, REST),
        (4, {"all": dict(d=-2), **flap(8), "head": dict(d=1), **SHUT}),
        (9, {"all": dict(d=2), **flap(-14), "head": dict(d=2), **SHUT}),
        (14, {"all": dict(d=0), **flap(6), "head": dict(d=3), **SHUT, **legs(-6)}),
        (19, {"all": dict(d=5), **flap(16), "head": dict(d=3), **SHUT, **legs(-12), "tail": dict(turn=-8)}),
        (22, {"all": dict(d=11), **flap(19), "head": dict(d=2), **SHUT, **legs(-18), "tail": dict(turn=-14)}),
        (25, {"all": dict(d=18), **flap(19), "head": dict(d=2), **SHUT, **legs(-20), "tail": dict(turn=-16)}),
        (28, {"all": dict(d=24), **flap(4), "head": dict(d=5), **SHUT, "legf": dict(turn=20, d=-5), "legb": dict(turn=-25, d=-5)}),
        (31, {"all": dict(d=27), **flap(-22), "head": dict(d=8, f=1), **SHUT, "legf": dict(turn=30, d=-8), "legb": dict(turn=-35, d=-8), "tail": dict(turn=8, d=-4)}),
        (35, {"all": dict(d=25), **flap(-30), "head": dict(d=7, f=1), **SHUT, "legf": dict(turn=30, d=-6), "legb": dict(turn=-35, d=-6), "tail": dict(turn=6, d=-3)}),
        (40, {"all": dict(d=26), **flap(-36), "head": dict(d=8, f=2), **SHUT, "legf": dict(turn=30, d=-7), "legb": dict(turn=-35, d=-7), "tail": dict(turn=8, d=-4)})]),
}
