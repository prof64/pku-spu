import math
SPRITE = "black2-white2/0055-golduck.spu"
# Golduck: a lean, clawed duck in a fighter's stance. It attacks by drawing its leading claw up and back and
# leaping in with a downward slash, reels back when struck, and faints by buckling and pitching forward
# flat on its face, the claw arm flung out ahead and the tail dropped behind.
GROUPS = {
    # everything above the hips; the legs stay under it
    "upper": dict(front=["body", "head", "hand-r", "hand-l", "tail", "tail-b"],
                  back=["body", "head", "l-arm2", "l-arm1", "r-arm2", "r-arm1", "tail"],
                  pivot=dict(front=(5, -16), back=(-3, -15))),
    "head": dict(front=["head"], back=["head"], pivot=dict(front=(2, -40), back=(1, -36)), parent="upper"),
    # the arm on the foe's side, which slashes (one drawing in front, upper arm and forearm behind)
    "claw": dict(front=["hand-l"], back=["l-arm2", "l-arm1"], pivot=dict(front=(-4, -37), back=(-1, -33)), parent="upper"),
    # its forearm, a part of its own only in the back view: it whips out toward the foe on the slash
    "fore": dict(front=[], back=["l-arm1"], pivot=dict(front=(-20, -32), back=(15, -31)), parent="claw"),
    # the far leg, which ends up on top when it lies on its side and has to drop to the floor
    "leg": dict(front=["foot-r", "p-foot-l"], back=["r-foot1", "r-foot1-b", "r-foot2"], pivot=dict(front=(9, -20), back=(-8, -16))),
    "arm": dict(front=["hand-r"], back=["r-arm2", "r-arm1"], pivot=dict(front=(8, -38), back=(-4, -34)), parent="upper"),
    "tail": dict(front=["tail", "tail-b"], back=["tail"], pivot=dict(front=(13, -19), back=(-6, -17)), parent="upper"),
}
SWAPS = {"eyes": dict(front=("head-overlay", {"open": "head-eyes-open", "closed": "head-eyes-closed"}))}
REST = {}
SHUT = {"eyes": "closed"}
def T(a): return dict(turn=a)
def H(f=0, d=0): return dict(f=f, d=d)
# the slash: the front view's one-piece arm swings right down; behind, the upper arm swings less (further and
# it passes behind the body) and the forearm whips out
def slash(front, back, fore): return {"claw": dict(front=dict(turn=front), back=dict(turn=back)), "fore": T(fore)}

# where the middle of the body is at rest, per view; a fall turns the whole of it about there and sets it down
MID = dict(front=(5, -28), back=(-3, -26))
def tip(deg, front, back):
    """The whole of it turned `deg` toward the foe, the middle of its body put at `front` / `back`."""
    out = {}
    for view, to, side in (("front", front, -1), ("back", back, 1)):
        th = math.radians(side * deg); c, s = math.cos(th), math.sin(th); x, y = MID[view]
        out[view] = dict(rot=side * deg, x=round(to[0] - (c * x - s * y)), y=round(to[1] - (s * x + c * y)))
    return {"all": out}

MOVES = {
    "Attack": dict(length=52, what="draws its claw up and back, leaps in with a downward slash, steps back", poses=[
        (0, REST),
        (3, {"all": dict(f=-1), "upper": dict(sy=0.96), "claw": T(-18)}),
        (6, {"all": dict(f=-3), "upper": dict(sy=0.92), "head": H(-1), "claw": T(-45), "arm": T(-8), "tail": T(10)}),
        (13, {"all": dict(f=-4), "upper": dict(sy=0.9), "head": H(-2), "claw": T(-65), "arm": T(-12), "tail": T(15)}),
        (17, {"all": dict(f=4, d=-2), "upper": dict(sy=1.04), "head": H(2), "claw": T(-30), "fore": T(-30), "arm": T(10)}),
        (20, {"all": dict(f=12, d=-3), "upper": dict(sy=1.03), "head": H(3, 1), **slash(35, 5, -55), "arm": T(22), "tail": T(-15)}),
        (24, {"all": dict(f=13), "upper": dict(sy=0.93), "head": H(3, 2), **slash(50, 18, -35), "arm": T(15), "tail": T(-8)}),
        (31, {"all": dict(f=7, d=-2), "head": H(1), **slash(20, 8, -12)}),
        (36, {"all": dict(f=2), "upper": dict(sy=0.95), "claw": T(6)}),
        (40, {"upper": dict(sy=1.02)}),
        (43, REST)]),
    "Hit": dict(length=30, what="reels back with its eyes shut and arms thrown up, steadies", poses=[
        (0, REST),
        (2, {"all": dict(f=-5, d=-1), "upper": T(-8), "head": H(-2), "claw": T(-30), "arm": T(25), "tail": T(12), **SHUT}),
        (4, {"all": dict(f=-9), "upper": dict(turn=-11, sy=0.96), "head": H(-3), "claw": T(-45), "arm": T(35), "tail": T(18), **SHUT}),
        (7, {"all": dict(f=-9), "upper": dict(sy=0.92), "head": H(-3, 1), "claw": T(-35), "arm": T(25), "tail": T(10), **SHUT}),
        (11, {"all": dict(f=-7), "upper": dict(sy=0.97), "head": H(-2), "claw": T(-20), "arm": T(15), **SHUT}),
        (15, {"all": dict(f=-7), "upper": dict(sy=0.94), "head": H(-2, 1), "claw": T(-25), "arm": T(18), **SHUT}),
        (19, {"all": dict(f=-3), "head": H(-1), "claw": T(-8), **SHUT}),
        (23, {"all": dict(f=-1), "upper": dict(sy=1.02)}),
        (26, REST)]),
    "Faint": dict(length=62, what="staggers, buckles, pitches forward flat on its face and lies still", poses=[
        (0, REST),
        (4, {"all": dict(f=-3), "upper": dict(sy=0.96), "head": H(-2), "claw": T(-25), "arm": T(15), **SHUT}),
        (10, {"upper": dict(sy=0.97), "head": H(2, 1), "claw": T(10), **SHUT}),
        (16, {"upper": dict(sy=0.92, d=2), "head": H(3, 2), "claw": T(25), "arm": T(-10), "tail": T(-20), **SHUT}),
        (22, {**tip(30, (2, -27), (0, -25)), "head": H(2, 1), "claw": T(0), "tail": T(-50), **SHUT}),
        (26, {**tip(62, (-1, -26), (2, -25)), "claw": T(-45), "arm": T(-45), "tail": T(-100), "leg": T(-15), **SHUT}),
        (29, {**tip(90, (-3, -18), (3, -18)), "claw": T(-90), "arm": T(-90), "tail": T(-160), "leg": T(-35), **SHUT}),
        (32, {**tip(90, (-3, -21), (3, -21)), "claw": T(-80), "arm": T(-90), "tail": T(-150), "leg": T(-25), **SHUT}),
        (36, {**tip(90, (-3, -18), (3, -18)), "claw": T(-90), "arm": T(-90), "tail": T(-160), "leg": T(-35), **SHUT}),
    ]),
}
