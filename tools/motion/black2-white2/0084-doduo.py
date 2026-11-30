SPRITE = "black2-white2/0084-doduo.spu"
# Doduo: a round body on two long legs, two heads on thin necks. The near head (toward the foe) is the low one
# with the long beak; the far head is the high one. It attacks with a dash and a peck, is knocked back with both
# heads whipping away, and faints by its legs giving way: the body drops to the floor and both heads flop down.
GROUPS = {
    # body, necks and heads: slide as one above the legs
    "upper": dict(front=["karada01", "neck01", "neck02", "atama01", "atama02"],
                  back=["body01", "r-neck01", "l-neck01", "r-head01", "l-head01"],
                  pivot=dict(front=(1, -16), back=(-3, -17))),
    "body": dict(front=["karada01"], back=["body01"], pivot=dict(front=(1, -15), back=(-3, -16)), parent="upper"),
    # the two legs: shorten and lean about the feet, which stay planted
    "legs": dict(front=["asi01", "asi02"], back=["l-leg01", "r-leg01"], pivot=dict(front=(4, -8), back=(-5, -8))),
    # each neck turns about where it leaves the body; its head hangs on the neck's tip and is turned back upright
    "neckN": dict(front=["neck02"], back=["r-neck01"], pivot=dict(front=(-2, -28), back=(0, -36)), parent="upper"),
    "headN": dict(front=["atama02"], back=["r-head01"], pivot=dict(front=(-13, -31), back=(13, -40)), parent="neckN"),
    "neckF": dict(front=["neck01"], back=["l-neck01"], pivot=dict(front=(2, -27), back=(-3, -31)), parent="upper"),
    "headF": dict(front=["atama01"], back=["l-head01"], pivot=dict(front=(12, -43), back=(-7, -43)), parent="neckF"),
}
SWAPS = {
    "eyesN": dict(front=("atama02-overlay", {"open": "atama02-eyes-open", "closed": "atama02-eyes-closed"}),
                  back=("r-head01-overlay", {"open": "r-head01-eyes-open", "closed": "r-head01-eyes-closed"})),
    "eyesF": dict(front=("atama01-overlay", {"open": "atama01-eyes-open", "closed": "atama01-eyes-closed"}),
                  back=("l-head01-overlay", {"open": "l-head01-eyes-open", "closed": "l-head01-eyes-closed"})),
}

def _neck(neck, head, a, tilt=0, **slide):
    """Turn a neck by a (a number, or (front, back)); the head rides its tip, upright but for `tilt`."""
    fa, ba = a if isinstance(a, tuple) else (a, a)
    return {neck: dict(front=dict(turn=fa), back=dict(turn=ba)),
            head: dict(front=dict(turn=tilt - fa, **slide), back=dict(turn=tilt - ba, **slide))}
def N(a, tilt=0, **slide): return _neck("neckN", "headN", a, tilt, **slide)
def F(a, tilt=0, **slide): return _neck("neckF", "headF", a, tilt, **slide)
SHUT = {"eyesN": "closed", "eyesF": "closed"}
REST = {}

MOVES = {
    "Attack": dict(length=48, what="crouches with both heads reared back, darts forward and pecks down with the near head", poses=[
        (0, REST),
        (3, {"upper": dict(d=1, f=-1), "legs": dict(sy=0.94), **N(-12), **F(-8)}),
        (6, {"upper": dict(d=3, f=-3), "legs": dict(sy=0.8, turn=-10), **N(-30), **F(-18)}),
        (11, {"upper": dict(d=5, f=-4), "legs": dict(sy=0.7, turn=-14), **N(-42), **F(-25)}),
        (16, {"all": dict(f=5, d=-2), "upper": dict(f=1), "legs": dict(turn=8), **N(8, f=1), **F(6)}),
        (18, {"all": dict(f=10, d=-3), "upper": dict(f=1), "legs": dict(turn=12), **N(26, f=2), **F(12)}),
        (20, {"all": dict(f=11), "upper": dict(f=1, d=2), "legs": dict(sy=0.86, turn=10), **N(40, f=3), **F(18)}),
        (26, {"all": dict(f=10), "upper": dict(f=1, d=1), "legs": dict(sy=0.92, turn=6), **N(24, f=1), **F(10)}),
        (30, {"all": dict(f=6, d=-2), **N(6), **F(2)}),
        (34, {"all": dict(f=2, d=-1), **N(-6), **F(-5)}),
        (38, {"upper": dict(d=1), "legs": dict(sy=0.94), **N(-3), **F(-2)}),
        (42, REST)]),
    "Hit": dict(length=30, what="knocked back off its feet, both heads whip away with eyes shut, then it steadies", poses=[
        (0, REST),
        (2, {"all": dict(f=-4, d=-2), "upper": dict(f=-3), "legs": dict(turn=-14), **N(-26), **F(-20), **SHUT}),
        (5, {"all": dict(f=-8, d=-1), "upper": dict(f=-5), "legs": dict(turn=-22), **N(-44), **F(-34), **SHUT}),
        (9, {"all": dict(f=-8), "upper": dict(f=-3, d=2), "legs": dict(turn=-14, sy=0.85), **N(-28), **F(-20), **SHUT}),
        (13, {"all": dict(f=-8), "upper": dict(f=-4), "legs": dict(turn=-18), **N(-36), **F(-27), **SHUT}),
        (17, {"all": dict(f=-5), "upper": dict(f=-2), "legs": dict(turn=-9), **N(-16), **F(-10), **SHUT}),
        (21, {"all": dict(f=-2, d=-1), **N(-5), **F(-4)}),
        (25, REST)]),
    "Faint": dict(length=60, what="sways, its legs give way, the body drops to the floor and both heads flop down", poses=[
        (0, REST),
        (4, {"upper": dict(f=-2), "legs": dict(turn=-8), **N(-14), **F(-10), **SHUT}),
        (10, {"upper": dict(f=2), "legs": dict(turn=8), **N(10), **F(8), **SHUT}),
        (16, {"upper": dict(f=-2, d=1), "legs": dict(turn=-8, sy=0.92), **N(-6), **F(-14), **SHUT}),
        (22, {"upper": dict(d=6), "legs": dict(sy=0.5), **N(8), **F(-28), **SHUT}),
        (25, {"upper": dict(d=11), "legs": dict(sy=0.2), **N((18, 30)), **F((-52, -62)), **SHUT}),
        (28, {"upper": dict(d=14), "body": dict(sy=0.88), "legs": dict(sy=0.15), **N((30, 56)), **F((-80, -104)), **SHUT}),
        (32, {"upper": dict(d=12), "legs": dict(sy=0.15), **N((24, 46)), **F((-70, -92)), **SHUT}),
        (36, {"upper": dict(d=14), "body": dict(sy=0.92), "legs": dict(sy=0.15), **N((34, 64)), **F((-88, -118)), **SHUT}),
    ]),
}
