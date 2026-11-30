SPRITE = "black2-white2/0177-natu.spu"
# Natu: a round little bird that hops. It hops in and pecks, is knocked back with its eyes shut, and
# topples over backward to lie on its back with its feet in the air.
GROUPS = {
    # the ball of a body with its beak, crest, wing (and tail, from behind): squashes and tips about its base
    "upper": dict(front=["head01", "mouth01", "parts01", "l-arm01"], back=["head01", "mouth01", "parts01", "l-arm01", "tail"],
                  pivot=dict(front=(1, -7), back=(-1, -5))),
    "beak": dict(front=["mouth01"], back=["mouth01"], pivot=dict(front=(-5, -14), back=(8, -14)), parent="upper"),
    "crest": dict(front=["parts01"], back=["parts01"], pivot=dict(front=(-1, -26), back=(-4, -25)), parent="upper"),
    "wing": dict(front=["l-arm01"], back=["l-arm01"], pivot=dict(front=(4, -14), back=(3, -15)), parent="upper"),
    "tail": dict(back=["tail"], pivot=dict(back=(-8, -7)), parent="upper"),
    "feet": dict(front=["l-foot01", "r-foot01"], back=["r-foot01", "l-foot01"], pivot=dict(front=(1, -8), back=(-1, -5))),
}
SWAPS = {"eyes": dict(front=("head01-overlay", {"open": "head01-eyes-open", "closed": "head01-eyes-closed"}))}

REST = {}
SHUT = {"eyes": "closed"}
def cw(c, w, t=0): return {"crest": dict(turn=c), "wing": dict(turn=w), "tail": dict(turn=t)}
def per(front, back): return dict(front=front, back=back)

# on its back: the whole bird turned a quarter away from the foe about its feet, lifted so its back rests on
# the floor; the crest flops down to the floor and the feet stick up (the front's feet are drawn slanted)
def down(lift=0, c=0, w=0, t=80, feet=0, eyes=SHUT):
    return {"all": per(dict(turn=-90, f=3, d=-14 + lift), dict(turn=-90, f=3, d=-12 + lift)),
            **eyes, **cw(c, w, t), "crest": per(dict(turn=c - 10), dict(turn=c + 25)),
            "feet": per(dict(turn=feet - 40), dict(turn=feet))}

MOVES = {
    "Attack": dict(length=46, what="crouches, hops in and pecks, hops back", poses=[
        (0, REST),
        (3, {"upper": dict(sy=0.93), **cw(-10, -5)}),
        (6, {"all": dict(f=-2), "upper": dict(sy=0.86, sx=1.05), **cw(-25, -10, -10)}),
        (12, {"all": dict(f=-3), "upper": dict(sy=0.83, sx=1.07), **cw(-35, -12, -15)}),
        (16, {"all": dict(f=3, d=-6), "upper": dict(sy=1.08, sx=0.95), **cw(-25, 25, 10), "feet": dict(turn=-25)}),
        (19, {"all": dict(f=11, d=-2), "upper": dict(turn=20), "beak": dict(f=2), **cw(-15, -10, 5), "feet": dict(turn=-20)}),
        (22, {"all": dict(f=12), "upper": dict(turn=8, sy=0.92, sx=1.04), "beak": dict(f=1), **cw(25, 15, 10)}),
        (25, {"all": dict(f=12), "upper": dict(sy=0.88, sx=1.06), **cw(12, 0, 0)}),
        (31, {"all": dict(f=6, d=-4), "upper": dict(sy=1.04), **cw(-12, 25, -8), "feet": dict(turn=-15)}),
        (35, {"all": dict(f=1), "upper": dict(sy=0.92, sx=1.04), **cw(-6, 5)}),
        (39, REST)]),
    "Hit": dict(length=28, what="knocked back with its eyes shut, crest and wing thrown up", poses=[
        (0, REST),
        (2, {"all": dict(f=-5, d=-1), "upper": dict(sx=0.92, sy=1.04), **SHUT, **cw(30, 25, 20), "feet": dict(turn=15)}),
        (4, {"all": dict(f=-8, d=-3), "upper": dict(turn=-12), **SHUT, **cw(40, 35, 25), "feet": dict(turn=20)}),
        (7, {"all": dict(f=-7), "upper": dict(sy=0.9, sx=1.06), **SHUT, **cw(15, 15, 10)}),
        (11, {"all": dict(f=-6), "upper": dict(sy=0.95, sx=1.02), **SHUT, **cw(25, 25, 15)}),
        (15, {"all": dict(f=-5), **SHUT, **cw(10, 10, 5)}),
        (19, {"all": dict(f=-2), "upper": dict(sy=0.96), **cw(4, 5)}),
        (23, REST)]),
    "Faint": dict(length=60, what="wobbles, topples over backward and lies on its back, feet up", poses=[
        (0, REST),
        (4, {"upper": dict(sy=0.95), **SHUT, **cw(-15, -5)}),
        (9, {"all": dict(f=-1), "upper": dict(sy=0.92, sx=1.03), **SHUT, **cw(-30, 10, -10)}),
        (14, {"all": dict(f=1), "upper": dict(sy=0.96), **SHUT, **cw(-10, 20, 5)}),
        (19, {"all": dict(turn=-30, d=-1), **SHUT, **cw(0, 35, 20), "feet": dict(turn=10)}),
        (22, {"all": dict(turn=-60, f=1, d=-6), **SHUT, **cw(25, 45, 50), "feet": dict(turn=5)}),
        (25, down(lift=-4, c=25, w=20, t=90, feet=20)),
        (28, down(lift=0, c=-5, w=-15, t=75, feet=-10)),
        (31, down(lift=-2, c=12, w=10, t=85, feet=12)),
        (35, down()),
    ]),
}
