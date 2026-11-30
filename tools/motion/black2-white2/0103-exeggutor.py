SPRITE = "black2-white2/0103-exeggutor.spu"
# Exeggutor: a walking palm, three heavy heads under a crown of leaves on a short trunk with two stumpy legs.
# It swings its heads down like a mallet, reels with its leaves flung, and topples like a felled tree.
GROUPS = {
    # the trunk and everything on it, about the hips; the feet are left out so they stay planted
    "upper": dict(front=["body"], back=["body"], pivot=dict(front=(1, -10), back=(1, -10))),
    "crown": dict(front=["head01", "head02", "head03", "kusa03"], back=["kao1", "kao2", "kusa-c", "kusa-l3", "kusa-r3"],
                  pivot=dict(front=(1, -30), back=(1, -30)), parent="upper"),
    # the upper pair of leaves on each side, and the pair that hangs out level: they fold by different amounts
    "leaf-foe": dict(front=["kusa01"], back=["kusa-r2"], pivot=dict(front=(-2, -42), back=(4, -42)), parent="crown"),
    "leaf-away": dict(front=["kusa02"], back=["kusa-l1"], pivot=dict(front=(6, -42), back=(-2, -42)), parent="crown"),
    "low-foe": dict(front=["kusa05"], back=["kusa-r1"], pivot=dict(front=(-4, -40), back=(4, -40)), parent="crown"),
    "low-away": dict(front=["kusa04"], back=["kusa-l2"], pivot=dict(front=(6, -40), back=(-2, -40)), parent="crown"),
}
OC = lambda o: {"open": o + "-eyes-open", "closed": o + "-eyes-closed"}
SWAPS = {
    "e1": dict(front=("head01-overlay", OC("head01")), back=("kao2-overlay", OC("kao2"))),
    "e2": dict(front=("head02-overlay", OC("head02"))),
    "e3": dict(front=("head03-overlay", OC("head03"))),
}
SHUT = {k: "closed" for k in SWAPS}
REST = {}
def leaves(foe, away=None):
    away = foe if away is None else away
    return {"leaf-foe": dict(turn=foe), "leaf-away": dict(turn=away), "low-foe": dict(turn=foe), "low-away": dict(turn=away)}
def crown(f=0, d=0, db=None): return {"crown": dict(front=dict(f=f, d=d), back=dict(f=f, d=d if db is None else db))}
# felled: the whole tree turned a quarter away from the foe, leaves folded shut along the ground
def down(df, db, ff=16, fb=22, fold=24, low=58):
    return {"all": dict(front=dict(turn=-90, f=ff, d=df), back=dict(turn=-90, f=fb, d=db)), **SHUT,
            "leaf-foe": dict(turn=-fold), "leaf-away": dict(turn=fold), "low-foe": dict(turn=-low), "low-away": dict(turn=low)}

MOVES = {
    "Attack": dict(length=50, what="rears its heads back, steps in and swings them down like a mallet", poses=[
        (0, REST),
        (3, {"upper": dict(sy=0.96), **leaves(-8)}),
        (7, {"upper": dict(sy=0.93, f=-2), **crown(f=-3, d=1), **leaves(-18, -24)}),
        (14, {"upper": dict(sy=0.91, f=-3), **crown(f=-4, d=1), **leaves(-24, -30)}),
        (18, {"all": dict(f=3, d=-2), "upper": dict(sy=1.05), **crown(f=1, d=-3), **leaves(-32, -36)}),
        (21, {"all": dict(f=8), "upper": dict(turn=10), **crown(f=4, d=3, db=0), **leaves(25, 20)}),
        (24, {"all": dict(f=8), "upper": dict(turn=12, sy=0.96), **crown(f=5, d=4, db=0), **leaves(38, 30)}),
        (30, {"all": dict(f=6), "upper": dict(sy=0.96), **crown(f=2, d=2, db=0), **leaves(14, 10)}),
        (36, {"all": dict(f=3, d=-1), **leaves(-10)}),
        (41, {**leaves(-4)}),
        (45, REST)]),
    "Hit": dict(length=30, what="reels back, heads knocked away and leaves flung forward, eyes shut", poses=[
        (0, REST),
        (2, {"all": dict(f=-3), "upper": dict(f=-2, sy=0.96), **crown(f=-3), **SHUT, **leaves(22, 16)}),
        (5, {"all": dict(f=-5), "upper": dict(f=-3, sy=0.93, turn=-7), **crown(f=-4, d=1), **SHUT, **leaves(36, 28)}),
        (9, {"all": dict(f=-5), "upper": dict(f=-2, turn=-4), **crown(f=-3), **SHUT, **leaves(-14, -10)}),
        (13, {"all": dict(f=-5), "upper": dict(f=-2, sy=0.97), **crown(f=-3), **SHUT, **leaves(10, 6)}),
        (18, {"all": dict(f=-2), "upper": dict(f=-1), **leaves(-5)}),
        (24, REST)]),
    "Faint": dict(length=62, what="sways, then topples backward like a felled tree and lies on its side, leaves folded", poses=[
        (0, REST),
        (5, {**SHUT, "upper": dict(f=2), **crown(f=2), **leaves(10)}),
        (11, {**SHUT, "upper": dict(f=-2), **crown(f=-3), **leaves(-14)}),
        (17, {**SHUT, "upper": dict(f=1, sy=0.95), **crown(f=2, d=1), **leaves(8)}),
        (23, {**SHUT, "upper": dict(f=-3, sy=0.93), **crown(f=-5, d=1), **leaves(-20)}),
        (28, {**SHUT, "all": dict(turn=-30, f=4), **leaves(15)}),
        (31, {**SHUT, "all": dict(front=dict(turn=-60, f=10, d=-8), back=dict(turn=-60, f=12, d=-2)), **leaves(25)}),
        (34, down(-22, -6)),
        (37, down(-25, -9, fold=14, low=42)),
        (41, down(-22, -6)),
    ]),
}
