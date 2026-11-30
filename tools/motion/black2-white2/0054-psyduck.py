import math
SPRITE = "black2-white2/0054-psyduck.spu"
# Psyduck: a dazed duck holding its head. It attacks with a hopping headbutt, flinches back when struck,
# and faints by swaying dizzily and toppling flat onto its back, feet in the air.
GROUPS = {
    # everything above the feet: squashes as one about the feet
    "upper": dict(front=["body", "head2", "hand-r2", "hand-l2", "tail"],
                  back=["body01", "head01", "r-arm01", "l-arm01", "tail01"],
                  pivot=dict(front=(4, -4), back=(0, -4))),
    # the head and the hands that clutch it slide together
    "head": dict(front=["head2", "hand-r2", "hand-l2"], back=["head01", "r-arm01", "l-arm01"],
                 pivot=dict(front=(4, -24), back=(0, -23)), parent="upper"),
    "tail": dict(front=["tail"], back=["tail01"], pivot=dict(front=(11, -9), back=(-5, -9)), parent="upper"),
}
# the back view has no face. The front has a second head, tipped beak-down, with its own eyes.
SWAPS = {
    "tilt": dict(front=("head2", {"up": "head2", "down": "head2-2"})),
    "eyes": dict(front=("head2-overlay", {"open": "head2-eyes-open", "closed": "head2-eyes-closed",
                                          "open-down": "head2-2-eyes-open", "closed-down": "head2-2-eyes-closed"})),
}
REST = {}
SHUT = {"eyes": "closed"}
DOWN = {"tilt": "down", "eyes": "open-down"}
DOWNSHUT = {"tilt": "down", "eyes": "closed-down"}

def H(f=0, d=0): return dict(f=f, d=d)

# where the middle of the body is at rest, per view; a fall turns the whole duck about it and sets it down
MID = dict(front=(4, -17), back=(0, -17))
def tip(deg, front, back):
    """The whole duck turned `deg` away from the foe, the middle of its body put at `front` / `back`."""
    out = {}
    for view, to, side in (("front", front, 1), ("back", back, -1)):
        th = math.radians(side * deg); c, s = math.cos(th), math.sin(th); x, y = MID[view]
        out[view] = dict(rot=side * deg, x=round(to[0] - (c * x - s * y)), y=round(to[1] - (s * x + c * y)))
    return {"all": out}

MOVES = {
    "Attack": dict(length=48, what="crouches, hops forward and butts with its head, hops back", poses=[
        (0, REST),
        (3, {"upper": dict(sy=0.94), "all": dict(f=-1)}),
        (6, {"upper": dict(sy=0.88), "all": dict(f=-3), "head": H(-1, 1), "tail": dict(turn=-12), **SHUT}),
        (13, {"upper": dict(sy=0.84), "all": dict(f=-4), "head": H(-2, 1), "tail": dict(turn=-18), **SHUT}),
        (17, {"all": dict(f=4, d=-3), "upper": dict(sy=1.06), "head": H(2, 0), **DOWN}),
        (20, {"all": dict(f=11, d=-4), "upper": dict(sy=1.04), "head": H(4, 1), "tail": dict(turn=14), **DOWN}),
        (24, {"all": dict(f=12), "upper": dict(sy=0.9), "head": H(4, 2), "tail": dict(turn=8), **DOWNSHUT}),
        (30, {"all": dict(f=6, d=-3), "head": H(1, 0), **SHUT}),
        (35, {"all": dict(f=1), "upper": dict(sy=0.93)}),
        (39, {"upper": dict(sy=1.03)}),
        (42, REST)]),
    "Hit": dict(length=30, what="knocked back with its eyes shut, wobbles, recovers", poses=[
        (0, REST),
        (2, {"all": dict(f=-5, d=-1), "upper": dict(turn=-10), "head": H(-2, -1), "tail": dict(turn=-15), **SHUT}),
        (4, {"all": dict(f=-8), "upper": dict(turn=-13, sy=0.95), "head": H(-3, 0), "tail": dict(turn=-22), **SHUT}),
        (7, {"all": dict(f=-8), "upper": dict(sy=0.9), "head": H(-3, 1), "tail": dict(turn=-22), **SHUT}),
        (10, {"all": dict(f=-6), "upper": dict(sy=0.96), "head": H(-2, 0), "tail": dict(turn=-10), **SHUT}),
        (13, {"all": dict(f=-7), "upper": dict(sy=0.92), "head": H(-3, 1), "tail": dict(turn=-15), **SHUT}),
        (18, {"all": dict(f=-3), "head": H(-1, 0), **SHUT}),
        (22, {"all": dict(f=-1), "upper": dict(sy=1.03)}),
        (25, REST)]),
    "Faint": dict(length=60, what="sways dizzily, topples flat onto its back with its feet in the air", poses=[
        (0, REST),
        (5, {"head": H(-2, 0), **SHUT}),
        (11, {"head": H(2, 1), "upper": dict(sy=0.97), **DOWNSHUT}),
        (17, {"head": H(-3, 0), "upper": dict(sy=0.95), "tail": dict(turn=-10), **SHUT}),
        (23, {**tip(30, (7, -18), (-3, -18)), "head": H(-2, 0), **SHUT}),
        (27, {**tip(62, (9, -17), (-6, -17)), "head": H(-1, 0), "tail": dict(turn=-45), **SHUT}),
        (30, {**tip(90, (9, -13), (-6, -13)), "tail": dict(turn=-90), **SHUT}),
        (33, {**tip(90, (9, -16), (-6, -16)), "tail": dict(turn=-90), **SHUT}),
        (37, {**tip(90, (9, -13), (-6, -13)), "tail": dict(turn=-90), **SHUT}),
    ]),
}
