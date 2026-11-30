SPRITE = "black2-white2/0156-quilava.spu"
# Quilava: a long, low, quick fire weasel with a flame on its head and one on its rump. It crouches low
# as its flames flare and dashes headlong into the foe; is knocked back with its head thrown up and its
# ears flat; and faints by sinking flat on its belly, its head dropping to the floor as its flames go out.
GROUPS = {
    # everything the legs carry: it sinks on them and slides as one
    "upper": dict(front=["body01", "head01", "ear01", "ef01", "ef02"],
                  back=["body01", "head01", "r-ear01", "l-ear01", "ef01", "ef02"],
                  pivot=dict(front=(3, -9), back=(-8, -6))),
    "head": dict(front=["head01", "ear01", "ef01"], back=["head01", "r-ear01", "l-ear01", "ef01"],
                 pivot=dict(front=(-8, -18), back=(2, -22)), parent="upper"),
    "ears": dict(front=["ear01"], back=["r-ear01", "l-ear01"], pivot=dict(front=(-10, -23), back=(7, -29)), parent="head"),
    # the flames grow and shrink about where they leave the head and the rump
    "hflame": dict(front=["ef01"], back=["ef01"], pivot=dict(front=(-15, -21), back=(7, -28)), parent="head"),
    "rflame": dict(front=["ef02"], back=["ef02"], pivot=dict(front=(8, -23), back=(-6, -15)), parent="upper"),
    # the legs fold (squash toward the floor) as the body sinks onto them
    "legs": dict(front=["pl-leg01", "pl-foot01", "pr-leg01", "b-leg01"], back=["pl-leg01", "pl-foot01", "b-leg01"],
                 pivot=dict(front=(0, 0), back=(0, 0))),
}
SWAPS = {"eyes": dict(front=("head01-overlay", {"open": "head01-eyes-open", "closed": "head01-eyes-closed"}),
                      back=("head01-overlay", {"open": "head01-eyes-open", "closed": "head01-eyes-closed"}))}

REST = {}
SHUT = {"eyes": "closed"}

def sink(d, back=None, **more):
    """The body lowered d pixels on folding legs. From behind its belly hangs lower (the legs are hidden
    under it), so a body lying flat sinks less there: `back`."""
    b = d if back is None else back
    fold = lambda n: round(max(0.4, 1 - n / 15), 3)
    return {"upper": dict(front=dict(d=d, **more), back=dict(d=b, **more)), "legs": dict(front=dict(sy=fold(d)), back=dict(sy=fold(b)))}
def flames(s, r=None):
    r = s if r is None else r
    return {"hflame": dict(sx=s, sy=s), "rflame": dict(sx=r, sy=r)}
def head(f=0, d=0): return {"head": dict(f=f, d=d)}
def droop(front, back, f=1):
    """The head lowered toward the floor: front and back are its own drop below the body's. Seen from the
    front its chin is already near the floor; from behind it is held high, so it falls further."""
    return {"head": dict(front=dict(f=f, d=front), back=dict(f=f, d=back))}
def ears(a): return {"ears": dict(turn=a)}

MOVES = {
    "Attack": dict(length=48, what="crouches low as its flames flare, dashes headlong into the foe, springs back", poses=[
        (0, REST),
        (3, {**sink(2), "all": dict(f=-2), **head(0, 1), **flames(1.1), **ears(-10)}),
        (6, {**sink(3), "all": dict(f=-4), **head(-1, 2), **flames(1.2), **ears(-20)}),
        (12, {**sink(4), "all": dict(f=-5), **head(-1, 2), **flames(1.3), **ears(-25)}),
        (15, {"upper": dict(sx=1.05), "all": dict(f=4, d=-2), **head(2, 1), **flames(1.2), **ears(-30)}),
        (18, {"upper": dict(sx=1.06), "all": dict(f=10, d=-1), **head(3, 1), **flames(1.1), **ears(-30)}),
        (21, {**sink(2, sx=0.97), "all": dict(f=11), **head(2, 2), **flames(1.15), **ears(-20)}),
        (27, {**sink(1), "all": dict(f=9), **head(1, 1), **flames(1.1), **ears(-10)}),
        (31, {"all": dict(f=5, d=-3), **head(0, -1), **ears(-5)}),
        (35, {**sink(2), "all": dict(f=1), **head(0, 1)}),
        (40, REST)]),
    "Hit": dict(length=30, what="knocked back with its head thrown up, eyes shut and ears flat, shakes, recovers", poses=[
        (0, REST),
        (2, {**sink(1), "all": dict(f=-5), **head(-2, -2), **SHUT, **ears(-30), **flames(1.2)}),
        (5, {**sink(2), "all": dict(f=-8), **head(-3, -3), **SHUT, **ears(-40), **flames(1.3)}),
        (8, {**sink(1), "all": dict(f=-6), **head(-1, -1), **SHUT, **ears(-25), **flames(1.1)}),
        (12, {**sink(2), "all": dict(f=-7), **head(-2, -2), **SHUT, **ears(-35), **flames(1.2)}),
        (17, {"all": dict(f=-4), **head(-1, 0), **SHUT, **ears(-15), **flames(0.9)}),
        (21, {**sink(1), "all": dict(f=-2), **ears(-5)}),
        (25, REST)]),
    "Faint": dict(length=60, what="sways, sinks flat on its belly, its head drops to the floor and its flames go out", poses=[
        (0, REST),
        (5, {"all": dict(f=-2), **head(-1, -1), **SHUT, **ears(-15), **flames(0.85)}),
        (11, {**sink(2), "all": dict(f=1), **droop(1, 2), **SHUT, **ears(-25), **flames(0.7)}),
        (17, {**sink(3), **droop(1, 5, 0), **SHUT, **ears(-30), **flames(0.55)}),
        (22, {**sink(5, 3), **droop(1, 8), **SHUT, **ears(-40), **flames(0.35)}),
        (25, {**sink(8, 5), **droop(1, 11), **SHUT, **ears(-45), **flames(0.2)}),
        (28, {**sink(7, 4), **droop(0, 10), **SHUT, **ears(-45), **flames(0.1)}),
        (32, {**sink(8, 4), **droop(0, 11), **SHUT, **ears(-50), **flames(0.0)}),
    ]),
}
