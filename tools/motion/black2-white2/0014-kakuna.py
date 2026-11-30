SPRITE = "black2-white2/0014-kakuna.spu"
# Kakuna: a rigid cocoon standing on its pointed tip. It rocks back and rams forward, is knocked back and
# wobbles like a skittle with its eyes shut, and topples over onto its side.
# Its closed-eye drawing is the same as the open one in the library sprite, so the eyes cannot be seen to shut.
# Every part is joined to "whole-sprite" (the Idle's rocking), so that one part is what moves: "all" is never posed.
GROUPS = {
    "whole": dict(front=["whole-sprite"], back=["whole-sprite"], pivot=dict(front=(3, -1), back=(-3, -1))),
    # the head sinks a little into the shell, as the Idle's breathing does
    "head": dict(front=["head"], back=["head", "neck"], pivot=dict(front=(2, -27), back=(-5, -25))),
}
SWAPS = {"eyes": dict(front=("head-overlay", {"open": "head-eyes-open", "closed": "head-eyes-closed"}),
                      back=("head-overlay", {"open": "head-eyes-open", "closed": "head-eyes-closed"}))}
REST = {}
SHUT = {"eyes": "closed"}
def w(**kw): return {"whole": kw}
def tuck(n): return {"head": dict(d=n)}
# toppling away from the foe about its tip; x, y per view keep it over its own spot and on the floor
def fall(turn, fx, fy, bx, by):
    return {"whole": dict(front=dict(turn=turn, x=fx, y=fy), back=dict(turn=turn, x=bx, y=by)), **SHUT, **tuck(2)}
def down(lift=0): return fall(-90, -12, -9 - lift, 14, -12 - lift)

MOVES = {
    "Attack": dict(length=46, what="rocks back on its tip, then springs forward and rams", poses=[
        (0, REST),
        (3, w(turn=-5, sy=0.97)),
        (6, {**w(turn=-10, sy=0.93, f=-1), **tuck(1)}),
        (10, {**w(turn=-14, sy=0.9, f=-2), **tuck(2)}),
        (15, {**w(turn=-15, sy=0.88, f=-2), **tuck(2)}),
        (18, w(turn=4, sy=1.05, f=4, d=-3)),
        (20, w(turn=14, sy=1.04, f=10, d=-6)),
        (23, {**w(turn=16, sy=0.95, f=12, d=-3), **tuck(1)}),
        (27, w(turn=10, f=11, d=-3)),
        (31, w(turn=2, f=6, d=-5)),
        (35, w(turn=-4, f=2, sy=0.96)),
        (39, w(turn=3)),
        (42, REST)]),
    "Hit": dict(length=30, what="is knocked back and wobbles on its tip with its eyes shut", poses=[
        (0, REST),
        (2, {**w(turn=-12, f=-4), **SHUT, **tuck(2)}),
        (5, {**w(turn=-20, f=-6), **SHUT, **tuck(3)}),
        (9, {**w(turn=-8, f=-5), **SHUT, **tuck(2)}),
        (13, {**w(turn=-15, f=-5), **SHUT, **tuck(2)}),
        (17, {**w(turn=-3, f=-3), **SHUT, **tuck(1)}),
        (21, w(turn=6, f=-1)),
        (24, w(turn=-3)),
        (27, REST)]),
    "Faint": dict(length=58, what="wobbles on its tip, topples over onto its side and lies still", poses=[
        (0, REST),
        (5, {**w(turn=-8), **SHUT}),
        (11, {**w(turn=8), **SHUT, **tuck(1)}),
        (17, {**w(turn=-12), **SHUT, **tuck(2)}),
        (23, {**w(turn=5), **SHUT, **tuck(2)}),
        (28, fall(-25, -3, -1, 3, -2)),
        (31, fall(-55, -7, -4, 8, -6)),
        (34, down()), (37, down(3)), (40, down()), (44, down(1)), (47, down())]),
}
