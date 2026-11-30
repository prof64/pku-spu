SPRITE = "black2-white2/0129-magikarp.spu"
# Magikarp: a floating fish. It flops forward into a ram, is knocked back with its eyes shut,
# and faints by rolling over backward to land belly up on the floor.
GROUPS = {
    # the whole fish, about the middle of its body ("all" is left alone: the sprite's own root part follows it)
    "fish": dict(front=["hige2", "te2", "kuti2", "karada2", "ago2", "kanmuri2", "o2", "hige1"],
                 back=["tail02", "arm02", "r-parts02", "body02", "t-prats02", "b-parts02", "l-parts02"],
                 pivot=dict(front=(0, -33), back=(6, -40))),
    "tail": dict(front=["o2"], back=["tail02"], pivot=dict(front=(8, -38), back=(-7, -35)), parent="fish"),
    "fin": dict(front=["te2"], back=["arm02"], pivot=dict(front=(2, -32), back=(12, -36)), parent="fish"),
    "crown": dict(front=["kanmuri2"], back=["t-prats02"], pivot=dict(front=(-4, -45), back=(1, -51)), parent="fish"),
    "belly": dict(front=["ago2"], back=["b-parts02"], pivot=dict(front=(4, -24), back=(10, -29)), parent="fish"),
    "wn": dict(front=["hige2"], back=["r-parts02"], pivot=dict(front=(-5, -30), back=(20, -42)), parent="fish"),
    "wf": dict(front=["hige1"], back=["l-parts02"], pivot=dict(front=(-11, -28), back=(14, -38)), parent="fish"),
}
SWAPS = {"eyes": dict(front=("karada2-overlay", {"open": "karada2-eyes-open", "closed": "karada2-eyes-closed"}),
                      back=("body02-overlay", {"open": "body02-eyes-open", "closed": "body02-eyes-closed"}))}

def w(a, b=None): return {"wn": dict(turn=a), "wf": dict(turn=a if b is None else b)}
def fish(**k): return {"fish": dict(**k)}
REST = {}
SHUT = {"eyes": "closed"}

# belly up on the floor: turned right over and dropped until its back rests on the ground; the tail,
# the fins and the whiskers hang limp toward the floor
def up(drop, tail=15, wh=215, fin=15):
    return {"fish": dict(front=dict(turn=-180, f=-4, d=6 + drop), back=dict(turn=-180, f=-4, d=13 + drop)),
            **SHUT, "tail": dict(turn=tail), "fin": dict(turn=fin), "belly": dict(turn=-15),
            "wn": dict(front=dict(turn=wh), back=dict(turn=wh + 40)), "wf": dict(front=dict(turn=wh + 20), back=dict(turn=wh + 55))}

MOVES = {
    "Attack": dict(length=50, what="coils back, flops up and forward into a ram, flops back", poses=[
        (0, REST),
        (3, {**fish(f=-2, d=1, sx=0.96), "tail": dict(turn=10), **w(-8)}),
        (7, {**fish(f=-5, d=3, sx=0.9, sy=1.05), "tail": dict(turn=22), "fin": dict(turn=15), **w(-18), "crown": dict(turn=-8)}),
        (13, {**fish(f=-6, d=4, sx=0.87, sy=1.07), "tail": dict(turn=28), "fin": dict(turn=20), **w(-22), "crown": dict(turn=-10)}),
        (17, {**fish(f=2, d=-7, sx=1.06, sy=0.96), "tail": dict(turn=-18), "fin": dict(turn=-20), **w(25), "crown": dict(turn=8)}),
        (20, {**fish(f=9, d=-6, sx=1.1, sy=0.94), "tail": dict(turn=-28), "fin": dict(turn=-30), **w(40), "crown": dict(turn=12)}),
        (23, {**fish(f=13, d=-1, sx=0.9, sy=1.06), "tail": dict(turn=12), "fin": dict(turn=10), **w(-6)}),
        (29, {**fish(f=12, d=0, sx=0.95, sy=1.03), "tail": dict(turn=5), **w(6)}),
        (33, {**fish(f=7, d=-4), "tail": dict(turn=-12), **w(-14), "fin": dict(turn=-10)}),
        (37, {**fish(f=2, d=-2), "tail": dict(turn=8), **w(-6)}),
        (41, {**fish(d=1, sy=0.97), "tail": dict(turn=4)}),
        (45, REST)]),
    "Hit": dict(length=28, what="knocked back with its eyes shut, fins and whiskers flung forward", poses=[
        (0, REST),
        (2, {**fish(f=-5, d=-1, sx=0.9, sy=1.05), **SHUT, "tail": dict(turn=-20), "fin": dict(turn=-25), **w(-30), "crown": dict(turn=12)}),
        (5, {**fish(f=-8, d=-2, sx=0.88, sy=1.06), **SHUT, "tail": dict(turn=-28), "fin": dict(turn=-30), **w(-40), "crown": dict(turn=16)}),
        (9, {**fish(f=-6, d=-1, sx=0.95), **SHUT, "tail": dict(turn=-10), "fin": dict(turn=-12), **w(-18), "crown": dict(turn=6)}),
        (13, {**fish(f=-7, d=-2, sx=0.93), **SHUT, "tail": dict(turn=-16), "fin": dict(turn=-18), **w(-26), "crown": dict(turn=9)}),
        (17, {**fish(f=-4), **SHUT, "tail": dict(turn=8), **w(10)}),
        (21, {**fish(f=-1), "tail": dict(turn=3), **w(4)}),
        (24, REST)]),
    "Faint": dict(length=60, what="shudders, rolls over backward and drops belly up on the floor", poses=[
        (0, REST),
        (4, {**fish(f=-2, d=-2, sx=0.94), **SHUT, "tail": dict(turn=-15), **w(-20)}),
        (9, {**fish(f=-1, d=1), **SHUT, "tail": dict(turn=12), **w(10)}),
        (14, {**fish(f=-3, d=-3, sx=0.94), **SHUT, "tail": dict(turn=-18), **w(-22), "fin": dict(turn=-15)}),
        (19, {**fish(turn=-90, f=-3, d=-5), **SHUT, "tail": dict(turn=-10), **w(60), "fin": dict(turn=-20)}),
        (23, {"fish": dict(front=dict(turn=-180, f=-4, d=-3), back=dict(turn=-180, f=-4, d=0)), **SHUT, **w(170, 190), "tail": dict(turn=-12), "fin": dict(turn=-12)}),
        (27, up(0, tail=22, wh=225, fin=22)),
        (31, up(-3, tail=2, wh=200, fin=0)),
        (35, up(0, tail=20, wh=220, fin=20)),
        (40, up(0, tail=10, wh=212, fin=10)),
        (45, up(0))]),
}
