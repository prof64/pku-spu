import math
SPRITE = "black2-white2/0160-feraligatr.spu"
# Feraligatr: a big upright crocodile with long clawed arms. It rears back with its claws raised and lunges in
# with a downward slash, reels back with its eyes shut when struck, and faints by sagging at the knees, then
# crashing forward onto its belly with its chin on the floor and its tail laid out behind.
GROUPS = {
    # trunk, back spikes, arms, head, tail and legs: squash down onto the floor and slide as one
    "upper": dict(front=["body-a", "head-a", "tosaka-a-a", "hand-l-a", "hand-r-a", "tail-a", "tosaka-o-a", "tosaka-s-a"],
                  back=["body-a", "atama-a", "ude-r1-a", "ude-r2-a", "ude-l-a", "o-a"],
                  pivot=dict(front=(0, -4), back=(-3, -4))),
    "head": dict(front=["head-a", "tosaka-a-a"], back=["atama-a"], pivot=dict(front=(-5, -45), back=(9, -45)), parent="upper"),
    # the long arm reaching at the foe (one drawing in front; upper arm and forearm behind) slashes
    "arm-near": dict(front=["hand-r-a"], back=["ude-r1-a", "ude-r2-a"], pivot=dict(front=(-11, -38), back=(5, -41)), parent="upper"),
    "fore": dict(front=[], back=["ude-r2-a"], pivot=dict(front=(0, 0), back=(15, -32)), parent="arm-near"),
    # the arm bent across its chest (front), or held out on the far side (back)
    "arm-far": dict(front=["hand-l-a"], back=["ude-l-a"], pivot=dict(front=(16, -46), back=(-8, -40)), parent="upper"),
    "tail": dict(front=["tail-a", "tosaka-o-a"], back=["o-a"], pivot=dict(front=(16, -18), back=(-8, -16)), parent="upper"),
    # the red spikes on its back, behind the shoulder (front view; from behind they are part of the body's drawing)
    "spikes": dict(front=["tosaka-s-a"], back=[], pivot=dict(front=(9, -46), back=(0, 0)), parent="upper"),
    # the legs (thigh and foot), which follow the body except when it lies down: then they are drawn in under it
    "leg-near": dict(front=["foot-r-a", "foot-r2-a"], back=["foot-r2-a", "foot-r1-a"], pivot=dict(front=(-10, -26), back=(6, -22)), parent="upper"),
    "leg-far": dict(front=["foot-l-a", "foot-l2-a"], back=["foot-l2-a", "foot-l1-a"], pivot=dict(front=(14, -24), back=(-17, -22)), parent="upper"),
}
SWAPS = {"eyes": dict(front=("head-a-overlay", {"open": "head-a-eyes-open", "closed": "head-a-eyes-closed"}),
                      back=("atama-a-overlay", {"open": "atama-a-eyes-open", "closed": "atama-a-eyes-closed"}))}

REST = {}
SHUT = {"eyes": "closed"}
def H(f=0, d=0): return {"head": dict(f=f, d=d)}
def arms(near, far=0, fore=0):
    """near: negative raises the slashing arm, positive swings it down at the foe; a pair is (front, back), since
    from behind the arm hangs in front of the body and has to stop short of it. far: positive lifts the other arm."""
    n = dict(front=dict(turn=near[0]), back=dict(turn=near[1])) if isinstance(near, tuple) else dict(turn=near)
    return {"arm-near": n, "arm-far": dict(turn=far), "fore": dict(turn=fore)}
def tail(a): return {"tail": dict(turn=a)}                     # positive lifts it

# where the middle of the body is at rest, per view; a fall turns the whole of it about there and sets it down
MID = dict(front=(2, -32), back=(-3, -32))
SIDE = dict(front=-1, back=1)
def tip(deg, front, back):
    """The whole of it turned `deg` toward the foe, the middle of its body put at `front` / `back` (screen)."""
    out = {}
    for view, to in (("front", front), ("back", back)):
        th = math.radians(SIDE[view] * deg); c, s = math.cos(th), math.sin(th); x, y = MID[view]
        out[view] = dict(rot=SIDE[view] * deg, x=round(to[0] - (c * x - s * y)), y=round(to[1] - (s * x + c * y)))
    return {"all": out}
def level(deg, group, front=(0, 0), back=(0, 0)):
    """A group kept upright while the body is turned `deg`, then slid by screen pixels per view."""
    out = {}
    for view, (sx, sy) in (("front", front), ("back", back)):
        th = math.radians(SIDE[view] * deg); c, s = math.cos(th), math.sin(th)
        out[view] = dict(rot=-SIDE[view] * deg, x=round(sx * c + sy * s), y=round(-sx * s + sy * c))
    return {group: out}

def slide(deg, group, front=(0, 0), back=(0, 0), turn=0):
    """A group slid by screen pixels per view while the body is turned `deg`, and given its own `turn`."""
    out = {}
    for view, (sx, sy) in (("front", front), ("back", back)):
        th = math.radians(SIDE[view] * deg); c, s = math.cos(th), math.sin(th)
        out[view] = dict(x=round(sx * c + sy * s), y=round(-sx * s + sy * c), turn=turn)
    return {group: out}

def down(bump=0, hf=(0, 3), hb=(0, 0), near=(2, -16), far=(-6, 16), sp=(8, -9), tf=(6, 22), tb=(-4, 11)):
    """Flat on its belly: the head upright with the chin on the floor ahead of the body, the back spikes
    standing up on its back, the legs stretched out behind and drawn in under it, the tail lying on the floor."""
    return {**tip(90, (14, -17 + bump), (-14, -19 + bump)), **level(90, "head", hf, hb), **arms(60, 0),
            **slide(90, "arm-near", (0, -6), (0, -6), turn=60),
            **slide(90, "leg-near", near, (-near[0], near[1])), **slide(90, "leg-far", far, (-far[0], far[1])),
            **level(90, "spikes", sp), **level(90, "tail", tf, tb), **SHUT}

MOVES = {
    "Attack": dict(length=52, what="rears back with its claws raised, lunges in and slashes down", poses=[
        (0, REST),
        (3, {"upper": dict(sy=0.97), **H(-1, -1), **arms(-20, 10), **tail(5)}),
        (7, {"all": dict(f=-3), "upper": dict(sy=1.02), **H(-2, -3), **arms(-55, 20, -10), **tail(10)}),
        (13, {"all": dict(f=-4), "upper": dict(sy=1.03), **H(-3, -4), **arms(-65, 25, -15), **tail(14)}),
        (17, {"all": dict(f=4, d=-2), **H(2), **arms(-20, 0, 10), **tail(0)}),
        (20, {"all": dict(f=12, d=-1), "upper": dict(sy=0.96), **H(4, 2), **arms((35, 22), -15, 12), **tail(-12)}),
        (23, {"all": dict(f=13), "upper": dict(sy=0.93), **H(4, 3), **arms((50, 30), -20, 8), **tail(-8)}),
        (29, {"all": dict(f=12), "upper": dict(sy=0.95), **H(3, 2), **arms((40, 24), -12, 5), **tail(-4)}),
        (34, {"all": dict(f=6, d=-1), **H(1), **arms(15, -5)}),
        (39, {"all": dict(f=2), "upper": dict(sy=0.97), **arms(5)}),
        (44, REST)]),
    "Hit": dict(length=32, what="reels back with its eyes shut and claws flung up, shakes, recovers", poses=[
        (0, REST),
        (2, {"all": dict(f=-4), "upper": dict(sy=0.97), **H(-3, -2), **arms(-30, 20, -10), **tail(10), **SHUT}),
        (5, {"all": dict(f=-8), "upper": dict(sy=0.94), **H(-4, -3), **arms(-45, 30, -15), **tail(16), **SHUT}),
        (9, {"all": dict(f=-6), "upper": dict(sy=0.97), **H(-2, -1), **arms(-28, 18, -8), **tail(8), **SHUT}),
        (13, {"all": dict(f=-7), "upper": dict(sy=0.95), **H(-3, -2), **arms(-36, 24, -12), **tail(12), **SHUT}),
        (18, {"all": dict(f=-4), **H(-1), **arms(-15, 10), **tail(5), **SHUT}),
        (23, {"all": dict(f=-1), "upper": dict(sy=0.98), **arms(-5, 3)}),
        (27, REST)]),
    "Faint": dict(length=62, what="sags at the knees with its eyes shut, then crashes forward onto its belly", poses=[
        (0, REST),
        (5, {"all": dict(f=-2), **H(-1, 1), **arms(15, -10), **SHUT}),
        (11, {"all": dict(f=1), "upper": dict(sy=0.95), **H(1, 3), **arms(30, -15), **tail(-5), **SHUT}),
        (17, {"all": dict(f=-1), "upper": dict(sy=0.9), **H(1, 4), **arms(45, -20), **tail(-10), **SHUT}),
        (23, {**tip(30, (-4, -36), (4, -36)), **level(30, "head", (0, 2), (0, 2)), **arms(55, -30), **tail(-25), **SHUT}),
        (26, {**tip(60, (4, -38), (-4, -38)), **level(60, "head", (0, 5), (0, 5)), **arms(60, -60), **tail(-60), **SHUT}),
        (29, down(-3)), (32, down(1)), (36, down(0))]),
}
