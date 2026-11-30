SPRITE = "black2-white2/0093-haunter.spu"
# Haunter: a floating head with two loose clawed hands. It draws back with its claws raised and swoops in
# with a swipe, is knocked back with its hands flung up, and sinks to the floor with its hands limp.
# The sprite has a "whole-sprite" part every other part is joined to, so "all" would move everything twice:
# "whole" stands in for it (no parts of its own), and "all" is never posed.
# Its right hand leads (front: on the left, "hand-l"; back: on the right, "r-hand01").
GROUPS = {
    "whole": dict(front=[], back=[], pivot=dict(front=(0, 0), back=(0, 0))),
    "main": dict(front=["head", "mouse", "body"], back=["head01", "body01"], pivot=dict(front=(8, -24), back=(0, -19)), parent="whole"),
    "lead": dict(front=["hand-l"], back=["r-hand01"], pivot=dict(front=(-15, -31), back=(24, -31)), parent="whole"),
    "far": dict(front=["hand-r"], back=["l-hand01"], pivot=dict(front=(20, -37), back=(-13, -44)), parent="whole"),
}
SWAPS = {"eyes": dict(front=("head-overlay", {"open": "head-eyes-open", "closed": "head-eyes-closed"}),
                      back=("head01-overlay", {"open": "head01-eyes-open", "closed": "head01-eyes-closed"})),
         "leadhand": dict(front=("hand-l", {"open": "hand-l", "fist": "hand-l-2"}), back=("r-hand01", {"open": "r-hand01", "fist": "r-hand01-2"})),
         "farhand": dict(front=("hand-r", {"fist": "hand-r", "open": "hand-r-2"}), back=("l-hand01", {"fist": "l-hand01", "open": "l-hand01-2"}))}
REST = {}
SHUT = {"eyes": "closed"}
FISTS = {"leadhand": "fist", "farhand": "fist"}
CLAWS = {"leadhand": "open", "farhand": "open"}
# on the floor: the body dropped and slumped, the hands fallen flat beside it
def down(sy, sx=1.0, lead=0, far=0):
    return {"whole": dict(front=dict(d=22), back=dict(d=18)), "main": dict(sy=sy, sx=sx), **SHUT, **CLAWS,
            "lead": dict(front=dict(d=-3 + lead, f=3), back=dict(d=1 + lead, f=3)),
            "far": dict(front=dict(d=-6 + far, f=-3), back=dict(d=14 + far, f=-6))}

MOVES = {
    "Attack": dict(length=50, what="draws back with its claws raised, swoops in and swipes down, drifts back", poses=[
        (0, REST), (3, {"whole": dict(f=-2), "lead": dict(f=-2, d=-2), "far": dict(f=-1, d=-1)}),
        (6, {"whole": dict(f=-5, d=-2), "main": dict(sy=0.95), "lead": dict(f=-1, d=-7), "far": dict(f=-3, d=-4), **FISTS}),
        (13, {"whole": dict(f=-7, d=-3), "main": dict(sy=0.93), "lead": dict(f=-1, d=-11), "far": dict(f=-4, d=-6), **FISTS}),
        (17, {"whole": dict(f=3, d=-1), "main": dict(sy=1.04), "lead": dict(f=5, d=-7), "far": dict(f=2, d=-4), **CLAWS}),
        (20, {"whole": dict(f=9), "lead": dict(f=10, d=1), "far": dict(f=7, d=0), **CLAWS}),
        (23, {"whole": dict(f=11), "main": dict(sy=0.96), "lead": dict(f=11, d=8), "far": dict(f=9, d=5), **CLAWS}),
        (29, {"whole": dict(f=10), "lead": dict(f=9, d=7), "far": dict(f=7, d=4), **CLAWS}),
        (34, {"whole": dict(f=5), "lead": dict(f=4, d=3), "far": dict(f=3, d=1)}),
        (39, {"whole": dict(f=2), "lead": dict(f=1)}), (43, REST)]),
    "Hit": dict(length=28, what="knocked back with its eyes shut, its hands flung up and trailing", poses=[
        (0, REST), (2, {"whole": dict(f=-6), "main": dict(sy=0.94), "lead": dict(f=4, d=-4), "far": dict(f=3, d=-5), **SHUT, **CLAWS}),
        (5, {"whole": dict(f=-10), "main": dict(sy=0.9), "lead": dict(f=6, d=-8), "far": dict(f=4, d=-8), **SHUT, **CLAWS}),
        (8, {"whole": dict(f=-8), "main": dict(sy=1.03), "lead": dict(f=2, d=-5), "far": dict(f=2, d=-4), **SHUT, **CLAWS}),
        (12, {"whole": dict(f=-9), "main": dict(sy=0.96), "lead": dict(f=-1, d=-1), "far": dict(f=-1, d=-1), **SHUT}),
        (16, {"whole": dict(f=-5), **SHUT}),
        (20, {"whole": dict(f=-2)}), (24, REST)]),
    "Faint": dict(length=60, what="its eyes close, it wavers, sinks to the floor and slumps, hands fallen limp", poses=[
        (0, REST), (4, {"whole": dict(f=-2), "main": dict(sy=0.97), **SHUT, "lead": dict(d=2), "far": dict(d=2)}),
        (9, {"whole": dict(f=2, d=2), **SHUT, **CLAWS, "lead": dict(d=5), "far": dict(d=4)}),
        (15, {"whole": dict(f=-2, d=4), "main": dict(sy=0.96), **SHUT, **CLAWS, "lead": dict(d=8), "far": dict(d=7)}),
        (20, {"whole": dict(d=10), "main": dict(sy=1.04), **SHUT, **CLAWS, "lead": dict(d=5), "far": dict(d=4)}),
        (23, {"whole": dict(front=dict(d=17), back=dict(d=14)), "main": dict(sy=1.06), **SHUT, **CLAWS, "lead": dict(d=1), "far": dict(d=1)}),
        (26, down(0.74, 1.1, -4, -4)), (30, down(0.9, 1.0, 0, -2)), (34, down(0.78, 1.07)), (39, down(0.82, 1.05))]),
}
