SPRITE = "black2-white2/0088-grimer.spu"
# Grimer: a heap of sludge. It rears back and swats with its raised arm, flattens away when struck,
# and melts into a puddle when it faints.
GROUPS = {
    # the heap above the puddle it sits in
    "upper": dict(front=["karada01", "atama", "ago", "te01", "te02"],
                  back=["body2", "body4", "body3", "ago", "l-arm", "r-arm"],
                  pivot=dict(front=(4, 0), back=(0, 0))),
    "base": dict(front=["karada02"], back=["body1"], pivot=dict(front=(4, 0), back=(0, 0))),
    "head": dict(front=["atama", "ago"], back=["body3", "ago"], pivot=dict(front=(4, -22), back=(4, -22)), parent="upper"),
    "arm": dict(front=["te01"], back=["l-arm"], pivot=dict(front=(-5, -15), back=(10, -25)), parent="upper"),
    "fist": dict(front=["te02"], back=["r-arm"], pivot=dict(front=(9, -14), back=(10, -9)), parent="upper"),
}
SWAPS = {"eyes": dict(front=("atama-overlay", {"open": "atama-eyes-open", "closed": "atama-eyes-closed"}),
                      back=("body3-overlay", {"open": "body3-eyes-open", "closed": "body3-eyes-closed"}))}
REST = {}
SHUT = {"eyes": "closed"}
# the raised arm is thin in front and swings freely; from behind it is a stub that hides a gap, so it turns less
def arm(t, k=0.5): return {"arm": dict(front=dict(turn=t), back=dict(turn=round(t * k)))}
# seen from behind the heap is several pieces side by side: widening them opens slits, so only the front widens
def heap(sy, sx=1.0, base=1.0): return {"upper": dict(front=dict(sy=sy, sx=sx), back=dict(sy=sy)), "base": dict(sx=base)}

# melting: the heap sinks and spreads; the front arm keeps its shape and falls to lie along the floor
def melt(sy, sx, a):
    return {**heap(sy, sx, round(1 + (sx - 1) * 1.15, 3)),
            "arm": dict(front=dict(turn=a, sx=round(1 / sx, 3), sy=round(1 / sy, 3), x=round((1 - sy) * 12)), back=dict()), **SHUT}

MOVES = {
    "Attack": dict(length=48, what="sinks back, then surges forward and swats its raised arm down", poses=[
        (0, REST),
        (3, {**heap(0.93, 1.03, 1.04), **arm(-10)}),
        (6, {"all": dict(f=-3), **heap(0.84, 1.07, 1.08), **arm(-25)}),
        (14, {"all": dict(f=-4), **heap(0.80, 1.09, 1.10), **arm(-32)}),
        (17, {"all": dict(f=4), **heap(1.08, 0.97), **arm(5)}),
        (20, {"all": dict(f=11), **heap(1.10, 0.96), "head": dict(front=dict(f=2), back=dict()), **arm(40), "fist": dict(front=dict(f=2), back=dict(f=4))}),
        (23, {"all": dict(f=11), **heap(0.94, 1.03, 1.05), "head": dict(front=dict(f=2), back=dict()), **arm(58), "fist": dict(front=dict(f=3), back=dict(f=5))}),
        (30, {"all": dict(f=6), **heap(0.97, 1.02, 1.03), **arm(30)}),
        (35, {"all": dict(f=2), **heap(1.03), **arm(8)}),
        (39, {**heap(0.96, 1.02, 1.02)}),
        (43, REST)]),
    "Hit": dict(length=28, what="is knocked back and flattens with its eyes shut, then wobbles upright", poses=[
        (0, REST),
        (2, {"all": dict(f=-4), **heap(0.90, 1.05, 1.05), "head": dict(f=-2), **arm(-25), "fist": dict(f=-2), **SHUT}),
        (5, {"all": dict(f=-7), **heap(0.82, 1.08, 1.08), "head": dict(f=-3), **arm(-40), "fist": dict(f=-3), **SHUT}),
        (9, {"all": dict(f=-5), **heap(0.92, 1.04, 1.04), "head": dict(f=-2), **arm(-25), **SHUT}),
        (13, {"all": dict(f=-6), **heap(0.86, 1.06, 1.06), "head": dict(f=-2), **arm(-32), **SHUT}),
        (17, {"all": dict(f=-3), **heap(1.04, 0.98), **arm(-12)}),
        (21, {"all": dict(f=-1), **heap(0.97, 1.01)}),
        (24, REST)]),
    "Faint": dict(length=58, what="sags, then melts flat into a puddle, its arm flopping to the floor, and stays there", poses=[
        (0, REST),
        (4, melt(0.93, 1.03, -8)),
        (9, melt(1.03, 0.98, 6)),
        (15, melt(0.86, 1.05, 14)),
        (20, melt(0.72, 1.10, 24)),
        (24, melt(0.60, 1.15, 34)),
        (28, melt(0.50, 1.20, 42)),
        (32, melt(0.45, 1.24, 48)),
        (37, melt(0.41, 1.27, 50)),
        (43, melt(0.44, 1.26, 50)),
        (48, melt(0.41, 1.27, 50))]),
}
