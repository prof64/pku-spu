SPRITE = "black2-white2/0085-dodrio.spu"
# Dodrio: a shaggy body on one planted leg (the other held up), a fan of tail feathers, three heads on thin necks.
# The near head (toward the foe) is the low one whose beak hangs down; the top head stands straight up; the far
# head is on the other side. It attacks by rearing all three heads back and driving the beaks forward with a
# dash, squawks and is thrown back when struck, and faints by its leg giving way: the body drops to the floor,
# the near and far heads flop to the ground on either side and the top head slumps onto the body.
GROUPS = {
    # everything but the planted leg: slides as one above it
    "upper": dict(front=["karada", "kubi01", "kubi02", "kubi03", "atama01", "atama02", "atama03", "o", "asi01", "asi02", "asi03"],
                  back=["karada", "ke", "o", "kubi", "kubi-2", "kubi-3", "atama", "atama-2", "atama-3", "asi-r1", "asi-r2", "asi-r3"],
                  pivot=dict(front=(3, -24), back=(-4, -25))),
    "body": dict(front=["karada"], back=["karada", "ke"], pivot=dict(front=(2, -22), back=(-4, -23)), parent="upper"),
    # the planted leg: shortens and leans about its foot
    "leg": dict(front=["asi04", "asi05"], back=["asi-l1", "asi-l2", "asi-l3"], pivot=dict(front=(2, -2), back=(-4, -2))),
    # the raised leg hangs from the hip
    "kick": dict(front=["asi01", "asi02", "asi03"], back=["asi-r1", "asi-r2", "asi-r3"],
                 pivot=dict(front=(-1, -28), back=(-2, -23)), parent="upper"),
    "tail": dict(front=["o"], back=["o"], pivot=dict(front=(8, -28), back=(-9, -26)), parent="upper"),
    # each neck turns about where it leaves the body; its head hangs on the neck's tip and is turned back upright
    "neckN": dict(front=["kubi01"], back=["kubi"], pivot=dict(front=(-6, -41), back=(2, -38)), parent="upper"),
    "headN": dict(front=["atama01"], back=["atama"], pivot=dict(front=(-20, -41), back=(15, -39)), parent="neckN"),
    "neckT": dict(front=["kubi02"], back=["kubi-2"], pivot=dict(front=(-2, -41), back=(-1, -40)), parent="upper"),
    "headT": dict(front=["atama02"], back=["atama-2"], pivot=dict(front=(-3, -58), back=(0, -53)), parent="neckT"),
    "neckF": dict(front=["kubi03"], back=["kubi-3"], pivot=dict(front=(6, -39), back=(-9, -37)), parent="upper"),
    "headF": dict(front=["atama03"], back=["atama-3"], pivot=dict(front=(16, -50), back=(-17, -44)), parent="neckF"),
}

def _head(f, f2, b, b2):
    """A head's two drawings (beak shut, beak open) and the eyes that go with each."""
    return (dict(front=(f, {"shut": f, "open": f2}), back=(b, {"shut": b, "open": b2})),
            dict(front=(f + "-overlay", {"shut": f + "-eyes-open", "open": f2 + "-eyes-open", "shut-blind": f + "-eyes-closed", "open-blind": f2 + "-eyes-closed"}),
                 back=(b + "-overlay", {"shut": b + "-eyes-open", "open": b2 + "-eyes-open", "shut-blind": b + "-eyes-closed", "open-blind": b2 + "-eyes-closed"})))
SWAPS = {}
SWAPS["beakN"], SWAPS["eyesN"] = _head("atama01", "atama01-2", "atama", "atama-2-2-2")
SWAPS["beakT"], SWAPS["eyesT"] = _head("atama02", "atama02-2", "atama-2", "atama-2-2")
SWAPS["beakF"], SWAPS["eyesF"] = _head("atama03", "atama03-2", "atama-3", "atama-3-2")

def faces(beak="shut", blind=False, which="NTF"):
    out = {}
    for h in which: out["beak" + h] = beak; out["eyes" + h] = beak + ("-blind" if blind else "")
    return out
def _neck(neck, head, a, tilt=0, sy=1.0, **slide):
    """Turn a neck by a (a number, or (front, back)); the head rides its tip, upright but for `tilt`."""
    fa, ba = a if isinstance(a, tuple) else (a, a)
    fs, bs = sy if isinstance(sy, tuple) else (sy, sy)
    return {neck: dict(front=dict(turn=fa, sy=fs), back=dict(turn=ba, sy=bs)),
            head: dict(front=dict(turn=tilt - fa, sy=1 / fs, **slide), back=dict(turn=tilt - ba, sy=1 / bs, **slide))}
def N(a, **k): return _neck("neckN", "headN", a, **k)
def T(a, **k): return _neck("neckT", "headT", a, **k)
def F(a, **k): return _neck("neckF", "headF", a, **k)
REST = {}
TILT = 90        # the top head ends rolled a quarter turn onto its side
SQUAWK = faces("open", blind=True)
SHUT = faces("shut", blind=True)
STRIKE = faces("open")

MOVES = {
    "Attack": dict(length=52, what="rears all three heads back, dashes forward and drives the open beaks at the foe", poses=[
        (0, REST),
        (3, {"upper": dict(d=1, f=-1), "leg": dict(sy=0.96), **N(-10), **T(-8), **F(-6)}),
        (6, {"upper": dict(d=3, f=-3), "leg": dict(sy=0.9, turn=-5), **N(-26), **T(-20), **F(-13), "tail": dict(turn=8)}),
        (12, {"upper": dict(d=5, f=-4), "leg": dict(sy=0.84, turn=-7), **N(-38), **T(-28), **F(-19), "tail": dict(turn=12)}),
        (17, {"all": dict(f=5, d=-3), "leg": dict(turn=5), **N(6), **T(10), **F(6), **STRIKE}),
        (19, {"all": dict(f=11, d=-4), "upper": dict(f=1), "leg": dict(turn=8), **N(20), **T(24), **F(14), "tail": dict(turn=-10), **STRIKE}),
        (21, {"all": dict(f=12), "upper": dict(f=1, d=2), "leg": dict(sy=0.92, turn=6), **N(32), **T(36), **F(20), "tail": dict(turn=-14), **STRIKE}),
        (27, {"all": dict(f=11), "upper": dict(d=1), "leg": dict(sy=0.96, turn=3), **N(22), **T(26), **F(14), "tail": dict(turn=-6), **STRIKE}),
        (32, {"all": dict(f=6, d=-2), **N(6), **T(8), **F(4)}),
        (37, {"all": dict(f=2, d=-1), **N(-6), **T(-5), **F(-3)}),
        (41, {"upper": dict(d=1), "leg": dict(sy=0.96), **N(-2), **T(-2), **F(-1)}),
        (45, REST)]),
    "Hit": dict(length=30, what="thrown back squawking, all three heads whip away with eyes shut, then it steadies", poses=[
        (0, REST),
        (2, {"all": dict(f=-4, d=-2), "upper": dict(f=-3), "leg": dict(turn=-8), **N(-22), **T(-18), **F(-16), "tail": dict(turn=-12), **SQUAWK}),
        (5, {"all": dict(f=-8, d=-1), "upper": dict(f=-5), "leg": dict(turn=-12), **N(-30), **T(-30), **F(-28), "tail": dict(turn=-20), **SQUAWK}),
        (9, {"all": dict(f=-8), "upper": dict(f=-3, d=2), "leg": dict(turn=-8, sy=0.9), **N(-24), **T(-18), **F(-16), "tail": dict(turn=-10), **SQUAWK}),
        (13, {"all": dict(f=-8), "upper": dict(f=-4), "leg": dict(turn=-10), **N(-26), **T(-25), **F(-22), "tail": dict(turn=-15), **SQUAWK}),
        (17, {"all": dict(f=-5), "upper": dict(f=-2), "leg": dict(turn=-5), **N(-14), **T(-10), **F(-8), **SHUT}),
        (21, {"all": dict(f=-2, d=-1), **N(-5), **T(-4), **F(-3)}),
        (25, REST)]),
    "Faint": dict(length=62, what="sways, its leg gives way, the body drops to the floor and the three heads flop down", poses=[
        (0, REST),
        (4, {"upper": dict(f=-2), "leg": dict(turn=-4), **N(-12), **T(-10), **F(-8), **SQUAWK}),
        (10, {"upper": dict(f=3), "leg": dict(turn=6), **N(10), **T(12), **F(8), **SHUT}),
        (16, {"upper": dict(f=-3, d=1), "leg": dict(turn=-6, sy=0.96), **N(-6), **T(-14), **F(-14), **SHUT}),
        (22, {"upper": dict(d=7), "leg": dict(sy=0.65), "kick": dict(d=-3), **N(6), **T(-8, sy=0.85), **F(-30), **SHUT}),
        (25, {"upper": dict(d=14), "leg": dict(sy=0.35), "kick": dict(d=-6), **N(12), **T(-4, sy=0.65, tilt=TILT * 0.4), **F(-55), "tail": dict(turn=-15), **SHUT}),
        (28, {"upper": dict(d=19), "body": dict(sy=0.9), "leg": dict(sy=0.15), "kick": dict(d=-9), **N(22), **T(0, sy=(0.4, 0.75), tilt=TILT, f=-4), **F((-88, -110)), "tail": dict(turn=10), **SHUT}),
        (32, {"upper": dict(d=17), "leg": dict(sy=0.15), "kick": dict(d=-8), **N(14), **T(0, sy=(0.55, 0.9), tilt=TILT, f=-4), **F((-76, -96)), "tail": dict(turn=-6), **SHUT}),
        (36, {"upper": dict(d=19), "body": dict(sy=0.93), "leg": dict(sy=0.15), "kick": dict(d=-9), **N(22), **T(0, sy=(0.42, 0.78), tilt=TILT, f=-4), **F((-90, -114)), "tail": dict(turn=6), **SHUT}),
    ]),
}
