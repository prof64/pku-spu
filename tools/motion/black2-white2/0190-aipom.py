SPRITE = "black2-white2/0190-aipom.spu"
# Aipom balances on the hand at the end of its tail. It attacks by springing up and punching with that
# tail hand, bends back on its springy tail when struck, and wobbles, then flops over onto its side.
import math

FOE = dict(front=(-1.0, 0.4), back=(1.0, -0.4))
SIDE = dict(front=-1.0, back=1.0)
J = dict(front=(1, -28), back=(0, -23))      # where the tail leaves the body
P = dict(front=(5, -14), back=(-5, -9))      # where the tail meets its hand on the floor

GROUPS = {
    # the body joint carries everything; the tail and its hand turn about it
    "core": dict(front=[], back=[], pivot=J),
    "upper": dict(front=["body", "head", "ear-l", "ear-r", "hand-l", "hand-r", "leg-l", "leg-r"],
                  back=["body", "head", "hair", "ear-l", "ear-r", "hand-l", "hand-r", "foot-l", "foot-r"],
                  pivot=J, parent="core"),
    "stem": dict(front=["tail-2"], back=["tail-a"], pivot=J, parent="core"),
    "hand": dict(front=["tail", "yubi-l", "yubi-c", "yubi-r"], back=["tail-b", "tail-c", "tail-d"], pivot=J, parent="core"),
    # near: the side toward the foe (screen left in front, screen right in back)
    "ear-near": dict(front=["ear-l"], back=["ear-r"], pivot=dict(front=(-5, -46), back=(5, -40)), parent="upper"),
    "ear-far": dict(front=["ear-r"], back=["ear-l"], pivot=dict(front=(10, -45), back=(-8, -41)), parent="upper"),
    "arm-near": dict(front=["hand-l"], back=["hand-r"], pivot=dict(front=(-2, -34), back=(3, -29)), parent="upper"),
    "arm-far": dict(front=["hand-r"], back=["hand-l"], pivot=dict(front=(4, -34), back=(-3, -29)), parent="upper"),
    # the front's leg that sticks out sideways (the back view's legs hang down already)
    "leg-out": dict(front=["leg-r"], back=[], pivot=dict(front=(3, -30), back=(0, -22)), parent="upper"),
}
SWAPS = {"eyes": dict(front=("head-overlay", {"open": "head-eyes-open", "closed": "head-eyes-closed"}))}


def _rot(deg, x, y):
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return c * x - s * y, s * x + c * y


def planted(f=0, d=0, flat=False, sink=0):
    """The body moved by f (toward the foe; flat: straight across the screen) and d (down) while the tail's
    hand stays on the floor: the tail turns and stretches so it still reaches from the body to its hand
    (its end hidden `sink` pixels inside the hand)."""
    core, stem, hand = {}, {}, {}
    for v in ("front", "back"):
        dx, dy = FOE[v][0] * f, (0 if flat else FOE[v][1] * f) + d
        ox, oy = P[v][0] - J[v][0], P[v][1] - J[v][1]
        nx, ny = ox - dx, oy + sink - dy
        sy = math.sqrt(max(nx * nx + ny * ny - ox * ox, 1.0)) / abs(oy)
        rot = math.degrees(math.atan2(ny, nx) - math.atan2(oy * sy, ox))
        core[v] = dict(x=dx, y=dy)
        stem[v] = dict(rot=round(rot, 2), sy=round(sy, 3))
        hand[v] = dict(x=-dx, y=-dy)
    return {"core": core, "stem": stem, "hand": hand}


def swing(a):
    """The tail and its hand swung about the body joint (negative: the hand comes forward, toward the foe)."""
    return {"stem": dict(turn=a), "hand": dict(turn=a)}


def limp(fall, d, droop):
    """Fallen `fall` degrees toward the foe about the body joint and dropped d (per view); the tail droops
    `droop` degrees further and its hand lies at the tail's end, turned only as far as the body."""
    core, stem, hand = {}, {}, {}
    for v in ("front", "back"):
        th = SIDE[v] * droop[v]
        ex, ey = _rot(th, P[v][0] - J[v][0], P[v][1] - J[v][1])
        core[v] = dict(turn=fall, d=d[v])
        stem[v] = dict(turn=droop[v])
        hand[v] = dict(x=J[v][0] + ex - P[v][0], y=J[v][1] + ey - P[v][1])
    return {"core": core, "stem": stem, "hand": hand}


def ears(a, out=0, sy=1.0):
    """a: both ears lean toward the foe (negative: back); out: both droop outward."""
    return {"ear-near": dict(turn=a + out, sy=sy), "ear-far": dict(turn=a - out, sy=sy)}


def arms(up=0, fwd=0):
    """up: both arms raised (negative: lowered); fwd: both swung toward the foe."""
    return {"arm-near": dict(turn=-up + fwd), "arm-far": dict(turn=up + fwd)}


def body(**k): return {"upper": dict(**k)}


SHUT = {"eyes": "closed"}
REST = {}
CROUCH = {**planted(f=-2, d=6, flat=True, sink=3), **body(sy=0.9), **SHUT, **ears(-10, sy=0.9), **arms(up=35)}
LYING = dict(front=14, back=9)
DROOP = dict(front=-15, back=-12)

MOVES = {
    "Attack": dict(length=48, what="crouches on its tail, springs up and punches with its tail hand, lands", poses=[
        (0, REST),
        (3, {**planted(d=3, sink=1), **body(sy=0.95), **ears(-5, sy=0.95), **arms(up=15)}),
        (6, CROUCH),
        (12, {**CROUCH, **planted(f=-4, d=7, flat=True, sink=3), **body(sy=0.87), **ears(-12, sy=0.88), **arms(up=40)}),
        (16, {"core": dict(f=3, d=-8), **swing(-45), **body(sy=1.06), **ears(-12, sy=1.05), **arms(up=20, fwd=-10)}),
        (19, {"core": dict(f=5, d=-7), **swing(-90), **ears(-8), **arms(up=10, fwd=-25)}),
        (23, {"core": dict(f=6, d=-6), **swing(-90), **ears(-4), **arms(up=5, fwd=-30)}),
        (27, {"core": dict(f=4, d=-6), **swing(-45), **ears(-2), **arms(up=10, fwd=-10)}),
        (31, {**planted(f=1, d=4, sink=2), **body(sy=0.92), **ears(6, sy=0.9), **arms(up=-10)}),
        (36, {**planted(d=1), **body(sy=0.97), **ears(3)}),
        (41, REST)]),
    "Hit": dict(length=28, what="snaps back on its springy tail with its eyes shut, then rights itself", poses=[
        (0, REST),
        (2, {**planted(f=-9, d=-1, flat=True), **body(sy=0.94), **SHUT, **ears(10, sy=0.85), **arms(up=30)}),
        (5, {**planted(f=-11, flat=True), **body(sy=0.92), **SHUT, **ears(12, sy=0.82), **arms(up=35)}),
        (9, {**planted(f=-4, flat=True), **body(sy=0.97), **SHUT, **ears(4, sy=0.92), **arms(up=15)}),
        (13, {**planted(f=-6, flat=True), **body(sy=0.95), **SHUT, **ears(6, sy=0.88), **arms(up=20)}),
        (17, {**planted(f=-1, flat=True), **ears(2, sy=0.95), **arms(up=5)}),
        (20, {**planted(f=1, flat=True), **ears(-2), **arms(up=-5)}),
        (23, REST)]),
    "Faint": dict(length=58, what="sags on its tail, wobbles, then flops over onto its side and lies still", poses=[
        (0, REST),
        (5, {**planted(d=3, sink=1), **body(sy=0.95), **SHUT, **ears(0, out=8, sy=0.9), **arms(up=-20)}),
        (11, {**planted(f=3, d=4, sink=2), **body(sy=0.94), **SHUT, **ears(3, out=10, sy=0.88), **arms(up=-30)}),
        (17, {**planted(f=-3, d=5, sink=2), **body(sy=0.93), **SHUT, **ears(-3, out=12, sy=0.86), **arms(up=-35)}),
        (23, {"core": dict(front=dict(turn=30, d=2), back=dict(turn=30, d=0)), **SHUT, **ears(0, out=10), **arms(up=-40)}),
        (26, {"core": dict(front=dict(turn=60, d=9), back=dict(turn=60, d=4)), **SHUT, **ears(0, out=5), **arms(up=-60), "leg-out": dict(turn=-40)}),
        (29, {**limp(90, LYING, DROOP), **SHUT, **arms(up=-90), "leg-out": dict(turn=-80)}),
        (33, {**limp(90, dict(front=12, back=7), DROOP), **SHUT, **arms(up=-80), "leg-out": dict(turn=-70)}),
        (37, {**limp(90, LYING, DROOP), **SHUT, **arms(up=-90), "leg-out": dict(turn=-90)})]),
}
