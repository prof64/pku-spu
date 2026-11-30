SPRITE = "black2-white2/0137-porygon.spu"
# Porygon: a stiff, hovering polygon duck. It rams beak first, is knocked back with its eyes shut,
# and powers down: tips over backward and lies on its side.
GROUPS = {
    "head": dict(front=["head"], back=["head"], pivot=dict(front=(-2, -24), back=(0, -30))),
    "tail": dict(front=["tail"], back=["tail"], pivot=dict(front=(11, -20), back=(-7, -16))),
    # the foot on the foe's side in the front view; the back view draws one foot only
    "foot-near": dict(front=["foot-l"], back=[], pivot=dict(front=(-5, -22), back=(0, 0))),
    "foot-far": dict(front=["foot-r"], back=["foot"], pivot=dict(front=(5, -12), back=(5, -17))),
}
SWAPS = {"eyes": dict(front=("head-overlay", {"open": "head-eyes-open", "closed": "head-eyes-closed"}),
                      back=("head-overlay", {"open": "head-eyes-open", "closed": "head-eyes-closed"}))}

REST = {}
SHUT = {"eyes": "closed"}
def feet(a, b=None): return {"foot-near": dict(turn=a), "foot-far": dict(turn=a if b is None else b)}

# lying on its side: the whole body a quarter turn away from the foe, lifted so its flank rests on the floor
def down(lift, tail=-20, head=1, slide=-4):
    return {"all": dict(turn=-90, f=slide, d=lift), **SHUT, "tail": dict(turn=tail), "head": dict(d=head), **feet(14, 10)}
LIFT = dict(front=-16, back=-23)
def lift(extra=0): return dict(front=dict(turn=-90, f=-4, d=LIFT["front"] + extra), back=dict(turn=-90, f=-4, d=LIFT["back"] + extra))
def lying(extra=0, tail=45, head=1):
    return {"all": lift(extra), **SHUT, "tail": dict(turn=tail), "head": dict(f=-head), **feet(14, 10)}

MOVES = {
    "Attack": dict(length=48, what="draws back and up, rams forward beak first, snaps back", poses=[
        (0, REST),
        (3, {"all": dict(f=-2, d=-1), "head": dict(f=-1), "tail": dict(turn=8)}),
        (7, {"all": dict(f=-4, d=-3), "head": dict(f=-2), "tail": dict(turn=16), **feet(10, 6)}),
        (14, {"all": dict(f=-5, d=-4, turn=-8), "head": dict(f=-2, d=-1), "tail": dict(turn=20), **feet(12, 8)}),
        (17, {"all": dict(f=4, d=-2, turn=12), "head": dict(f=1), "tail": dict(turn=-12), **feet(-10, -6)}),
        (19, {"all": dict(f=12, d=-1), "head": dict(f=3), "tail": dict(turn=-24), **feet(-18, -10)}),
        (22, {"all": dict(f=13), "head": dict(f=4, d=1), "tail": dict(turn=-18), **feet(-12, -8)}),
        (28, {"all": dict(f=11), "head": dict(f=1), "tail": dict(turn=8), **feet(6, 4)}),
        (32, {"all": dict(f=6, d=-2), "head": dict(f=-1), "tail": dict(turn=10), **feet(8, 5)}),
        (36, {"all": dict(f=1, d=-2), "tail": dict(turn=5)}),
        (40, {"all": dict(d=1)}),
        (43, REST)]),
    "Hit": dict(length=28, what="knocked back with its eyes shut, tail and feet thrown forward", poses=[
        (0, REST),
        (2, {"all": dict(f=-6, d=-2, turn=-12), "head": dict(f=-2, d=1), **SHUT, "tail": dict(turn=18), **feet(16, 10)}),
        (5, {"all": dict(f=-10, d=-3), "head": dict(f=-3, d=1), **SHUT, "tail": dict(turn=26), **feet(22, 14)}),
        (9, {"all": dict(f=-7, d=-1), "head": dict(f=-1), **SHUT, "tail": dict(turn=10), **feet(8, 6)}),
        (13, {"all": dict(f=-9, d=-2), "head": dict(f=-2), **SHUT, "tail": dict(turn=16), **feet(12, 8)}),
        (17, {"all": dict(f=-4, d=-1), "head": dict(f=-1), **SHUT, "tail": dict(turn=6)}),
        (21, {"all": dict(f=-1)}),
        (24, REST)]),
    "Faint": dict(length=58, what="jolts, its head sags, it tips over backward and lies on its side", poses=[
        (0, REST),
        (3, {"all": dict(f=-2, d=-2), **SHUT, "tail": dict(turn=12)}),
        (8, {"all": dict(f=1), "head": dict(d=1), **SHUT, "tail": dict(turn=-6)}),
        (13, {"all": dict(f=-2, d=1), "head": dict(d=2), **SHUT, "tail": dict(turn=-12), **feet(6, 4)}),
        (19, {"all": dict(f=-3, d=1), "head": dict(d=2, f=-1), **SHUT, "tail": dict(turn=-18), **feet(10, 6)}),
        (23, {"all": dict(front=dict(turn=-30, f=-3, d=-4), back=dict(turn=-30, f=-3, d=-3)), "head": dict(f=-1), **SHUT, "tail": dict(turn=-18), **feet(10, 6)}),
        (26, {"all": dict(front=dict(turn=-60, f=-4, d=-10), back=dict(turn=-60, f=-4, d=-8)), "head": dict(f=-1), **SHUT, "tail": dict(turn=-10), **feet(12, 8)}),
        (29, lying(0, tail=30)),
        (32, lying(-3, tail=20)),
        (35, lying(0, tail=50)),
        (39, lying(-1, tail=40)),
        (42, lying(0))]),
}
