SPRITE = "black2-white2/0169-crobat.spu"
# Crobat: a four-winged bat, hovering. It flaps up and back, dives at the foe and bites; is knocked back with its
# eyes shut and its wings blown forward; and stops flapping, drops to the floor and lies there with its wings out.
PIVOT = dict(front=(0, -33), back=(1, -35))          # the middle of the body: it hovers
GROUPS = {
    # each wing turns about its shoulder (l is the bat's own left: screen right in the front view, left in the back)
    "tl": dict(front=["tl-wings01"], back=["tl-wings01"], pivot=dict(front=(8, -41), back=(-7, -40))),
    "tr": dict(front=["tr-wings01"], back=["tr-wings01"], pivot=dict(front=(-9, -40), back=(7, -40))),
    "bl": dict(front=["bl-wings01"], back=["bl-wings01"], pivot=dict(front=(6, -35), back=(-5, -36))),
    "br": dict(front=["br-wings01"], back=["br-wings01"], pivot=dict(front=(-10, -36), back=(7, -35))),
    # ears and feet are separate parts in the front view only (the back draws them on the body)
    "ear-l": dict(front=["l-ear01"], back=[], pivot=dict(front=(3, -44), back=(0, 0))),
    "ear-r": dict(front=["r-ear01"], back=[], pivot=dict(front=(-5, -44), back=(0, 0))),
    "foot-l": dict(front=["l-foot01"], back=[], pivot=dict(front=(5, -30), back=(0, 0))),
    "foot-r": dict(front=["r-foot01"], back=[], pivot=dict(front=(-4, -30), back=(0, 0))),
}
TOP = lambda p: {"up": p, "mid": p + "-2", "down": p + "-3", "low": p + "-4"}
BOT = lambda p: {"out": p, "fold": p + "-2"}
SWAPS = {
    "eyes": dict(front=("head01-overlay", {"open": "head01-eyes-open", "closed": "head01-eyes-closed"})),
    "wtl": dict(front=("tl-wings01", TOP("tl-wings01")), back=("tl-wings01", TOP("tl-wings01"))),
    "wtr": dict(front=("tr-wings01", TOP("tr-wings01")), back=("tr-wings01", TOP("tr-wings01"))),
    "wbl": dict(front=("bl-wings01", BOT("bl-wings01")), back=("bl-wings01", BOT("bl-wings01"))),
    "wbr": dict(front=("br-wings01", BOT("br-wings01")), back=("br-wings01", BOT("br-wings01"))),
}

def pair(l, r, a, sweep=0):
    """A left and a right wing raised by `a` degrees (negative: lowered), both swept `sweep` degrees toward the foe."""
    return {l: dict(front=dict(rot=-a, turn=sweep), back=dict(rot=a, turn=sweep)),
            r: dict(front=dict(rot=a, turn=sweep), back=dict(rot=-a, turn=sweep))}
def wings(top, bot="out", a=0, b=0, sweep=0):
    """The flap: the top pair's drawing (up, mid, down, low), the bottom pair's (out, fold), and extra turns."""
    return {"wtl": top, "wtr": top, "wbl": bot, "wbr": bot, **pair("tl", "tr", a, sweep), **pair("bl", "br", b, sweep)}
def at(f=0, d=0, **k): return {"all": dict(f=f, d=d, **k)}
def ears(a): return {"ear-l": dict(turn=a), "ear-r": dict(turn=a)}
def feet(a): return {"foot-l": dict(front=dict(rot=-a)), "foot-r": dict(front=dict(rot=a))}
SHUT = {"eyes": "closed"}
REST = {}

MOVES = {
    "Attack": dict(length=50, what="flaps up and back with its wings high, dives at the foe and bites, flaps home", poses=[
        (0, REST), (3, {**wings("mid"), **at(-2, 1)}),
        (6, {**wings("down", "fold"), **at(-4, -3)}),
        (10, {**wings("low", "fold"), **at(-7, -7), **ears(-10)}),
        (14, {**wings("up", "out", 12, 10), **at(-9, -9), **ears(-18), **feet(20)}),
        (20, {**wings("mid", "out", 0, 0, -10), **at(2, -3), **ears(-25), **feet(25)}),
        (22, {**wings("down", "fold", 0, 0, -14), **at(10, 1), **ears(-30), **feet(30)}),
        (24, {**wings("low", "fold", 0, 0, -8), **at(14, 2), **ears(12)}),
        (29, {**wings("low", "fold"), **at(13, 1), **ears(6)}),
        (32, {**wings("up"), **at(10, -2)}),
        (35, {**wings("mid"), **at(7, 0)}),
        (38, {**wings("down", "fold"), **at(4, -2)}),
        (41, {**wings("low", "fold"), **at(1, -1)}), (44, REST)]),
    "Hit": dict(length=28, what="knocked back with its eyes shut and its wings blown forward, flaps to recover", poses=[
        (0, REST), (2, {**wings("up", "out", 0, 0, 14), **at(-5, -1), **SHUT, **ears(20), **feet(-20)}),
        (5, {**wings("up", "out", -6, 0, 24), **at(-9, -2), **SHUT, **ears(30), **feet(-30)}),
        (9, {**wings("mid", "out", 0, 0, 10), **at(-8, 0), **SHUT, **ears(15)}),
        (12, {**wings("down", "fold"), **at(-7, 1), **SHUT}),
        (15, {**wings("low", "fold"), **at(-5, 0), **SHUT}),
        (18, {**wings("up"), **at(-2, -1)}), (22, REST)]),
    "Faint": dict(length=58, what="flaps weakly as its eyes close, drops to the floor and lies with its wings out", poses=[
        (0, REST), (4, {**wings("mid"), **at(0, 1)}),
        (8, {**wings("down", "fold"), **at(0, 3), **SHUT}),
        (12, {**wings("low", "fold"), **at(0, 2), **SHUT, **ears(-10)}),
        (16, {**wings("mid"), **at(0, 4), **SHUT, **ears(-15)}),
        (21, {**wings("up", "out", 8, 8), **at(0, 10), **SHUT, **ears(-20), **feet(20)}),
        (24, {**wings("up", "out", 16, 14), **at(0, 19), **SHUT, **ears(-25), **feet(25)}),
        (27, {**wings("mid", "out", 6, 12), **at(0, 28, sy=0.86), **SHUT, **ears(20)}),
        (30, {**wings("mid", "out", -8, 20), **at(0, 25), **SHUT, **ears(10)}),
        (34, {**wings("mid", "out", -18, 26), **at(0, 27, sy=0.94), **SHUT, **ears(-15)}),
        (40, {**wings("mid", "out", -27, 30), **at(0, 28, sy=0.9), **SHUT, **ears(-25)})]),
}
