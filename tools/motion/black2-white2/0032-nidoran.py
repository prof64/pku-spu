SPRITE = "black2-white2/0032-nidoran.spu"
# Nidoran (male): a small horned rabbit on four legs. It crouches and springs horn first, flinches back with its
# ears flat, and its legs give way: it drops on its belly with its ears flopped.
GROUPS = {
    # everything the legs carry
    "upper": dict(front=["body", "body2"], back=["hire-r", "hire-c", "hire-l", "body"],
                  pivot=dict(front=(4, -3), back=(-2, -3))),
    "head": dict(front=["head"], back=["head"], pivot=dict(front=(4, -14), back=(3, -14)), parent="upper"),
    # ear-a is the one whose green inside shows; ear-b the plain one
    "ear-a": dict(front=["mimi-r"], back=["ear-r"], pivot=dict(front=(2, -16), back=(5, -21)), parent="head"),
    "ear-b": dict(front=["mimi-l"], back=["ear-l"], pivot=dict(front=(-3, -17), back=(2, -22)), parent="head"),
    # the feet stay on the floor; they fold (squash toward the floor) when it drops
    "legs": dict(front=["hand-l", "hand-r", "foot-r"], back=["foot-r", "foot-l", "foot-fr"],
                 pivot=dict(front=(0, -1), back=(0, -1))),
}
SWAPS = {"eyes": dict(front=("head-overlay", {"open": "head-eyes-open", "closed": "head-eyes-closed"}),
                      back=("head-overlay", {"open": "head-eyes-open", "closed": "head-eyes-closed"}))}

# ears swept back (negative) or tipped forward. The ear that already leans back at rest (the green one in front,
# the plain one behind) has less far to go.
def ears(a): return {"ear-a": dict(front=dict(turn=a), back=dict(turn=a)), "ear-b": dict(front=dict(turn=a), back=dict(turn=0.7 * a))}
# flopped: one ear back along the body, the other forward over the face
def flop(k=1.0): return {"ear-a": dict(front=dict(turn=-72 * k), back=dict(turn=-80 * k)),
                         "ear-b": dict(front=dict(turn=70 * k), back=dict(turn=-50 * k))}
def drop(k, head_f=0, head_b=0):
    """Legs folded and the body down on them: k from 0 (standing) to 1 (on its belly)."""
    return {"upper": dict(front=dict(d=6 * k), back=dict(d=3 * k)), "legs": dict(sy=1 - 0.55 * k),
            "head": dict(front=dict(d=-5 * k + head_f), back=dict(d=3 * k + head_b))}
REST = {}
SHUT = {"eyes": "closed"}

MOVES = {
    "Attack": dict(length=48, what="crouches, springs forward horn first, hops back", poses=[
        (0, REST),
        (3, {"upper": dict(sy=0.94), **ears(-10)}),
        (6, {"all": dict(f=-2), "upper": dict(sy=0.87), **ears(-25)}),
        (12, {"all": dict(f=-3), "upper": dict(sy=0.83), "head": dict(d=1), **ears(-32)}),
        (16, {"all": dict(f=5, d=-4), "upper": dict(sy=1.06), "head": dict(f=1), **ears(-36)}),
        (19, {"all": dict(f=11, d=-5), "head": dict(f=2, d=1), **ears(-42)}),
        (22, {"all": dict(f=12, d=-2), "head": dict(f=2, d=1), **ears(-30)}),
        (26, {"all": dict(f=11), "upper": dict(sy=0.9), **ears(10)}),
        (31, {"all": dict(f=5, d=-3), **ears(-10)}),
        (36, {"upper": dict(sy=0.93), **ears(6)}),
        (40, REST)]),
    "Hit": dict(length=28, what="knocked back with its eyes shut and its ears flat", poses=[
        (0, REST),
        (2, {"all": dict(f=-4, d=-1), "upper": dict(sy=0.93), **SHUT, **ears(-30)}),
        (5, {"all": dict(f=-7), "upper": dict(sy=0.9), **SHUT, **ears(-42)}),
        (9, {"all": dict(f=-6), "upper": dict(sy=0.96), **SHUT, **ears(-28)}),
        (13, {"all": dict(f=-6), "upper": dict(sy=0.92), **SHUT, **ears(-36)}),
        (17, {"all": dict(f=-3), **SHUT, **ears(-15)}),
        (21, {"all": dict(f=-1), **ears(-5)}),
        (24, REST)]),
    "Faint": dict(length=58, what="wobbles, its legs give way and it drops on its belly, ears flopped", poses=[
        (0, REST),
        (5, {"all": dict(f=-2), "head": dict(d=1), **SHUT, **ears(-12)}),
        (10, {"all": dict(f=1), "upper": dict(sy=0.95), "head": dict(d=2), **SHUT, **ears(8)}),
        (16, {"all": dict(f=-2), "head": dict(d=1), **SHUT, **ears(-20)}),
        (22, {**drop(0.35, 2, 2), **SHUT, **flop(0.3)}),
        (26, {**drop(0.7, 2, 2), **SHUT, **flop(0.6)}),
        (30, {**drop(1.15), "upper": dict(front=dict(d=7, sy=0.9), back=dict(d=4, sy=0.9)), **SHUT, **flop(1.1)}),
        (34, {**drop(0.85), **SHUT, **flop(0.85)}),
        (38, {**drop(1.0), **SHUT, **flop(1.0)})]),
}
