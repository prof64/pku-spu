SPRITE = "black2-white2/0007-squirtle.spu"
# Squirtle: a small turtle on two feet. It tackles head first, flinches back with its arms thrown up,
# and topples backward onto its shell.
GROUPS = {
    "upper": dict(front=["te01", "atama", "karada", "te02", "o"],
                  back=["tail01", "body01", "l-arm01", "r-arm01", "head01", "body02"],
                  pivot=dict(front=(4, -5), back=(0, -5))),
    "head": dict(front=["atama"], back=["head01"], pivot=dict(front=(2, -22), back=(5, -24)), parent="upper"),
    "arm-a": dict(front=["te01"], back=["l-arm01"], pivot=dict(front=(6, -18), back=(2, -21)), parent="upper"),
    "arm-b": dict(front=["te02"], back=["r-arm01"], pivot=dict(front=(-2, -18), back=(7, -19)), parent="upper"),
    "tail": dict(front=["o"], back=["tail01"], pivot=dict(front=(9, -9), back=(-3, -7)), parent="upper"),
}
SWAPS = {"eyes": dict(front=("atama-overlay", {"open": "atama-eyes-open", "closed": "atama-eyes-closed"}),
                      back=("head01-overlay", {"open": "head01-eyes-open", "closed": "head01-eyes-closed"}))}

def arms(a, b=None): return {"arm-a": dict(turn=a), "arm-b": dict(turn=a if b is None else b)}
REST = {}
SHUT = {"eyes": "closed"}
CROUCH = {"all": dict(f=-2), "upper": dict(sy=0.88), "head": dict(f=-1), **arms(-30), "tail": dict(turn=-12)}
# on its back: the whole body a quarter turn away from the foe, lifted so the shell rests on the floor
def down(lift, arm=20, tail=-90, head=0):
    return {"all": dict(turn=-90, front=dict(turn=-90, x=-14, y=lift), back=dict(turn=-90, x=12, y=lift)), **SHUT,
            **arms(arm), "tail": dict(front=dict(turn=tail, x=-5), back=dict(turn=tail, x=-2)), "head": dict(d=head)}

MOVES = {
    "Attack": dict(length=46, what="crouches, then tackles head first", poses=[
        (0, REST), (3, {"upper": dict(sy=0.94), **arms(-12)}), (6, CROUCH),
        (13, {**CROUCH, "all": dict(f=-3), "upper": dict(sy=0.84)}),
        (17, {"all": dict(f=5, d=-3), "upper": dict(sy=1.04), "head": dict(f=2), **arms(25), "tail": dict(turn=12)}),
        (20, {"all": dict(f=12, d=-4), "upper": dict(sy=1.04), "head": dict(f=4), **arms(40), "tail": dict(turn=20), **SHUT}),
        (25, {"all": dict(f=12), "upper": dict(sy=0.9), "head": dict(f=3), **arms(30), "tail": dict(turn=10), **SHUT}),
        (30, {"all": dict(f=6, d=-3), "head": dict(f=1), **arms(5)}),
        (35, {"upper": dict(sy=0.93), **arms(-8)}), (39, REST)]),
    "Hit": dict(length=28, what="knocked back, arms thrown up, eyes shut", poses=[
        (0, REST), (2, {"all": dict(f=-5, d=-2), "upper": dict(sy=0.94), "head": dict(f=-2), **SHUT, **arms(-25), "tail": dict(turn=15)}),
        (5, {"all": dict(f=-9, d=-1), "upper": dict(sy=0.88), "head": dict(f=-3, d=1), **SHUT, **arms(-40), "tail": dict(turn=25)}),
        (9, {"all": dict(f=-7), "upper": dict(sy=0.95), "head": dict(f=-2), **SHUT, **arms(-28), "tail": dict(turn=12)}),
        (13, {"all": dict(f=-8), "upper": dict(sy=0.92), "head": dict(f=-2), **SHUT, **arms(-34), "tail": dict(turn=18)}),
        (18, {"all": dict(f=-3), "head": dict(f=-1), **arms(-12)}), (23, REST)]),
    "Faint": dict(length=58, what="sways, topples backward onto its shell and lies still", poses=[
        (0, REST), (5, {"upper": dict(sy=0.95), "head": dict(f=-2, d=1), **SHUT, **arms(-15)}),
        (11, {"upper": dict(sy=0.97), "head": dict(f=2, d=1), **SHUT, **arms(-25)}),
        (17, {"all": dict(f=-2), "upper": dict(sy=0.92), "head": dict(f=-3, d=2), **SHUT, **arms(-35)}),
        (23, {"all": dict(turn=-30, front=dict(turn=-30, x=-2, y=-2), back=dict(turn=-30, x=2, y=-2)), **SHUT, **arms(-20), "tail": dict(turn=30)}),
        (26, {"all": dict(turn=-60, front=dict(turn=-60, x=-8, y=-10), back=dict(turn=-60, x=7, y=-5)), **SHUT, **arms(0), "tail": dict(turn=60)}),
        (29, down(-12, 25)), (33, down(-15, 40)), (37, down(-13, 30)), (42, down(-13, 20))]),
}
