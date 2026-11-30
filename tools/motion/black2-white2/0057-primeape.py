SPRITE = "black2-white2/0057-primeape.spu"
# Primeape: a big furious ball of fur on two braced legs, a fist cocked toward the foe and one held at its side.
# It attacks with a lunging haymaker, is knocked back on its heels, and faints by toppling over backward.
GROUPS = {
    # the ball with its ears, snout and arms: slides and squashes over the legs, which stay braced
    "upper": dict(front=["atama", "hana", "mimi01", "mimi02", "te01", "te02"],
                  back=["head01", "r-ear01", "l-ear01", "r-arm01", "l-arm01"],
                  pivot=dict(front=(6, -12), back=(0, -9))),
    # the fist on the foe's side (the one that punches)
    "punch": dict(front=["te01"], back=["r-arm01"], pivot=dict(front=(-8, -35), back=(17, -32)), parent="upper"),
    # the fist on the far side
    "guard": dict(front=["te02"], back=["l-arm01"], pivot=dict(front=(18, -27), back=(-14, -29)), parent="upper"),
    "ear-near": dict(front=["mimi01"], back=["r-ear01"], pivot=dict(front=(-4, -44), back=(10, -41)), parent="upper"),
    "ear-far": dict(front=["mimi02"], back=["l-ear01"], pivot=dict(front=(11, -44), back=(-8, -44)), parent="upper"),
    # the leg that ends up on top when it lies on its side: it sinks toward the floor
    "leg-top": dict(front=["asi01"], back=["r-leg01"], pivot=dict(front=(-7, -21), back=(13, -19))),
}
SWAPS = {"eyes": dict(front=("atama-overlay", {"open": "atama-eyes-open", "closed": "atama-eyes-closed"}))}
REST = {}
SHUT = {"eyes": "closed"}

def ears(a): return {"ear-near": dict(turn=a), "ear-far": dict(turn=a)}

# Toward the foe is down the screen from the front and up the screen from the back: the punching fist is cocked
# up in the front view and down in the back view, and thrown the other way; the far fist swings against it.
def swing(cock, reach=0, stretch=1.0, back=0):
    return {"punch": dict(front=dict(turn=-cock, f=reach, sx=stretch), back=dict(turn=cock * 0.7, f=reach, sx=stretch)),
            "guard": dict(front=dict(turn=back), back=dict(turn=-back))}

# flat on its side, fallen away from the foe: a quarter turn about the feet, lifted until the flank is on the floor;
# the upper fist thrown back over its head, the one underneath lying along the floor
def down(lift=0, ear=-30, leg=30):
    return {"all": dict(front=dict(turn=-90, d=-27 + lift, f=4), back=dict(turn=-90, d=-22 + lift, f=12)), **SHUT, **ears(ear),
            "punch": dict(turn=-90), "guard": dict(front=dict(turn=70), back=dict(turn=70, y=-12, x=-3)), "leg-top": dict(turn=leg)}

MOVES = {
    "Attack": dict(length=52, what="sinks and cocks its fist, lunges and throws a haymaker, steps back", poses=[
        (0, REST),
        (3, {"upper": dict(d=1, sy=0.97), **swing(15, -1), **ears(-8)}),
        (6, {"all": dict(f=-3), "upper": dict(d=2, sy=0.94), **swing(35, -3), **ears(-15)}),
        (10, {"all": dict(f=-5), "upper": dict(d=3, sy=0.91), **swing(50, -4, 1.0, -10), **ears(-22)}),
        (16, {"all": dict(f=-5), "upper": dict(d=4, sy=0.89), **swing(58, -4, 1.0, -14), **ears(-25)}),
        (19, {"all": dict(f=4, d=-2), "upper": dict(sy=1.04), **swing(10, 2, 1.1, 10), **ears(-30)}),
        (22, {"all": dict(f=13, d=-1), "upper": dict(sy=1.02), **swing(-35, 5, 1.25, 25), **ears(-20)}),
        (25, {"all": dict(f=13), "upper": dict(d=3, sy=0.92), **swing(-40, 5, 1.12, 30), **ears(18)}),
        (31, {"all": dict(f=12), "upper": dict(d=1, sy=0.97), **swing(-25, 3, 1.0, 18), **ears(6)}),
        (35, {"all": dict(f=6, d=-2), **swing(-8, 0, 1.0, 6), **ears(-8)}),
        (39, {"upper": dict(d=2, sy=0.95), **swing(8), **ears(-5)}),
        (43, REST)]),
    "Hit": dict(length=30, what="rocked back on its heels with its eyes shut and fists thrown wide, then steadies", poses=[
        (0, REST),
        (2, {"all": dict(f=-5, d=-1), "upper": dict(sy=1.03), **SHUT, **swing(30, 0, 1.0, 20), **ears(-25)}),
        (5, {"all": dict(f=-9), "upper": dict(d=3, sy=0.91), **SHUT, **swing(42, 0, 1.0, 28), **ears(-35)}),
        (9, {"all": dict(f=-7), "upper": dict(d=1, sy=0.96), **SHUT, **swing(28, 0, 1.0, 18), **ears(-20)}),
        (13, {"all": dict(f=-8), "upper": dict(d=2, sy=0.93), **SHUT, **swing(36, 0, 1.0, 24), **ears(-28)}),
        (18, {"all": dict(f=-4), "upper": dict(d=1, sy=0.97), **swing(14, 0, 1.0, 8), **ears(-10)}),
        (24, REST)]),
    "Faint": dict(length=60, what="staggers with its fists dropping, sags, then topples over backward and lies flat", poses=[
        (0, REST),
        (5, {"upper": dict(f=-2), **SHUT, **swing(-15, 0, 1.0, -10), **ears(-10)}),
        (11, {"upper": dict(f=2, d=1), **SHUT, **swing(-30, 0, 1.0, -20), **ears(-18)}),
        (17, {"upper": dict(f=-2, d=3, sy=0.93), **SHUT, **swing(-45, 0, 1.0, -30), **ears(-25)}),
        (23, {"all": dict(front=dict(turn=-30, d=-11), back=dict(turn=-30, d=-10, f=3)), **SHUT, **ears(-30), "punch": dict(turn=-20), "guard": dict(turn=20)}),
        (26, {"all": dict(front=dict(turn=-60, d=-21, f=2), back=dict(turn=-60, d=-19, f=7)), **SHUT, **ears(-35), "punch": dict(turn=-55), "guard": dict(turn=45), "leg-top": dict(turn=10)}),
        (29, down(leg=20)),
        (32, down(-3, -20, leg=24)),
        (36, down())]),
}
