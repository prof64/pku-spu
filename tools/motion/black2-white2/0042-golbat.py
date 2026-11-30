SPRITE = "black2-white2/0042-golbat.spu"
# Golbat: a bat that is mostly mouth, hovering. It rears back, lunges and chomps; is knocked back with its eyes shut;
# and drops to the floor, where it tips over.
PIVOT = dict(front=(2, -38), back=(0, -38))        # the middle of the body: it hovers
GROUPS = {
    # the top of the head (eyes and ears) slides down to shut the mouth, as in the Idle; the wings hang from it
    "head": dict(front=["body"], back=["head01"], pivot=dict(front=(2, -46), back=(0, -49))),
    "wing-r": dict(front=["wing-r01"], back=["r-wings01"], pivot=dict(front=(8, -47), back=(8, -48)), parent="head"),
    "wing-l": dict(front=["wing-l01"], back=["l-wings01"], pivot=dict(front=(-4, -45), back=(-6, -47)), parent="head"),
    "foot-r": dict(front=["foot-r"], back=["r-foot01"], pivot=dict(front=(7, -25), back=(6, -24))),
    "foot-l": dict(front=["foot-l"], back=["l-foot01"], pivot=dict(front=(-3, -25), back=(-3, -26))),
}
SWAPS = {
    "eyes": dict(front=("body-overlay", {"open": "body-eyes-open", "closed": "body-eyes-closed"})),
    "wr": dict(front=("wing-r01", {"up": "wing-r01", "mid": "wing-r01-2", "down": "wing-r01-3", "low": "wing-r01"}),
               back=("r-wings01", {"up": "r-wings01", "mid": "r-wings01-2", "down": "r-wings01-3", "low": "r-wings01-4"})),
    "wl": dict(front=("wing-l01", {"up": "wing-l01", "mid": "wing-l01-2", "down": "wing-l01-3", "low": "wing-l01"}),
               back=("l-wings01", {"up": "l-wings01", "mid": "l-wings01-2", "down": "l-wings01-3", "low": "l-wings01-4"})),
}
# the Idle's own flap: each wing drawing with the turn the Idle gives it in the front view (the back's are drawn turned)
TURNS = dict(up=(0, 0), mid=(-40, 45), down=(-3, -5), low=(36, -30))
def wings(state, r=0, l=0, br=0, bl=0):
    """Both wings in one flap state; r, l (front) and br, bl (back) are extra screen degrees."""
    a, b = TURNS[state]
    return {"wr": state, "wl": state, "wing-r": dict(front=dict(rot=a + r), back=dict(rot=br)), "wing-l": dict(front=dict(rot=b + l), back=dict(rot=bl))}
def at(f=0, d=0, turn=0, **k): return {"all": dict(f=f, d=d, turn=turn, **k)}
def head(d): return {"head": dict(d=d)}
def feet(a): return {"foot-r": dict(front=dict(rot=a), back=dict(rot=a)), "foot-l": dict(front=dict(rot=-a), back=dict(rot=-a))}
SHUT = {"eyes": "closed"}
REST = {}
HIGH = wings("up", -14, 14, -14, 14)                 # wings raised as far as they go
def blown(a): return wings("up", -a, -a, a, a)       # both wings trailing toward the foe as it is knocked away
def limp(k=1.0): return wings("low", 20 * k, -20 * k, -18 * k, 18 * k)   # wings lying out on the floor

MOVES = {
    "Attack": dict(length=46, what="flaps up and back with its mouth gaping, lunges and chomps down, flaps home", poses=[
        (0, REST), (3, {**wings("mid"), **at(-2, 0)}),
        (6, {**wings("down"), **at(-4, -3), **head(1)}),
        (9, {**wings("low"), **at(-6, -5), **head(-1)}),
        (12, {**HIGH, **at(-7, -7), **head(-3), **feet(-15)}),
        (17, {**HIGH, **at(3, -3), **head(-3), **feet(-25)}),
        (19, {**wings("mid"), **at(10, 0), **head(-3), **feet(-25)}),
        (21, {**wings("low"), **at(13, 1), **head(6), **SHUT, **feet(25)}),
        (24, {**wings("low"), **at(12, 0), **head(5), **SHUT, **feet(15)}),
        (28, {**at(9, -2), **head(3)}),
        (31, {**wings("mid"), **at(6, 0), **head(1)}),
        (34, {**wings("down"), **at(3, -1)}), (37, {**wings("low"), **at(1, 0)}), (40, REST)]),
    "Hit": dict(length=26, what="knocked back with its eyes and mouth shut, wings blown forward, flaps to recover", poses=[
        (0, REST), (2, {**at(-5, -1), **head(4), **SHUT, **blown(14), **feet(20)}),
        (5, {**at(-9, -2), **head(7), **SHUT, **blown(24), **feet(30)}),
        (8, {**wings("mid"), **at(-8, 0), **head(6), **SHUT, **feet(15)}),
        (11, {**wings("down"), **at(-7, 1), **head(4), **SHUT}),
        (14, {**wings("low"), **at(-5, 0), **head(2), **SHUT}),
        (17, {**at(-2, -1), **head(1)}), (20, REST)]),
    "Faint": dict(length=58, what="flaps weakly as its eyes and mouth close, drops to the floor and slumps with its wings lying out", poses=[
        (0, REST), (4, {**wings("mid"), **at(0, 1), **head(2)}),
        (8, {**wings("down"), **at(0, 3), **head(4), **SHUT}),
        (12, {**wings("low"), **at(0, 2), **head(3), **SHUT}),
        (16, {**at(0, 1), **head(5), **SHUT}),
        (20, {**wings("up", -10, 10, -10, 10), **at(0, 6), **head(6), **SHUT, **feet(-15)}),
        (23, {**wings("up", -18, 18, -18, 18), **at(0, 14), **head(6), **SHUT, **feet(-25)}),
        (26, {**wings("mid"), **at(0, 23, sy=0.85), **head(4), **SHUT, **feet(30)}),
        (29, {**limp(0), **at(0, 19), **head(6), **SHUT, **feet(15)}),
        (32, {**limp(0.6), **at(0, 22, sy=0.95), **head(6), **SHUT, **feet(25)}),
        (37, {**limp(), **at(0, 23, sy=0.9), **head(7), **SHUT, **feet(30)})]),
}
