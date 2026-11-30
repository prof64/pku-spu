SPRITE = "black2-white2/0026-raichu.spu"
# Raichu: stands upright on two feet, long cord tail ending in a lightning bolt. It leaps in and whips the
# bolt down at the foe, is knocked back with its eyes shut, and topples forward onto its side.
GROUPS = {
    # everything above the feet: squashes and slides as one (never turned: that would ruin head and body)
    "upper": dict(front=["karada", "atama", "mimi01", "mimi02", "te01", "te02", "asi02", "asi901", "o01", "o02"],
                  back=["body", "head", "ear-r", "ear-l", "hand-r", "hand-l", "leg-r", "leg-l", "tail-a", "tail-b", "tail-c"],
                  pivot=dict(front=(-2, -3), back=(-3, -2))),
    "head": dict(front=["atama", "mimi01", "mimi02"], back=["head", "ear-r", "ear-l"], pivot=dict(front=(-3, -36), back=(-1, -36)), parent="upper"),
    # the ear and the arm on the foe's side, and the ones on the far side
    "ear-a": dict(front=["mimi02"], back=["ear-r"], pivot=dict(front=(-4, -48), back=(5, -53)), parent="head"),
    "ear-b": dict(front=["mimi01"], back=["ear-l"], pivot=dict(front=(9, -49), back=(-10, -49)), parent="head"),
    "arm-a": dict(front=["te01"], back=["hand-r"], pivot=dict(front=(-10, -36), back=(8, -36)), parent="upper"),
    "arm-b": dict(front=["te02"], back=["hand-l"], pivot=dict(front=(8, -35), back=(-12, -37)), parent="upper"),
    # the lightning bolt at the end of the tail, about where it meets the cord
    "bolt": dict(front=["o01"], back=["tail-a"], pivot=dict(front=(-16, -22), back=(8, -23)), parent="upper"),
    # the loop of tail cord: in front about where it leaves the body, in back about where it meets the bolt
    "cord": dict(front=["o02"], back=["tail-b", "tail-c"], pivot=dict(front=(-2, -24), back=(8, -23)), parent="upper"),
}
# the back view has no face
SWAPS = {"eyes": dict(front=("atama-overlay", {"open": "atama-eyes-open", "closed": "atama-eyes-closed"}))}
def ears(a, b=None): return {"ear-a": dict(turn=a), "ear-b": dict(turn=a if b is None else b)}
def arms(a, b=None): return {"arm-a": dict(turn=a), "arm-b": dict(turn=a if b is None else b)}
def bolt(a): return {"bolt": dict(turn=a)}
REST = {}
SHUT = {"eyes": "closed"}
CROUCH = {"upper": dict(sy=0.86), **SHUT, **ears(-25), **arms(-20), **bolt(-22)}
# on its side: the whole body a quarter turn toward the foe, lifted so its flank rests on the floor,
# ears and arms limp, the bolt lying flat on the ground behind it
def down(lift=0, e=-40, b=-215):
    return {"all": dict(front=dict(turn=90, d=-17 + lift), back=dict(turn=90, d=-14 + lift, f=-6)), **SHUT, **ears(e), **arms(-50),
            **bolt(b), "cord": dict(front=dict(turn=-90), back=dict(sx=0.6))}

MOVES = {
    "Attack": dict(length=50, what="crouches, leaps in and whips its bolt tail down at the foe, hops back", poses=[
        (0, REST),
        (3, {"upper": dict(sy=0.94), **ears(-10), **bolt(-8)}),
        (6, CROUCH),
        (13, {**CROUCH, "upper": dict(sy=0.83), **bolt(-28)}),
        (17, {"all": dict(f=4, d=-4), "upper": dict(sy=1.06), "head": dict(f=1), **ears(12), **arms(15), **bolt(5)}),
        (20, {"all": dict(f=10, d=-6), "upper": dict(sy=1.05), "head": dict(f=2), **ears(22), **arms(30), **bolt(38)}),
        (23, {"all": dict(f=11), "upper": dict(sy=0.9), "head": dict(f=2), **ears(10), **arms(20), **bolt(55)}),
        (29, {"all": dict(f=11), "upper": dict(sy=0.94), "head": dict(f=1), **ears(4), **arms(10), **bolt(48)}),
        (33, {"all": dict(f=5, d=-3), **ears(-10), **arms(-8), **bolt(18)}),
        (38, {"upper": dict(sy=0.94), **ears(-6), **bolt(-6)}),
        (42, REST)]),
    "Hit": dict(length=28, what="knocked back with its eyes shut, ears and arms flung forward, then steadies", poses=[
        (0, REST),
        (2, {"all": dict(f=-3), "upper": dict(sy=0.95), "head": dict(f=-2), **SHUT, **ears(22), **arms(28), **bolt(14)}),
        (5, {"all": dict(f=-6), "upper": dict(sy=0.92), "head": dict(f=-3, d=-1), **SHUT, **ears(34), **arms(42), **bolt(24)}),
        (8, {"all": dict(f=-5), "upper": dict(sy=0.96), "head": dict(f=-2), **SHUT, **ears(16), **arms(24), **bolt(10)}),
        (12, {"all": dict(f=-6), "upper": dict(sy=0.94), "head": dict(f=-3), **SHUT, **ears(24), **arms(32), **bolt(16)}),
        (16, {"all": dict(f=-3), "upper": dict(sy=0.97), "head": dict(f=-1), **SHUT, **ears(-8), **arms(10), **bolt(-6)}),
        (20, {"all": dict(f=-1), **ears(-4)}),
        (23, REST)]),
    "Faint": dict(length=60, what="sways, its knees give, topples forward onto its side and lies still", poses=[
        (0, REST),
        (5, {"head": dict(f=-2), **SHUT, **ears(-12), **arms(-15)}),
        (11, {"upper": dict(sy=0.97), "head": dict(f=2), **SHUT, **ears(-25), **arms(-30), **bolt(-10)}),
        (17, {"upper": dict(sy=0.9), "head": dict(f=-1, d=1), **SHUT, **ears(-35), **arms(-45), **bolt(-20)}),
        (23, {"upper": dict(sy=0.86), "head": dict(f=1, d=2), **SHUT, **ears(-40), **arms(-50), **bolt(-28)}),
        (27, {"all": dict(front=dict(turn=30, d=-3), back=dict(turn=30, d=-4, f=-2)), **SHUT, **ears(-40), **arms(-50), **bolt(-60)}),
        (30, {"all": dict(front=dict(turn=60, d=-10), back=dict(turn=60, d=-10, f=-4)), **SHUT, **ears(-40), **arms(-50), **bolt(-140), "cord": dict(front=dict(turn=-45), back=dict(sx=0.8))}),
        (33, down()),
        (36, down(lift=-3, e=-30, b=-205)),
        (40, down())]),
}
