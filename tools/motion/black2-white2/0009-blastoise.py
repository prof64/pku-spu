SPRITE = "black2-white2/0009-blastoise.spu"
# Blastoise: a huge, heavy tortoise with two cannons on its shell. It pulls its head in and rams (Skull Bash),
# rocks back when struck, and crashes forward onto its belly with the shell on top.
GROUPS = {
    "upper": dict(front=["taihou1", "atama", "ago", "ude1", "karada", "o", "taihou2", "ude2"],
                  back=["r-parts01", "body01", "tail01", "l-parts01", "r-arm", "head01", "jaw01", "head02", "body02"],
                  pivot=dict(front=(8, -14), back=(0, -8))),
    "legs": dict(front=["asi1", "asi2"], back=["r-leg01", "l-leg01"], pivot=dict(front=(8, -6), back=(0, -3))),
    "head": dict(front=["atama", "ago"], back=["head01", "jaw01", "head02"], pivot=dict(front=(0, -42), back=(8, -42)), parent="upper"),
    "jaw": dict(front=["ago"], back=["jaw01"], pivot=dict(front=(0, -45), back=(8, -44)), parent="head"),
    "cannon-l": dict(front=["taihou1"], back=["l-parts01"], pivot=dict(front=(24, -42), back=(-16, -44)), parent="upper"),
    "cannon-r": dict(front=["taihou2"], back=["r-parts01"], pivot=dict(front=(-13, -52), back=(16, -36)), parent="upper"),
    # the arm held out at the foe, and the near one (hidden in the back view)
    "arm": dict(front=["ude2"], back=["r-arm"], pivot=dict(front=(-7, -42), back=(17, -33)), parent="upper"),
    "arm-near": dict(front=["ude1"], back=[], pivot=dict(front=(15, -40), back=(0, 0)), parent="upper"),
    "tail": dict(front=["o"], back=["tail01"], pivot=dict(front=(22, -20), back=(-5, -9)), parent="upper"),
}
SWAPS = {"eyes": dict(front=("atama-overlay", {"open": "atama-eyes-open", "closed": "atama-eyes-closed"}),
                      back=("head01-overlay", {"open": "head01-eyes-open", "closed": "head01-eyes-closed"}))}

def guns(f): return {"cannon-l": dict(f=f), "cannon-r": dict(f=f)}
REST = {}
SHUT = {"eyes": "closed"}
# head drawn back toward the shell, body sunk on bent legs
TUCK = {"all": dict(f=-3), "upper": dict(d=3, sy=0.95), "legs": dict(sy=0.85), "head": dict(f=-4, d=2), "arm": dict(turn=-25), "arm-near": dict(turn=-12), "cannon-l": dict(f=-1), "cannon-r": dict(f=-3)}
# face down: the whole body a quarter turn toward the foe, lifted so the belly rests on the floor
def down(bump=0, arm=-70):
    return {"all": dict(front=dict(turn=90, x=30, y=-17 + bump), back=dict(turn=90, x=-30, y=-23 + bump)), **SHUT,
            "arm": dict(turn=arm), "tail": dict(turn=-40),
            # the cannon and the head on the floor side draw in toward the shell, so nothing sinks into the ground
            "cannon-r": dict(front=dict(x=8), back=dict(x=-9)), "head": dict(front=dict(x=3), back=dict(x=-3))}

MOVES = {
    "Attack": dict(length=54, what="pulls its head in, then rams forward head first", poses=[
        (0, REST), (4, {"all": dict(f=-1), "upper": dict(d=1), "legs": dict(sy=0.94), "head": dict(f=-2, d=1), "arm": dict(turn=-10)}),
        (8, TUCK), (16, {**TUCK, "all": dict(f=-4), "upper": dict(d=4, sy=0.93), "legs": dict(sy=0.8), "head": dict(f=-5, d=3), **SHUT}),
        (20, {"all": dict(f=6, d=-2), "upper": dict(sy=1.02), "arm": dict(turn=15), **guns(-2), "tail": dict(turn=-10)}),
        (23, {"all": dict(f=14, d=-2), "arm": dict(turn=30), "arm-near": dict(turn=15), **guns(-2), "tail": dict(turn=-15)}),
        (26, {"all": dict(f=15), "upper": dict(d=2, sy=0.96), "legs": dict(sy=0.9), "head": dict(d=1), "arm": dict(turn=35), "arm-near": dict(turn=20), **guns(1)}),
        (33, {"all": dict(f=14), "upper": dict(d=1), "legs": dict(sy=0.95), "arm": dict(turn=20), "arm-near": dict(turn=10)}),
        (38, {"all": dict(f=7, d=-1), "arm": dict(turn=5)}),
        (43, {"upper": dict(d=1), "legs": dict(sy=0.94), "arm": dict(turn=-5)}), (47, REST)]),
    "Hit": dict(length=32, what="rocks back on its heels, head thrown back, eyes shut", poses=[
        (0, REST),
        (2, {"all": dict(f=-4, d=-1), "head": dict(f=-3, d=-1), **SHUT, "arm": dict(turn=-30), "arm-near": dict(turn=-15), "cannon-r": dict(f=-2), "tail": dict(turn=12)}),
        (5, {"all": dict(f=-7), "upper": dict(d=2, sy=0.95), "legs": dict(sy=0.88), "head": dict(f=-5), **SHUT, "arm": dict(turn=-50), "arm-near": dict(turn=-25), "cannon-r": dict(f=-3), "tail": dict(turn=20)}),
        (10, {"all": dict(f=-6), "upper": dict(d=1, sy=0.97), "legs": dict(sy=0.93), "head": dict(f=-3), **SHUT, "arm": dict(turn=-35), "arm-near": dict(turn=-15), "cannon-r": dict(f=-2), "tail": dict(turn=10)}),
        (14, {"all": dict(f=-7), "upper": dict(d=2, sy=0.96), "legs": dict(sy=0.9), "head": dict(f=-4), **SHUT, "arm": dict(turn=-42), "arm-near": dict(turn=-20), "cannon-r": dict(f=-3), "tail": dict(turn=14)}),
        (20, {"all": dict(f=-3), "head": dict(f=-1), "arm": dict(turn=-15)}), (26, REST)]),
    "Faint": dict(length=62, what="sags, its knees give, and it crashes forward onto its belly", poses=[
        (0, REST), (6, {"upper": dict(d=1), "legs": dict(sy=0.94), "head": dict(f=-2), **SHUT, "arm": dict(turn=15)}),
        (13, {"upper": dict(d=3, sy=0.97), "all": dict(f=1), "legs": dict(sy=0.84), "head": dict(f=-1, d=1), **SHUT, "arm": dict(turn=35), "arm-near": dict(turn=10), **guns(1)}),
        (20, {"upper": dict(d=5, sy=0.94), "all": dict(f=2), "legs": dict(sy=0.74), "head": dict(d=1), **SHUT, "arm": dict(turn=50), "arm-near": dict(turn=20), **guns(2)}),
        (26, {"all": dict(front=dict(turn=30, x=6, y=-3), back=dict(turn=30, x=-6, y=-6)), **SHUT, "arm": dict(turn=20)}),
        (29, {"all": dict(front=dict(turn=60, x=17, y=-9), back=dict(turn=60, x=-17, y=-15)), **SHUT, "arm": dict(turn=-30)}),
        (32, down(0, -50)), (35, down(-4, -60)), (39, down(0)), (42, down(-1)), (45, down(0))]),
}
