import math
SPRITE = "black2-white2/0159-croconaw.spu"
# Croconaw: a stocky young crocodile with a big jaw and a red crest. It crouches with its claws drawn back and
# lunges jaw first with a two-handed swipe, flinches back with its eyes shut when struck, and faints by
# swaying, then pitching forward onto its belly with its chin on the floor and its tail dropped behind.
GROUPS = {
    # body, thighs, arms, head and tail (the near leg as its own group inside it): squashes down onto the floor
    # and slides as one, the far foot planted
    "upper": dict(front=["body01", "neck01", "head01", "r-arm01", "l-arm01", "tail01", "l-leg01"],
                  back=["body01", "neck01", "neck011", "head01", "r-arm01", "l-arm01", "tail01", "l-leg01"],
                  pivot=dict(front=(-3, -3), back=(0, -3))),
    # the head with the neck piece behind it, as the Idle moves them
    "head": dict(front=["head01", "neck01"], back=["head01"], pivot=dict(front=(-4, -30), back=(2, -29)), parent="upper"),
    # from behind: the blue of the upper back with its red spike, which the head drags along (half as far)
    "nape": dict(back=["neck01", "neck011"], pivot=dict(front=(0, 0), back=(2, -29)), parent="upper"),
    # the arm reaching at the foe, and the one on the far side
    "arm-near": dict(front=["r-arm01"], back=["r-arm01"], pivot=dict(front=(-12, -25), back=(7, -25)), parent="upper"),
    "arm-far": dict(front=["l-arm01"], back=["l-arm01"], pivot=dict(front=(3, -23), back=(-4, -27)), parent="upper"),
    "tail": dict(front=["tail01"], back=["tail01"], pivot=dict(front=(4, -8), back=(-1, -9)), parent="upper"),
    # the leg on the foe's side (thigh and foot): it ends up under the body when it lies down, and is drawn in there
    "leg-near": dict(front=["r-leg01", "r-foot01"], back=["r-leg01", "r-foot01"], pivot=dict(front=(-12, -15), back=(10, -12)), parent="upper"),
}
SWAPS = {"eyes": dict(front=("head01-overlay", {"open": "head01-eyes-open", "closed": "head01-eyes-closed"}),
                      back=("head01-overlay", {"open": "head01-eyes-open", "closed": "head01-eyes-closed"}))}

REST = {}
SHUT = {"eyes": "closed"}
def H(f=0, d=0): return {"head": dict(f=f, d=d), "nape": dict(f=f / 2, d=d / 2)}
def arms(near, far=None):
    """Positive swings the near arm down toward the foe and lifts the far one; negative raises the near arm."""
    return {"arm-near": dict(turn=near), "arm-far": dict(turn=near if far is None else far)}
def tail(a): return {"tail": dict(turn=a)}                     # positive lifts it

# where the middle of the body is at rest, per view; a fall turns the whole of it about there and sets it down
MID = dict(front=(-3, -22), back=(1, -22))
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

def down(bump=0, near=70, far=-90, hf=(-2, 8), hb=(2, 9)):
    """Flat on its belly, head upright with the chin on the floor ahead of the body, the near arm and leg tucked
    under it, the far arm laid back along its side and the tail laid out on the floor behind."""
    return {**tip(90, (6, -12 + bump), (-6, -12 + bump)), **level(90, "head", hf, hb), **arms(near, far),
            **slide(90, "arm-near", (0, -4), (0, -4), turn=near), **slide(90, "leg-near", (0, -5), (0, -5)),
            "tail": dict(front=dict(turn=-148), back=dict(turn=-105)), **SHUT}

MOVES = {
    "Attack": dict(length=48, what="crouches with its claws drawn back, lunges jaw first with a two-handed swipe", poses=[
        (0, REST),
        (3, {"upper": dict(sy=0.95), **H(-1), **arms(-15, 10), **tail(5)}),
        (6, {"all": dict(f=-3), "upper": dict(sy=0.9), **H(-2, 1), **arms(-40, 25), **tail(12)}),
        (12, {"all": dict(f=-4), "upper": dict(sy=0.88), **H(-2, 2), **arms(-50, 30), **tail(16)}),
        (16, {"all": dict(f=5, d=-3), "upper": dict(sy=1.04), **H(2, -1), **arms(-10, 5), **tail(-6)}),
        (19, {"all": dict(f=12, d=-2), "upper": dict(sy=1.02), **H(4, 1), **arms(40, -20), **tail(-14)}),
        (22, {"all": dict(f=13), "upper": dict(sy=0.93), **H(4, 3), **arms(55, -30), **tail(-10)}),
        (28, {"all": dict(f=12), "upper": dict(sy=0.95), **H(3, 2), **arms(45, -20), **tail(-6)}),
        (32, {"all": dict(f=6, d=-2), **H(1), **arms(15, -5), **tail(4)}),
        (37, {"all": dict(f=2), "upper": dict(sy=0.95), **arms(-5)}),
        (41, REST)]),
    "Hit": dict(length=30, what="knocked back with its eyes shut and claws flung up, shakes, recovers", poses=[
        (0, REST),
        (2, {"all": dict(f=-4), "upper": dict(sy=0.95), **H(-2, -1), **arms(-30, 25), **tail(14), **SHUT}),
        (5, {"all": dict(f=-7), "upper": dict(sy=0.93), **H(-3, -1), **arms(-45, 35), **tail(22), **SHUT}),
        (8, {"all": dict(f=-5), "upper": dict(sy=0.97), **H(-1), **arms(-28, 20), **tail(12), **SHUT}),
        (11, {"all": dict(f=-6), "upper": dict(sy=0.95), **H(-2, -1), **arms(-36, 28), **tail(18), **SHUT}),
        (15, {"all": dict(f=-4), **H(-1), **arms(-18, 12), **tail(8), **SHUT}),
        (20, {"all": dict(f=-2), "upper": dict(sy=0.97), **arms(-8, 5), **tail(3)}),
        (25, REST)]),
    "Faint": dict(length=60, what="sways with its eyes shut, then pitches forward onto its belly, chin on the floor", poses=[
        (0, REST),
        (5, {"all": dict(f=-2), **H(-1, 1), **arms(15, -10), **SHUT}),
        (11, {"all": dict(f=1), "upper": dict(sy=0.96), **H(1, 2), **arms(30, -15), **tail(-5), **SHUT}),
        (17, {"all": dict(f=-1), "upper": dict(sy=0.92), **H(0, 3), **arms(45, -20), **tail(-10), **SHUT}),
        (22, {**tip(30, (-5, -25), (5, -26)), **level(30, "head", (0, 2), (0, 2)), **arms(55, 0), **tail(-20), **SHUT}),
        (25, {**tip(60, (0, -23), (0, -23)), **level(60, "head", (-1, 5), (1, 5)), **arms(65, 20), **tail(-40), **SHUT}),
        (28, down(-2)), (31, down(1)), (35, down(0))]),
}
