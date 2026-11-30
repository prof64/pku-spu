SPRITE = "black2-white2/0133-eevee.spu"
# Eevee: a small fox on four legs. It crouches and springs into a tackle, flinches back with its ears
# flat when struck, and keels over onto its side with its tail laid out behind.
GROUPS = {
    # everything above the paws: squashes about the feet
    "upper": dict(front=["head", "mimi-r", "mimi-l", "neck-f", "neck-l", "neck-r", "body", "tail"],
                  back=["atama", "mimi-l", "mimi-r", "ke", "ke-2", "ke-3", "o", "asi-r"],
                  pivot=dict(front=(4, -3), back=(0, -2))),
    "head": dict(front=["head", "mimi-r", "mimi-l"], back=["atama", "mimi-l", "mimi-r"],
                 pivot=dict(front=(2, -18), back=(5, -19)), parent="upper"),
    # the upright ear and the one that leans out to the side
    "ear-up": dict(front=["mimi-l"], back=["mimi-r"], pivot=dict(front=(0, -32), back=(7, -32)), parent="head"),
    "ear-side": dict(front=["mimi-r"], back=["mimi-l"], pivot=dict(front=(8, -29), back=(0, -30)), parent="head"),
    "tail": dict(front=["tail"], back=["o"], pivot=dict(front=(11, -8), back=(-3, -6)), parent="upper"),
}
PIVOT = dict(front=(4, 0), back=(0, 0))
# the back view has no face
SWAPS = {"eyes": dict(front=("head-overlay", {"open": "head-eyes-open", "closed": "head-eyes-closed"}))}

def ears(up, side=None): return {"ear-up": dict(turn=up), "ear-side": dict(turn=up if side is None else side)}
REST = {}
SHUT = {"eyes": "closed"}
def down(lift, tail=-150, ear=-30, f=-6):
    # the back view's flank sits further from the feet, so it needs more lift to rest on the floor
    return {"all": dict(front=dict(turn=90, d=lift, f=f), back=dict(turn=90, d=lift - 6, f=f)),
            **SHUT, **ears(ear), "tail": dict(turn=tail)}

MOVES = {
    "Attack": dict(length=48, what="crouches, springs forward in a tackle, hops back", poses=[
        (0, REST),
        (3, {"upper": dict(sy=0.93), "head": dict(d=1), **ears(-10), "tail": dict(turn=6)}),
        (6, {"all": dict(f=-2), "upper": dict(sy=0.86), "head": dict(d=2), **ears(-22), "tail": dict(turn=12)}),
        (13, {"all": dict(f=-3), "upper": dict(sy=0.82), "head": dict(d=2, f=-1), **ears(-28), "tail": dict(turn=16)}),
        (17, {"all": dict(f=4, d=-4), "upper": dict(sy=1.06), "head": dict(f=1), **ears(-30), "tail": dict(turn=-12)}),
        (20, {"all": dict(f=11, d=-6), "upper": dict(sy=1.04), "head": dict(f=2, d=1), **ears(-38), "tail": dict(turn=-22)}),
        (24, {"all": dict(f=12, d=-1), "upper": dict(sy=0.9), "head": dict(f=2, d=1), **ears(-15), "tail": dict(turn=-10)}),
        (29, {"all": dict(f=11), "upper": dict(sy=0.94), **ears(8), "tail": dict(turn=8)}),
        (33, {"all": dict(f=5, d=-3), **ears(-12), "tail": dict(turn=-6)}),
        (37, {"upper": dict(sy=0.92), **ears(-6), "tail": dict(turn=5)}),
        (41, REST)]),
    "Hit": dict(length=28, what="knocked back, eyes shut and ears flat, then shakes it off", poses=[
        (0, REST),
        (2, {"all": dict(f=-4, d=-1), "upper": dict(sy=0.94), "head": dict(f=-2), **SHUT, **ears(-28), "tail": dict(turn=-14)}),
        (5, {"all": dict(f=-7), "upper": dict(sy=0.9), "head": dict(f=-2, d=1), **SHUT, **ears(-40), "tail": dict(turn=-20)}),
        (9, {"all": dict(f=-5), "upper": dict(sy=0.95), "head": dict(f=-1), **SHUT, **ears(-26), "tail": dict(turn=-8)}),
        (13, {"all": dict(f=-6), "upper": dict(sy=0.92), "head": dict(f=-2, d=1), **SHUT, **ears(-34), "tail": dict(turn=-14)}),
        (17, {"all": dict(f=-3), "head": dict(f=-1), **ears(-14), "tail": dict(turn=-5)}),
        (21, {"upper": dict(sy=0.96), **ears(-5)}),
        (24, REST)]),
    "Faint": dict(length=58, what="wobbles, sags, then keels over onto its side and lies still", poses=[
        (0, REST),
        (5, {"all": dict(f=-2), "head": dict(d=1), **SHUT, **ears(-12), "tail": dict(turn=-8)}),
        (11, {"all": dict(f=1), "upper": dict(sy=0.95), "head": dict(d=1, f=1), **SHUT, **ears(-20), "tail": dict(turn=-14)}),
        (17, {"all": dict(f=-1), "upper": dict(sy=0.88), "head": dict(d=3), **SHUT, **ears(-30), "tail": dict(turn=-22)}),
        (24, {"upper": dict(sy=0.84), "head": dict(d=4, f=1), **SHUT, **ears(-36), "tail": dict(turn=-30)}),
        (28, {"all": dict(turn=30, d=-3, f=-2), **SHUT, **ears(-36), "tail": dict(turn=-50)}),
        (31, {"all": dict(front=dict(turn=62, d=-8, f=-4), back=dict(turn=62, d=-12, f=-4)), **SHUT, **ears(-34), "tail": dict(turn=-85)}),
        (34, down(-13, -120, -30)),
        (37, down(-15, -135, -38)),
        (40, down(-13, -150, -26)),
        (46, down(-13, -155, -22))]),
}
