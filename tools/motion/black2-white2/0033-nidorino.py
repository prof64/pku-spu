SPRITE = "black2-white2/0033-nidorino.spu"
# Nidorino: a heavier horned beast on four legs. It lowers its head, charges and tosses its horn up; reels back with
# its head thrown up; and goes down front legs first, then flat on its belly with its ears flopped.
GROUPS = {
    # the trunk and its back spines: what the legs carry
    "upper": dict(front=["body1", "body2"], back=["body01", "body02"], pivot=dict(front=(5, -8), back=(-8, -6))),
    "head": dict(front=["head"], back=["head01"], pivot=dict(front=(-3, -22), back=(3, -22)), parent="upper"),
    # ear-a is the one whose green inside shows; ear-b the plain one
    "ear-a": dict(front=["mimi-r"], back=["r-ear01"], pivot=dict(front=(-9, -28), back=(14, -27)), parent="head"),
    "ear-b": dict(front=["mimi-l"], back=["l-ear01"], pivot=dict(front=(-10, -26), back=(2, -31)), parent="head"),
    # legs stand where they are and fold toward their own foot. Front pair, hind pair (the back view shows three legs).
    "leg-f1": dict(front=["l-foot01", "l-leg01"], back=["pr-foot01", "pr-leg01"], pivot=dict(front=(9, -3), back=(11, -6))),
    "leg-f2": dict(front=["r-foot01", "r-leg01"], pivot=dict(front=(-14, -6))),
    "leg-h1": dict(front=["foot-r-b"], back=["br-foot01", "br-leg01"], pivot=dict(front=(18, -7), back=(-6, -1))),
    "leg-h2": dict(front=["foot-l-b"], back=["bl-foot01", "bl-leg01"], pivot=dict(front=(0, -8), back=(-26, -5))),
}
SWAPS = {"eyes": dict(front=("head-overlay", {"open": "head-eyes-open", "closed": "head-eyes-closed"}),
                      back=("head01-overlay", {"open": "head01-eyes-open", "closed": "head01-eyes-closed"}))}

REST = {}
SHUT = {"eyes": "closed"}
# ears swept back (negative) or tipped forward; in the back view both already lean well back
def ears(a): return {"ear-a": dict(front=dict(turn=a), back=dict(turn=0.8 * a)), "ear-b": dict(front=dict(turn=a), back=dict(turn=0.6 * a))}
# flopped: the green ear back along the spines, the other forward over the face (from behind, both lie back)
def flop(k=1.0): return {"ear-a": dict(front=dict(turn=-58 * k), back=dict(turn=-62 * k)),
                         "ear-b": dict(front=dict(turn=74 * k), back=dict(turn=-38 * k))}
def fold(front=1.0, hind=1.0): return {"leg-f1": dict(sy=front), "leg-f2": dict(sy=front), "leg-h1": dict(sy=hind), "leg-h2": dict(sy=hind)}
def body(d_front, d_back, **more): return dict(front=dict(d=d_front, **more), back=dict(d=d_back, **more))

MOVES = {
    "Attack": dict(length=50, what="lowers its head, charges and tosses its horn up", poses=[
        (0, REST),
        (3, {"head": dict(d=1), **ears(-8)}),
        (6, {"all": dict(f=-3), "upper": dict(sy=0.94), "head": dict(d=2, f=-1), **ears(-20)}),
        (12, {"all": dict(f=-5), "upper": dict(sy=0.89), "head": dict(d=4, f=-1), **ears(-30)}),
        (16, {"all": dict(f=4), "head": dict(f=2, d=3), **ears(-34)}),
        (19, {"all": dict(f=12), "head": dict(f=3, d=2), **ears(-38)}),
        (22, {"all": dict(f=14, d=-2), "upper": dict(sy=1.04), "head": dict(f=3, d=-4), **ears(-12)}),
        (27, {"all": dict(f=13), "head": dict(f=2, d=-3), **ears(8)}),
        (32, {"all": dict(f=7), "head": dict(d=-1), **ears(-8)}),
        (37, {"all": dict(f=2), "upper": dict(sy=0.96), **ears(4)}),
        (41, REST)]),
    "Hit": dict(length=30, what="reels back, head thrown up, eyes shut", poses=[
        (0, REST),
        (2, {"all": dict(f=-4, d=-1), "upper": dict(sy=0.95), "head": dict(f=-2, d=-2), **SHUT, **ears(-28)}),
        (5, {"all": dict(f=-8), "upper": dict(sy=0.9), "head": dict(f=-3, d=-3), **SHUT, **ears(-40)}),
        (9, {"all": dict(f=-7), "upper": dict(sy=0.96), "head": dict(f=-2, d=-1), **SHUT, **ears(-26)}),
        (13, {"all": dict(f=-7), "upper": dict(sy=0.92), "head": dict(f=-3, d=-2), **SHUT, **ears(-34)}),
        (17, {"all": dict(f=-4), "head": dict(f=-1), **SHUT, **ears(-15)}),
        (22, {"all": dict(f=-1), **ears(-5)}),
        (26, REST)]),
    "Faint": dict(length=60, what="sways, its front legs buckle, then it drops flat on its belly, ears flopped", poses=[
        (0, REST),
        (5, {"all": dict(f=-2), "head": dict(d=1), **SHUT, **ears(-12)}),
        (11, {"all": dict(f=1), "upper": dict(sy=0.96), "head": dict(d=3), **SHUT, **ears(8)}),
        (17, {"all": dict(f=-2), "head": dict(d=1), **SHUT, **ears(-18)}),
        # the front legs go first: head and chest dip
        (23, {"upper": body(2, 1), "head": dict(d=4, f=1), **fold(0.7, 0.95), **SHUT, **flop(0.3)}),
        (27, {"upper": body(4, 3), "head": dict(d=6, f=2), **fold(0.5, 0.8), **SHUT, **flop(0.6)}),
        # then the rest: flat, with a small bounce
        (31, {"upper": body(9, 7, sy=0.92), "head": dict(front=dict(d=-1, f=2), back=dict(d=3, f=2)), **fold(0.35, 0.35), **SHUT, **flop(1.1)}),
        (35, {"upper": body(6, 5), "head": dict(front=dict(d=0, f=2), back=dict(d=3, f=2)), **fold(0.45, 0.45), **SHUT, **flop(0.85)}),
        (39, {"upper": body(8, 6), "head": dict(front=dict(d=-1, f=2), back=dict(d=3, f=2)), **fold(0.4, 0.4), **SHUT, **flop(1.0)})]),
}
