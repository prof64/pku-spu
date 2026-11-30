SPRITE = "black2-white2/0147-dratini.spu"
# Dratini: a small serpent, neck raised from a coil on the floor, tail tip lifted on its foe side. It draws its
# head back and lunges with a headbutt, flinches its head away when struck, and goes limp: the neck falls
# flat behind it, chin on the floor, the tail tip dropped.
GROUPS = {
    # the raised neck with the head on it: turns about where it leaves the coil
    "neck": dict(front=["karada03", "atama", "mimi01", "mimi02"], back=["body01", "head01", "l-ear01", "r-ear01"],
                 pivot=dict(front=(7, -5), back=(-8, -7))),
    # the head rides the top of the neck; it is turned back the other way so its pixels stay whole
    "head": dict(front=["atama", "mimi01", "mimi02"], back=["head01", "l-ear01", "r-ear01"],
                 pivot=dict(front=(5, -26), back=(-2, -30)), parent="neck"),
    "ear-l": dict(front=["mimi01"], back=["l-ear01"], pivot=dict(front=(3, -32), back=(-4, -35)), parent="head"),
    "ear-r": dict(front=["mimi02"], back=["r-ear01"], pivot=dict(front=(-7, -31), back=(3, -34)), parent="head"),
    "tail": dict(front=["karada01"], back=["tail01"], pivot=dict(front=(-5, -10), back=(7, -8))),
}
# the back view shows no face
SWAPS = {"eyes": dict(front=("atama-overlay", {"open": "atama-eyes-open", "closed": "atama-eyes-closed"}))}

def neck(a, sy=1.0, **head):
    """The neck leaning a degrees toward the foe, the head kept level on top of it."""
    return {"neck": dict(turn=a, sy=sy), "head": dict(turn=-a, **head)}
def ears(a): return {"ear-l": dict(turn=a), "ear-r": dict(turn=a)}
def tail(a): return {"tail": dict(turn=a)}
SHUT = {"eyes": "closed"}
REST = {}
# limp: the neck a quarter turn down behind it. In front the head stays level beyond the neck's end, chin on the
# floor (it rides the turned neck, so its own x is toward the floor and its y is back along the neck). From behind
# the head is drawn tucked behind the neck, so there it stays on the neck and lies down with it.
def flat(lift=0, t=30, e=-40):
    return {"all": dict(f=-2), "neck": dict(front=dict(turn=-90, sy=0.85, d=-2), back=dict(turn=-90, sy=0.8, d=-1 + lift)),
            "head": dict(front=dict(turn=90, x=1 + lift, y=-2 / 0.85)),
            "ear-l": dict(front=dict(turn=e)), "ear-r": dict(front=dict(turn=e)),
            "tail": dict(front=dict(turn=t), back=dict(turn=t / 3)), **SHUT}
def falling(a, sy, t):
    return {"all": dict(f=-a / 45), "neck": dict(turn=-a, sy=sy), "head": dict(front=dict(turn=a)), **SHUT, **ears(-40),
            "tail": dict(front=dict(turn=t), back=dict(turn=t / 3))}

MOVES = {
    "Attack": dict(length=48, what="draws its head back, lunges forward with a headbutt, settles back", poses=[
        (0, REST),
        (3, {**neck(-7), **ears(-8), **tail(-4)}),
        (7, {"all": dict(f=-2), **neck(-15, 0.95), **ears(-18), **tail(-10)}),
        (13, {"all": dict(f=-3), **neck(-19, 0.92), **ears(-24), **tail(-14)}),
        (17, {"all": dict(f=4), **neck(8, 1.05), **ears(-30), **tail(6)}),
        (19, {"all": dict(f=10), **neck(22, 1.08, f=2), **ears(-38), **tail(16)}),
        (23, {"all": dict(f=11), **neck(20, 1.05, f=2), **ears(-20), **tail(12)}),
        (29, {"all": dict(f=9), **neck(16, 1.03, f=1), **ears(-6), **tail(6)}),
        (33, {"all": dict(f=4), **neck(7), **ears(8), **tail(-3)}),
        (38, {"all": dict(f=1), **neck(-4), **ears(4)}),
        (42, REST)]),
    "Hit": dict(length=28, what="head thrown back with its eyes shut, ears flattened, then steadies", poses=[
        (0, REST),
        (2, {"all": dict(f=-4), **neck(-13), **SHUT, **ears(-25), **tail(-10)}),
        (5, {"all": dict(f=-6), **neck(-21, 0.93), **SHUT, **ears(-40), **tail(-18)}),
        (9, {"all": dict(f=-5), **neck(-15, 0.97), **SHUT, **ears(-28), **tail(-10)}),
        (13, {"all": dict(f=-6), **neck(-18, 0.95), **SHUT, **ears(-34), **tail(-14)}),
        (17, {"all": dict(f=-3), **neck(-9), **SHUT, **ears(-15), **tail(-6)}),
        (21, {"all": dict(f=-1), **neck(-3), **ears(-5)}),
        (24, REST)]),
    "Faint": dict(length=58, what="sways, goes limp, the neck falls flat behind it and it lies still", poses=[
        (0, REST),
        (5, {**neck(-8), **SHUT, **ears(-12), **tail(4)}),
        (11, {**neck(6), **SHUT, **ears(-20), **tail(8)}),
        (17, {**neck(-11, 0.95), **SHUT, **ears(-28), **tail(6)}),
        (23, {**neck(-4, 0.9), **SHUT, **ears(-35), **tail(8)}),
        (27, falling(30, 0.9, 24)), (30, falling(60, 0.87, 28)),
        (33, flat()),
        (36, flat(lift=-2, t=26, e=-30)),
        (40, flat())]),
}
