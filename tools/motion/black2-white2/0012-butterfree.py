SPRITE = "black2-white2/0012-butterfree.spu"
# Butterfree: it hovers. It pulls up and back, then swoops into the foe; is knocked back with its wings
# crumpled; flutters weakly, folds its wings and drops to the floor on its side.
PIVOT = dict(front=(0, -40), back=(1, -38))
GROUPS = {
    # the back view hangs every part on "whole-sprite": moving that one part moves the body there
    "whole": dict(front=[], back=["whole-sprite"], pivot=dict(front=(0, -40), back=(1, -38))),
    # each wing closes toward the body about its root, as the Idle's flap does
    "wl": dict(front=["hane"], back=["l-wings01", "l-wings012"], pivot=dict(front=(-2, -41), back=(-2, -37))),
    "wr": dict(front=["hane02"], back=["r-wings01", "r-wings012"], pivot=dict(front=(2, -37), back=(3, -39))),
    "ant-l": dict(front=["tuno01"], back=["parts01"], pivot=dict(front=(1, -49), back=(-1, -48))),
    "ant-r": dict(front=["tuno02"], back=["parts02"], pivot=dict(front=(3, -47), back=(3, -48))),
}
SWAPS = {"eyes": dict(front=("atama-overlay", {"open": "atama-eyes-open", "closed": "atama-eyes-closed"}))}
REST = {}
SHUT = {"eyes": "closed"}
def body(**kw): return {"all": dict(front=kw, back={}), "whole": dict(front={}, back=kw)}
def wings(s): return {"wl": dict(sx=s), "wr": dict(sx=s)}
def ant(a): return {"ant-l": dict(turn=a), "ant-r": dict(turn=a)}
LAND = dict(front=24, back=21)
def down(extra, s):
    return {"all": dict(front=dict(turn=-90, d=LAND["front"] + extra), back={}), "whole": dict(front={}, back=dict(turn=-90, d=LAND["back"] + extra)),
            **wings(s), **ant(-30), **SHUT}

MOVES = {
    "Attack": dict(length=48, what="pulls up and back with wings closing, swoops into the foe, flutters back", poses=[
        (0, REST),
        (3, {**body(f=-2, d=-2), **wings(0.75)}),
        (6, {**body(f=-5, d=-5), **wings(0.5), **ant(-10)}),
        (10, {**body(f=-6, d=-7), **wings(0.85), **ant(-15)}),
        (14, {**body(f=-6, d=-6), **wings(0.5), **ant(-20)}),
        (17, {**body(f=4, d=0), **wings(1.0), **ant(-25)}),
        (19, {**body(f=12, d=3), **wings(0.8), **ant(-30)}),
        (22, {**body(f=13, d=4), **wings(0.55), **ant(10)}),
        (26, {**body(f=12, d=3), **wings(1.0)}),
        (30, {**body(f=7, d=0), **wings(0.7)}),
        (34, {**body(f=3, d=-2), **wings(1.0)}),
        (38, {**body(f=1, d=-1), **wings(0.7)}),
        (42, REST)]),
    "Hit": dict(length=30, what="is knocked back with its wings crumpled, then flaps upright", poses=[
        (0, REST),
        (2, {**body(f=-5, d=-2), **wings(0.6), **ant(-25), **SHUT}),
        (5, {**body(f=-8, d=-3), **wings(0.5), **ant(-35), **SHUT}),
        (9, {**body(f=-7, d=-1), **wings(0.8), **ant(-20), **SHUT}),
        (13, {**body(f=-6, d=1), **wings(0.55), **ant(-28), **SHUT}),
        (17, {**body(f=-4, d=0), **wings(0.9), **ant(-12)}),
        (21, {**body(f=-2, d=-1), **wings(0.65)}),
        (25, REST)]),
    "Faint": dict(length=60, what="flutters weakly, folds its wings, drops to the floor and lies on its side", poses=[
        (0, REST),
        (4, {**body(d=1), **wings(0.7), **SHUT}),
        (9, {**body(d=-2), **wings(0.95), **SHUT}),
        (14, {**body(d=3), **wings(0.6), **ant(-10), **SHUT}),
        (19, {**body(d=1), **wings(0.9), **ant(-10), **SHUT}),
        (24, {**body(d=6), **wings(0.5), **ant(-20), **SHUT}),
        (28, {**body(turn=-30, d=11), **wings(0.5), **ant(-25), **SHUT}),
        (31, {**body(turn=-60, d=16), **wings(0.5), **ant(-25), **SHUT}),
        (34, down(0, 0.5)), (37, down(-3, 0.55)), (40, down(0, 0.5)), (46, down(0, 0.58)), (52, down(0, 0.55))]),
}
