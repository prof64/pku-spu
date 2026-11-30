SPRITE = "black2-white2/0015-beedrill.spu"
# Beedrill: a hovering wasp with a stinger on each arm. It draws back and darts in, thrusting its forward
# stinger; is knocked back with its wings crumpled; its wings falter and it drops onto its back, legs up.
# Its closed-eye drawing is the same as the open one in the library sprite, so the eyes cannot be seen to shut.
# Every part is joined to "whole-sprite" (the Idle's hover), so that one part is what moves: "all" is never posed.
GROUPS = {
    "whole": dict(front=["whole-sprite"], back=["whole-sprite"], pivot=dict(front=(0, -40), back=(0, -40))),
    # each pair of wings closes toward its root, as the Idle's flap does (screen-left pair, screen-right pair)
    "wing-a": dict(front=["wing-l", "wing-l-2"], back=["r-wings01", "r-wings02"], pivot=dict(front=(-1, -43), back=(-6, -45))),
    "wing-b": dict(front=["wing-r1", "wing-r2"], back=["l-wings01", "part-0"], pivot=dict(front=(3, -46), back=(2, -44))),
    # the stinger held out at the foe, and the one raised overhead
    "lance": dict(front=["hand-l"], back=["r-arm01"], pivot=dict(front=(-6, -44), back=(3, -41))),
    "raised": dict(front=["hand-r"], back=["l-arm01"], pivot=dict(front=(2, -50), back=(0, -46))),
    "abdomen": dict(front=["body"], back=["body02"], pivot=dict(front=(2, -42), back=(-2, -38))),
    "leg-a": dict(front=["foot-l"], back=["l-leg01"], pivot=dict(front=(-2, -43), back=(-5, -41))),
    "leg-b": dict(front=["foot-r"], back=["r-leg01"], pivot=dict(front=(6, -42), back=(1, -38))),
}
SWAPS = {}
REST = {}
def w(**kw): return {"whole": kw}
def wings(s): return {"wing-a": dict(sx=s), "wing-b": dict(sx=s)}
# the forward stinger slides along its own line: toward the foe in front, along the arm (screen right) in back
def lance(n, sx=1.0, turn=0): return {"lance": dict(front=dict(f=n, sx=sx, turn=turn), back=dict(x=n, sx=sx, turn=turn))}
def limbs(raised=0, abdomen=0, legs=0):
    return {"raised": dict(turn=raised), "abdomen": dict(turn=abdomen), "leg-a": dict(turn=legs), "leg-b": dict(turn=legs)}

BUZZ = [1.0, 0.5, 0.25]                          # the Idle's flap: open, closing, closed, a beat every two ticks
def flap(keys, until, beat=2, cycle=BUZZ):
    """Key poses with the wings buzzing through them up to tick `until`; later keys are left as written."""
    out = []; ticks = sorted({t for t, _ in keys} | set(range(0, until, beat)))
    for t in ticks:
        pose = dict([p for k, p in keys if k <= t][-1])
        if 0 < t < until: pose.update(wings(cycle[(t // beat) % len(cycle)]))
        out.append((t, pose))
    return out

# on its back on the floor: the whole body a quarter turn away from the foe, dropped until the wings rest on the ground
LAND = dict(front=19, back=18)
def fallen(turn, drop, s, extra=0, **kw):
    return {"whole": dict(front=dict(turn=turn, d=LAND["front"] * drop + extra), back=dict(turn=turn, d=LAND["back"] * drop + extra)), **wings(s), **kw}
def down(extra=0, legs=20): return fallen(-90, 1, 0.45, extra, **limbs(raised=-25, abdomen=15, legs=legs), **lance(-3, turn=-15))

MOVES = {
    "Attack": dict(length=48, what="draws back, darts in and thrusts its forward stinger", poses=flap([
        (0, REST),
        (4, {**w(f=-3, d=-2), **lance(-2), **limbs(raised=-6)}),
        (8, {**w(f=-6, d=-4), **lance(-4, 0.92), **limbs(raised=-12, abdomen=-6, legs=-6)}),
        (14, {**w(f=-7, d=-5), **lance(-5, 0.9), **limbs(raised=-15, abdomen=-8, legs=-8)}),
        (17, {**w(f=4, d=-1), **lance(2), **limbs(raised=0, abdomen=4)}),
        (19, {**w(f=11, d=1), **lance(4, 1.15), **limbs(raised=14, abdomen=12, legs=10)}),
        (21, {**w(f=13, d=1), **lance(5, 1.2), **limbs(raised=16, abdomen=14, legs=12)}),
        (26, {**w(f=12, d=1), **lance(4, 1.1), **limbs(raised=10, abdomen=10, legs=8)}),
        (30, {**w(f=6), **lance(2), **limbs(raised=4, abdomen=4, legs=4)}),
        (35, {**w(f=3, d=-1), **lance(0)}),
        (40, {**w(f=1)}),
        (44, REST)], until=44)),
    "Hit": dict(length=30, what="is knocked back with its wings crumpled, then buzzes upright", poses=[
        (0, REST),
        (2, {**w(f=-5, d=-2), **wings(0.55), **lance(-3, turn=-15), **limbs(raised=-18, abdomen=-10, legs=-12)}),
        (5, {**w(f=-9, d=-3), **wings(0.4), **lance(-5, turn=-25), **limbs(raised=-28, abdomen=-16, legs=-18)}),
        (9, {**w(f=-8, d=0), **wings(0.5), **lance(-4, turn=-18), **limbs(raised=-20, abdomen=-10, legs=-12)}),
        (12, {**w(f=-8, d=2), **wings(0.9), **lance(-3, turn=-12), **limbs(raised=-14, abdomen=-6, legs=-8)}),
        (14, {**w(f=-7, d=1), **wings(0.3), **lance(-2, turn=-8), **limbs(raised=-10, abdomen=-4, legs=-5)}),
        (16, {**w(f=-6, d=0), **wings(1.0), **lance(-2), **limbs(raised=-6)}),
        (18, {**w(f=-4, d=-1), **wings(0.3)}),
        (20, {**w(f=-3, d=-1), **wings(0.8)}),
        (22, {**w(f=-2), **wings(0.3)}),
        (24, {**w(f=-1), **wings(0.8)}),
        (26, REST)]),
    "Faint": dict(length=60, what="its wings falter, it drops to the floor onto its back and lies with its legs up", poses=[
        (0, REST),
        (3, {**w(d=1), **wings(0.4), **limbs(raised=-6)}),
        (6, {**w(d=2), **wings(0.9), **limbs(raised=-10, legs=-5)}),
        (9, {**w(d=0), **wings(0.4), **limbs(raised=-10, legs=-5)}),
        (12, {**w(d=-1), **wings(0.9), **limbs(raised=-12, legs=-6), **lance(-1, turn=-6)}),
        (16, {**w(d=3), **wings(0.5), **limbs(raised=-16, abdomen=6, legs=-8), **lance(-2, turn=-10)}),
        (20, {**w(d=5), **wings(0.8), **limbs(raised=-20, abdomen=8, legs=-10), **lance(-2, turn=-12)}),
        (24, {**w(d=4), **wings(0.45), **limbs(raised=-22, abdomen=10, legs=-10), **lance(-3, turn=-15)}),
        (28, fallen(-45, 0.4, 0.45, **limbs(raised=-25, abdomen=12), **lance(-3, turn=-15))),
        (31, fallen(-75, 0.8, 0.45, **limbs(raised=-25, abdomen=14), **lance(-3, turn=-15))),
        (34, down()), (37, down(-3, legs=10)), (40, down()), (45, down(legs=28)), (51, down(legs=24))]),
}
