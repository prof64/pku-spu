SPRITE = "black2-white2/0036-clefable.spu"
# Clefable: a tall fairy with wings and both arms out. It flutters up and body-slams, reels when struck,
# and sinks onto its legs before keeling over on its back.
GROUPS = {
    # everything above the legs squashes and slides as one; legs and feet stay planted
    "upper": dict(front=["body", "hear", "mouth01", "mimi", "mimi-l", "hand-l1", "hand-r1", "wing", "wing1", "tail"],
                  back=["body01", "head01", "r-ear01", "l-ear01", "r-arm01", "l-arm01", "r-wings01", "l-wings01", "tail01"],
                  pivot=dict(front=(4, -8), back=(3, -7))),
    # "near" is the foe's side: screen left in the front view, screen right in the back view
    "ear-near": dict(front=["mimi-l"], back=["r-ear01"], pivot=dict(front=(-2, -40), back=(9, -41)), parent="upper"),
    "ear-far": dict(front=["mimi"], back=["l-ear01"], pivot=dict(front=(10, -40), back=(-1, -40)), parent="upper"),
    "arm-near": dict(front=["hand-l1"], back=["r-arm01"], pivot=dict(front=(-7, -31), back=(17, -28)), parent="upper"),
    "arm-far": dict(front=["hand-r1"], back=["l-arm01"], pivot=dict(front=(11, -30), back=(-9, -28)), parent="upper"),
    "wing-near": dict(front=["wing"], back=["r-wings01"], pivot=dict(front=(-9, -35), back=(5, -32)), parent="upper"),
    "wing-far": dict(front=["wing1"], back=["l-wings01"], pivot=dict(front=(16, -34), back=(-4, -33)), parent="upper"),
    "tail": dict(front=["tail"], back=["tail01"], pivot=dict(front=(14, -18), back=(-3, -12)), parent="upper"),
}
SWAPS = {"eyes": dict(front=("body-overlay", {"open": "body-eyes-open", "closed": "body-eyes-closed"})),
         "mouth": dict(front=("mouth01", {"open": "mouth01", "shut": "mouth01-2"}))}

# both sides lifting (positive) or drooping (negative) together: the two sides turn opposite ways
def ears(a): return {"ear-near": dict(turn=-a), "ear-far": dict(turn=a)}
def arms(a): return {"arm-near": dict(turn=-a), "arm-far": dict(turn=a)}
def wings(a): return {"wing-near": dict(turn=-a), "wing-far": dict(turn=a)}
# both ears swept the same way (negative: blown back, away from the foe)
def swept(a): return {"ear-near": dict(turn=a), "ear-far": dict(turn=a)}
REST = {}
SHUT = {"eyes": "closed"}
# on its back: turned a quarter away from the foe, flattened, slid toward the foe so it stays in the frame,
# lifted so it rests on the floor. The ear, wing and arm underneath (the far side) fold against the body.
def down(lift, flat=0.85, arm=20, wing=-45, ear=-40):
    return {"all": dict(front=dict(turn=-90, d=lift[0], sx=flat, f=6), back=dict(turn=-90, d=lift[1], sx=flat, f=12)),
            **SHUT, "mouth": "shut", "arm-near": dict(turn=-arm), "arm-far": dict(turn=-40),
            "wing-near": dict(turn=-wing), "wing-far": dict(turn=-70),
            "ear-near": dict(turn=-ear), "ear-far": dict(turn=-100), "tail": dict(turn=-8)}

MOVES = {
    "Attack": dict(length=56, what="crouches with wings folded, flutters up and forward, slams down on the foe, hops back", poses=[
        (0, REST),
        (3, {"upper": dict(sy=0.95), **arms(-8), **wings(-10), **ears(-5), "mouth": "shut"}),
        (6, {"all": dict(f=-2), "upper": dict(sy=0.89, sx=1.04), **arms(-18), **wings(-22), **ears(-7), "mouth": "shut", "tail": dict(turn=-8)}),
        (13, {"all": dict(f=-3), "upper": dict(sy=0.86, sx=1.05), **arms(-22), **wings(-28), **ears(-9), "mouth": "shut", "tail": dict(turn=-10)}),
        (17, {"all": dict(front=dict(f=2, d=-7), back=dict(f=2, d=-5)), "upper": dict(sy=1.05), **arms(20), **wings(30), **ears(8)}),
        (20, {"all": dict(front=dict(f=7, d=-13), back=dict(f=7, d=-8)), "upper": dict(sy=1.04), **arms(30), **wings(-15), **ears(12), "tail": dict(turn=10)}),
        (23, {"all": dict(front=dict(f=11, d=-13), back=dict(f=11, d=-8)), **arms(35), **wings(35), **ears(10), "tail": dict(turn=12)}),
        (26, {"all": dict(f=13, d=-5), "upper": dict(sy=1.03), **arms(15), **wings(10), **ears(18)}),
        (28, {"all": dict(f=13), "upper": dict(sy=0.84, sx=1.07), **arms(-25), **wings(-25), **ears(-10), **SHUT}),
        (32, {"all": dict(f=13), "upper": dict(sy=0.9, sx=1.04), **arms(-15), **wings(-12), **ears(-4)}),
        (38, {"all": dict(f=7, d=-5), **arms(12), **wings(20), **ears(6)}),
        (43, {"all": dict(f=2, d=-2), **arms(5), **wings(-8)}),
        (47, {"upper": dict(sy=0.95), **wings(5)}),
        (51, REST)]),
    "Hit": dict(length=30, what="knocked back with eyes shut, ears swept back and arms thrown up", poses=[
        (0, REST),
        (2, {"all": dict(f=-4), "upper": dict(sy=0.96, f=-2), **SHUT, **swept(-14), **arms(18), **wings(15), "tail": dict(turn=8)}),
        (5, {"all": dict(f=-7), "upper": dict(sy=0.92, sx=1.03, f=-3), **SHUT, **swept(-22), **arms(30), **wings(28), "tail": dict(turn=14)}),
        (9, {"all": dict(f=-5), "upper": dict(sy=0.96, f=-1), **SHUT, **swept(-12), **arms(15), **wings(10), "tail": dict(turn=6)}),
        (13, {"all": dict(f=-6), "upper": dict(sy=0.94, f=-2), **SHUT, **swept(-17), **arms(22), **wings(18), "tail": dict(turn=10)}),
        (18, {"all": dict(f=-3), "upper": dict(sy=0.97, f=-1), **SHUT, **swept(-8), **arms(8), **wings(5)}),
        (22, {"all": dict(f=-1), **swept(-3)}),
        (26, REST)]),
    "Faint": dict(length=60, what="sways with eyes shut, sinks onto its legs, then keels over backward and lies still", poses=[
        (0, REST),
        (5, {"upper": dict(f=-2, sy=0.97), **SHUT, **ears(-6), **arms(-8), **wings(-8)}),
        (11, {"upper": dict(f=2, sy=0.96), **SHUT, "mouth": "shut", **ears(-12), **arms(-18), **wings(-15)}),
        (17, {"upper": dict(f=-1, d=4, sy=0.93), **SHUT, "mouth": "shut", **ears(-18), **arms(-28), **wings(-22), "tail": dict(d=-3)}),
        (22, {"upper": dict(f=-2, d=7, sy=0.9, sx=1.03), **SHUT, "mouth": "shut", **ears(-22), **arms(-35), **wings(-28), "tail": dict(d=-5)}),
        (28, {"all": dict(front=dict(turn=-30, d=-8, f=3), back=dict(turn=-30, d=-1, f=3)), **SHUT, "mouth": "shut", **ears(-25), **arms(10), **wings(-10)}),
        (31, {"all": dict(front=dict(turn=-62, d=-22, f=8), back=dict(turn=-62, d=-5, f=12)), **SHUT, "mouth": "shut",
              "ear-near": dict(turn=20), "ear-far": dict(turn=-70), **arms(25), "wing-far": dict(turn=-40)}),
        (34, down((-25, -10), 0.76, 35, 10, -25)),
        (37, down((-30, -14), 0.9, 10, -30, -50)),
        (41, down((-27, -11), 0.84))]),
}
