SPRITE = "black2-white2/0041-zubat.spu"
# Zubat: a small eyeless bat that hovers. It swoops in and bites, is knocked back in the air, and drops to the floor.
PIVOT = dict(front=(-1, -39), back=(6, -40))        # the middle of the body: it has no feet on the floor
GROUPS = {
    "wing-r": dict(front=["wing-r"], back=["wing-r"], pivot=dict(front=(-1, -42), back=(11, -38))),
    "wing-l": dict(front=["wing-l"], back=["wing-l"], pivot=dict(front=(-3, -43), back=(3, -43))),
    "top": dict(front=["mouse2"], back=["mouth-t"], pivot=dict(front=(-5, -40), back=(14, -36))),
    "jaw": dict(front=["mouse"], back=["mouth-b"], pivot=dict(front=(-2, -37), back=(7, -38))),
    "ear-r": dict(front=["mimi-r"], back=["ear-r"], pivot=dict(front=(-9, -43), back=(17, -42))),
    "ear-l": dict(front=["mimi"], back=["ear-l"], pivot=dict(front=(-13, -41), back=(12, -46))),
    "tail": dict(front=["tail"], back=["tail"], pivot=dict(front=(5, -38), back=(1, -39))),
}
# each wing has a raised drawing (the rest) and a lowered one: the flap
SWAPS = {"wr": dict(front=("wing-r", {"up": "wing-r", "down": "wing-r-2"}), back=("wing-r", {"up": "wing-r", "down": "wing-r-2"})),
         "wl": dict(front=("wing-l", {"up": "wing-l", "down": "wing-l-2"}), back=("wing-l", {"up": "wing-l", "down": "wing-l-2"}))}
UP = {"wr": "up", "wl": "up"}
DOWN = {"wr": "down", "wl": "down"}
# the mouth as the Idle opens it
OPEN = {"top": dict(front=dict(rot=20, x=-2), back=dict(y=-2)), "jaw": dict(front=dict(rot=-20, x=-2), back=dict(y=-1))}
def ears(a): return {"ear-r": dict(turn=a), "ear-l": dict(turn=a)}
def wings(a, b=None): return {"wing-r": dict(turn=a), "wing-l": dict(turn=a if b is None else b)}
def at(f=0, d=0, turn=0, **k): return {"all": dict(f=f, d=d, turn=turn, **k)}
REST = {}
# wings trailing above a falling body, and wings and tail spread flat on the floor
TRAIL = {"wing-r": dict(front=dict(rot=-15), back=dict(rot=-10)), "wing-l": dict(front=dict(rot=15), back=dict(rot=20))}
def flat(k=1.0): return {"wing-r": dict(front=dict(rot=42 * k), back=dict(rot=85 * k)), "wing-l": dict(front=dict(rot=-50 * k), back=dict(rot=-50 * k)),
                         "tail": dict(front=dict(rot=4 * k), back=dict(rot=28 * k))}
# on the floor: slid a little back from where it hovered, so the spread wings stay in the picture
def floor(d, **k): return {"all": dict(front=dict(x=1, y=d, **k), back=dict(x=-6, y=d, **k))}

MOVES = {
    "Attack": dict(length=46, what="flaps up and back, swoops down onto the foe and bites, flaps home", poses=[
        (0, REST), (3, {**DOWN, **at(-2, 1)}),
        (6, {**at(-4, -3), **ears(-15), "tail": dict(turn=-10)}),
        (9, {**DOWN, **at(-5, -4), **OPEN, **ears(-20), "tail": dict(turn=-10)}),
        (12, {**at(-6, -7), **OPEN, **ears(-25), **wings(-15), "tail": dict(turn=-18)}),
        (17, {**at(2, -3, 10), **OPEN, **ears(-30), **wings(-28), "tail": dict(turn=15)}),
        (19, {**at(9, 0, 10), **OPEN, **ears(-30), **wings(-28), "tail": dict(turn=15)}),
        (21, {**DOWN, **at(13, 1), **ears(10), "tail": dict(turn=20)}),
        (27, {**at(11, -1), "tail": dict(turn=8)}),
        (31, {**DOWN, **at(7, 0)}), (34, {**at(4, -2)}), (37, {**DOWN, **at(2, 0)}), (40, REST)]),
    "Hit": dict(length=26, what="knocked back in the air with a cry, wings and ears thrown back, flaps to recover", poses=[
        (0, REST), (2, {**at(-5, -1, -12), **OPEN, **ears(-30), **wings(-25), "tail": dict(turn=20)}),
        (5, {**at(-8, -2, -16), **OPEN, **ears(-38), **wings(-35), "tail": dict(turn=28)}),
        (8, {**DOWN, **at(-7, 0), **OPEN, **ears(-15)}),
        (11, {**at(-6, -2), **ears(-10)}), (14, {**DOWN, **at(-4, 0)}), (17, {**at(-2, -1)}), (20, REST)]),
    "Faint": dict(length=56, what="flaps weakly, tips nose down, drops to the floor and lies with its wings spread flat", poses=[
        (0, REST), (4, {**DOWN, **at(0, 2), **ears(-15)}),
        (8, {**at(0, -1), **OPEN, **ears(-20)}),
        (12, {**DOWN, **at(0, 4), **OPEN, **ears(-30), "tail": dict(turn=-15)}),
        (17, {**at(1, 6, 15), **OPEN, **TRAIL, **ears(-35), "tail": dict(turn=15)}),
        (21, {**at(1, 14, 25), **OPEN, **TRAIL, **ears(-40), "tail": dict(turn=25)}),
        (24, {**at(0, 23, 25), **OPEN, **TRAIL, **ears(-40), "tail": dict(turn=25)}),
        (27, {**floor(31, sy=0.8), **flat(0.4), **ears(-20), "tail": dict(turn=20)}),
        (30, {**floor(28), **flat(0.75), **ears(-35)}),
        (33, {**floor(31), **flat(), **ears(-50)}),
        (38, {**floor(31), **flat(1.08), **ears(-60)})]),
}
