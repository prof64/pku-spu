SPRITE = "black2-white2/0148-dragonair.spu"
# Dragonair: a long serpent, neck held tall above a coil on the floor, the beaded tail raised on its foe side.
# It rears up tall and whips its horned head down at the foe, throws its head back when struck, and goes
# limp: the neck drops forward to the floor, head down at its end, the tail sagging.
GROUPS = {
    # the tall neck with the head on it: turns about where it leaves the coil
    "neck": dict(front=["neck", "head", "wing-l", "wing-r"], back=["kubi", "atama", "mimi-l", "mimi-r"],
                 pivot=dict(front=(2, -21), back=(0, -20))),
    # the head rides the top of the neck; it is turned back the other way so its pixels stay whole
    "head": dict(front=["head", "wing-l", "wing-r"], back=["atama", "mimi-l", "mimi-r"],
                 pivot=dict(front=(1, -44), back=(0, -44)), parent="neck"),
    # its left head-wing (the one on the right of the front view) and its right one
    "wing-a": dict(front=["wing-r"], back=["mimi-l"], pivot=dict(front=(9, -53), back=(-9, -54)), parent="head"),
    "wing-b": dict(front=["wing-l"], back=["mimi-r"], pivot=dict(front=(-2, -54), back=(0, -53)), parent="head"),
    "tail": dict(front=["tail"], back=["o"], pivot=dict(front=(-4, -13), back=(2, -6))),
}
# the back view shows no face
SWAPS = {"eyes": dict(front=("head-overlay", {"open": "head-eyes-open", "closed": "head-eyes-closed"}))}

def neck(a, sy=1.0, **head):
    """The neck leaning a degrees toward the foe, the head kept level on top of it."""
    return {"neck": dict(turn=a, sy=sy), "head": dict(turn=-a, **head)}
def wings(a): return {"wing-a": dict(turn=a), "wing-b": dict(turn=a)}
# the back view's tail piece runs under the body before it rises, so it turns less there
def tail(a, b=0.3): return {"tail": dict(front=dict(turn=a), back=dict(turn=b * a))}
SHUT = {"eyes": "closed"}
REST = {}
# limp: the neck a quarter turn forward and dropped to the floor, the head level beyond its end, chin down.
# The head rides the turned neck, so its own x is toward the floor and its y is out along the neck.
def flat(lift=0, t=60, w=-15):
    return {"all": dict(f=-2),
            "neck": dict(front=dict(turn=90, sy=0.9, d=12), back=dict(turn=90, sy=1.0, d=8)),
            "head": dict(front=dict(turn=-90, x=-(4 + lift), y=-6 / 0.9), back=dict(turn=-90, x=1 + lift, y=-8)),
            **wings(w), **tail(t, 0.2), **SHUT}
def falling(a, sy, drop, t):
    return {"all": dict(f=-a / 45), "neck": dict(turn=a, sy=sy, d=drop), "head": dict(turn=-a), **wings(-25), **tail(t, 0.2), **SHUT}

MOVES = {
    "Attack": dict(length=52, what="rears up tall, whips its horned head down at the foe, draws back", poses=[
        (0, REST),
        (3, {**neck(-5, 1.03), **wings(-8), **tail(-4)}),
        (7, {"all": dict(f=-2), **neck(-11, 1.07), **wings(-16), **tail(-9)}),
        (14, {"all": dict(f=-3), **neck(-14, 1.1, d=-1), **wings(-22), **tail(-12)}),
        (18, {"all": dict(f=4), **neck(10, 1.06), **wings(-30), **tail(4)}),
        (20, {"all": dict(f=10), **neck(27, 1.0, f=3, d=2), **wings(-38), **tail(14)}),
        (24, {"all": dict(f=11), **neck(25, 0.98, f=3, d=3), **wings(-20), **tail(10)}),
        (30, {"all": dict(f=10), **neck(21, 0.99, f=2, d=2), **wings(-6), **tail(6)}),
        (35, {"all": dict(f=5), **neck(9), **wings(8), **tail(-3)}),
        (40, {"all": dict(f=1), **neck(-4, 1.02), **wings(4)}),
        (45, REST)]),
    "Hit": dict(length=30, what="head thrown back with its eyes shut, head-wings flattened, then steadies", poses=[
        (0, REST),
        (2, {"all": dict(f=-4), **neck(-12), **SHUT, **wings(-25), **tail(-8)}),
        (5, {"all": dict(f=-7), **neck(-20, 0.94), **SHUT, **wings(-40), **tail(-14)}),
        (9, {"all": dict(f=-6), **neck(-14, 0.97), **SHUT, **wings(-28), **tail(-8)}),
        (13, {"all": dict(f=-7), **neck(-17, 0.95), **SHUT, **wings(-34), **tail(-11)}),
        (18, {"all": dict(f=-3), **neck(-8), **SHUT, **wings(-15), **tail(-5)}),
        (22, {"all": dict(f=-1), **neck(-3), **wings(-5)}),
        (26, REST)]),
    "Faint": dict(length=60, what="sways, goes limp, the neck drops forward to the floor and it lies still", poses=[
        (0, REST),
        (5, {**neck(-7), **SHUT, **wings(-12), **tail(4)}),
        (11, {**neck(5), **SHUT, **wings(-20), **tail(10)}),
        (17, {**neck(-9, 0.96), **SHUT, **wings(-28), **tail(16)}),
        (23, {**neck(6, 0.92), **SHUT, **wings(-35), **tail(22)}),
        (27, falling(30, 0.92, 3, 34)), (30, falling(60, 0.9, 7, 48)),
        (33, flat()),
        (36, flat(lift=-2, t=55, w=-25)),
        (40, flat())]),
}
