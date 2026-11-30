SPRITE = "black2-white2/0107-hitmonchan.spu"
# Hitmonchan: a boxer with its gloves up. It attacks with a straight right, is rocked back with its guard
# knocked open when struck, and faints by buckling at the knees and going down flat, knocked out.
GROUPS = {
    # everything above the legs
    "upper": dict(front=["kata", "kahansin", "atama", "te1", "te2", "te3", "te4"],
                  back=["arm-l", "sholder-l", "sholder-r", "body-a", "body-b", "arm-r", "hand-r", "hand-l", "head"],
                  pivot=dict(front=(2, -20), back=(0, -18))),
    "head": dict(front=["atama"], back=["head"], pivot=dict(front=(4, -39), back=(0, -37)), parent="upper"),
    # its right glove (screen left from the front, screen right from behind) and the arm piece behind it
    "punch": dict(front=["te1"], back=["hand-r"], pivot=dict(front=(-3, -34), back=(8, -32)), parent="upper"),
    "wrist": dict(front=["te3"], back=["arm-r"], pivot=dict(front=(-7, -30), back=(10, -31)), parent="upper"),
    # its left glove
    # the legs, about the hips: one drawing in front, four pieces behind. Only the fall moves them
    "legs": dict(front=["asi"], back=["leg-r", "leg-l", "foot-r", "foot-l"], pivot=dict(front=(1, -22), back=(2, -18))),
    "guard": dict(front=["te2", "te4"], back=["hand-l", "arm-l"], pivot=dict(front=(11, -34), back=(-12, -30)), parent="upper"),
}
SWAPS = {"eyes": dict(front=("atama-overlay", {"open": "atama-eyes-open", "closed": "atama-eyes-closed"}))}

REST = {}
SHUT = {"eyes": "closed"}
def jab(n): return {"punch": dict(f=n), "wrist": dict(f=round(n * 0.5))}
def down(lift_f, lift_b): return {"all": dict(front=dict(turn=-90, x=-26, d=lift_f), back=dict(turn=-90, x=26, d=lift_b)),
                                  **SHUT, "guard": dict(d=2), "head": dict(f=-1), "legs": dict(back=dict(turn=28))}

MOVES = {
    "Attack": dict(length=48, what="draws its right glove back, steps in and throws a straight punch", poses=[
        (0, REST),
        (3, {"upper": dict(sy=0.96), **jab(-2)}),
        (6, {"all": dict(f=-2), "upper": dict(sy=0.92, f=-1), **jab(-4), "guard": dict(d=-2), "head": dict(d=1)}),
        (13, {"all": dict(f=-3), "upper": dict(sy=0.9, f=-2), **jab(-5), "guard": dict(d=-3), "head": dict(d=1)}),
        (17, {"all": dict(f=3, d=-2), "upper": dict(sy=1.02, f=1), **jab(3), "guard": dict(f=-1)}),
        (19, {"all": dict(f=7, d=-1), "upper": dict(sy=1.03, f=2), **jab(9), "guard": dict(f=-2), "head": dict(f=1)}),
        (21, {"all": dict(f=8), "upper": dict(f=3), **jab(12), "guard": dict(f=-3), "head": dict(f=1)}),
        (28, {"all": dict(f=8), "upper": dict(f=2, sy=0.97), **jab(7), "guard": dict(f=-2)}),
        (32, {"all": dict(f=5), "upper": dict(sy=0.95), **jab(2)}),
        (37, {"all": dict(f=2, d=-1), **jab(-1)}),
        (41, {"upper": dict(sy=0.97)}),
        (44, REST)]),
    "Hit": dict(length=28, what="rocked back, eyes shut, guard knocked open", poses=[
        (0, REST),
        (2, {"all": dict(f=-3), "upper": dict(f=-2, sy=0.96), "head": dict(f=-2), **SHUT, "punch": dict(d=-2), "guard": dict(d=-3, f=-1)}),
        (5, {"all": dict(f=-6), "upper": dict(f=-3, sy=0.92), "head": dict(f=-3, d=1), **SHUT, "punch": dict(d=-4, f=1), "guard": dict(d=-5, f=-2)}),
        (9, {"all": dict(f=-5), "upper": dict(f=-2, sy=0.95), "head": dict(f=-2), **SHUT, "punch": dict(d=-3), "guard": dict(d=-3, f=-1)}),
        (13, {"all": dict(f=-6), "upper": dict(f=-3, sy=0.93), "head": dict(f=-3), **SHUT, "punch": dict(d=-3), "guard": dict(d=-4, f=-2)}),
        (17, {"all": dict(f=-3), "upper": dict(f=-1), "head": dict(f=-1), **SHUT, "punch": dict(d=-1), "guard": dict(d=-1)}),
        (21, {"all": dict(f=-1), "upper": dict(sy=0.97)}),
        (25, REST)]),
    "Faint": dict(length=60, what="staggers, its guard drops, its knees buckle and it goes down flat", poses=[
        (0, REST),
        (5, {"upper": dict(f=-2), "head": dict(f=-1), **SHUT}),
        (11, {"upper": dict(f=2, sy=0.97), "head": dict(f=1, d=1), **SHUT, "punch": dict(d=2), "guard": dict(d=2)}),
        (17, {"upper": dict(f=-3, sy=0.92), "head": dict(f=-2, d=1), **SHUT, "punch": dict(d=4), "guard": dict(d=4)}),
        (23, {"all": dict(front=dict(turn=-35, x=-9, d=-2), back=dict(turn=-35, x=9, d=-2)), **SHUT, "guard": dict(d=3), "punch": dict(d=3)}),
        (27, {"all": dict(front=dict(turn=-70, x=-19, d=-9), back=dict(turn=-70, x=19, d=-10)), **SHUT, "guard": dict(d=2), "punch": dict(d=2)}),
        (31, down(-17, -21)), (35, down(-20, -24)), (39, down(-17, -21))]),
}
