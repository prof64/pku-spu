SPRITE = "black2-white2/0046-paras.spu"
# Paras: a small crab-like bug with two mushrooms on its back. It hops in and slashes with both claws,
# is knocked back with its claws thrown up, and faints flipped over on its back, legs in the air.
PIVOT = dict(front=(8, 0), back=(0, 0))
GROUPS = {
    # the claw on the mon's right (screen left in front, screen right from behind), and the other one
    "claw-a": dict(front=["hand-l"], back=["hand-l"], pivot=dict(front=(-8, -19), back=(13, -17))),
    "claw-b": dict(front=["hand-r"], back=["hand-r"], pivot=dict(front=(14, -14), back=(-5, -9))),
    # the two mushrooms, each about where it sits on the shell
    "cap-a": dict(front=["kinoko1"], back=["kinoko-l"], pivot=dict(front=(-1, -26), back=(9, -21))),
    "cap-b": dict(front=["kinoko2"], back=["kinoko-r"], pivot=dict(front=(15, -23), back=(-8, -22))),
}
SWAPS = {"eyes": dict(front=("body2-overlay", {"open": "body2-eyes-open", "closed": "body2-eyes-closed"}))}

def claws(a, b=None): return {"claw-a": dict(turn=a), "claw-b": dict(turn=a if b is None else b)}
def caps(a): return {"cap-a": dict(turn=a), "cap-b": dict(turn=a)}
REST = {}
SHUT = {"eyes": "closed"}
# on its back: the whole bug turned over, lifted so the mushrooms rest on the floor
def over(turn, front, back, claw=0, f=-3):
    return {"all": dict(front=dict(turn=turn, d=front, f=f), back=dict(turn=turn, d=back, f=f)), **SHUT, **claws(claw)}

MOVES = {
    "Attack": dict(length=46, what="crouches, hops in with claws raised and slashes down, hops back", poses=[
        (0, REST),
        (3, {"all": dict(sy=0.94), **claws(8)}),
        (6, {"all": dict(sy=0.87, f=-2), **claws(18), **caps(-6)}),
        (13, {"all": dict(sy=0.84, f=-3), **claws(22), **caps(-8)}),
        (16, {"all": dict(f=4, d=-4, sy=1.04), **claws(-35)}),
        (19, {"all": dict(f=11, d=-5, sy=1.04), **claws(-60), **caps(8)}),
        (22, {"all": dict(f=12, sy=0.9), **claws(14), **caps(10)}),
        (27, {"all": dict(f=11, sy=0.95), **claws(6), **caps(-4)}),
        (32, {"all": dict(f=5, d=-3), **claws(-12)}),
        (37, {"all": dict(sy=0.94), **claws(4)}),
        (41, REST)]),
    "Hit": dict(length=30, what="knocked back with its eyes shut and claws thrown up, then steadies", poses=[
        (0, REST),
        (2, {"all": dict(f=-5, d=-2, sy=0.95), **SHUT, **claws(-30), **caps(-10)}),
        (5, {"all": dict(f=-8, sy=0.89), **SHUT, **claws(-45), **caps(-16)}),
        (9, {"all": dict(f=-7, sy=0.93), **SHUT, **claws(-28), **caps(-6)}),
        (13, {"all": dict(f=-8, sy=0.91), **SHUT, **claws(-36), **caps(-12)}),
        (17, {"all": dict(f=-4, sy=0.96), **SHUT, **claws(-14), **caps(-4)}),
        (22, {"all": dict(f=-1), **claws(-5)}),
        (26, REST)]),
    "Faint": dict(length=58, what="wobbles, its legs give, and it flips over onto its back and lies still", poses=[
        (0, REST),
        (5, {"all": dict(sy=0.93), **SHUT, **claws(8), **caps(-8)}),
        (11, {"all": dict(f=-1), **SHUT, **claws(-6), **caps(8)}),
        (17, {"all": dict(sy=0.86), **SHUT, **claws(12), **caps(-10)}),
        (23, over(-45, -12, -11, -15, f=-1)),
        (25, over(-90, -21, -19, -25, f=-2)),
        (27, over(-135, -31, -28, -30)),
        (29, over(-180, -39, -35, -25)),
        (32, over(-180, -36, -32, 20)),
        (36, over(-180, -38, -34, 5)),
        (40, over(-180, -36, -32, 22)),
        (46, over(-180, -36, -32, 34)),
        (51, over(-180, -36, -32, 24))]),
}
