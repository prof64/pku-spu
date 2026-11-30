SPRITE = "black2-white2/0092-gastly.spu"
# Gastly: a dark ball floating in a cloud of gas. It lunges out of its cloud to bite, is knocked back with
# its gas bursting outward, and drops to the floor where the gas settles flat around it.
PUFFS = ["g1", "g2", "g3", "g4", "g5", "g6", "g7", "g8", "g9", "ga", "gb"]
# The sprite has a "whole-sprite" part every other part is joined to, so "all" would move everything twice:
# "whole" stands in for it (no parts of its own), and "all" is never posed.
GROUPS = {
    "whole": dict(front=[], back=[], pivot=dict(front=(0, 0), back=(0, 0))),
    "core": dict(front=["gose", "mouse"], back=["gose", "mouth"], pivot=dict(front=(4, -32), back=(0, -31)), parent="whole"),
    "cloud": dict(front=["gasu1", "gasu2"], back=["gas-a", "gas-b"], pivot=dict(front=(7, -46), back=(-3, -46)), parent="whole"),
    "puffs": dict(front=PUFFS, back=PUFFS, pivot=dict(front=(7, -46), back=(-3, -46)), parent="whole"),
}
SWAPS = {"eyes": dict(front=("gose-overlay", {"open": "gose-eyes-open", "closed": "gose-eyes-closed"}),
                      back=("gose-overlay", {"open": "gose-eyes-open", "closed": "gose-eyes-closed"})),
         "mouth": dict(front=("mouse", {"shut": "mouse", "open": "mouse-2"}), back=("mouth", {"shut": "mouth", "open": "mouth-2"}))}
REST = {}
SHUT = {"eyes": "closed"}
def gas(sx, sy, puff=1.0, lag=0, up=0):
    return {"cloud": dict(sx=sx, sy=sy), "puffs": dict(sx=puff, sy=puff, f=lag, d=up)}
# on the floor: the cloud flattened and spread, the core sunk into it
def down(sy, sx, core=13, sink=11): 
    return {"whole": dict(d=18), "cloud": dict(sx=sx, sy=sy, d=sink), "puffs": dict(sx=sx, sy=sy - 0.08, d=sink),
            "core": dict(d=core, sy=0.88), **SHUT}

MOVES = {
    "Attack": dict(length=48, what="gathers its gas and draws back, then shoots out of the cloud to bite", poses=[
        (0, REST), (3, {"whole": dict(f=-2), **gas(0.96, 1.03, 0.95)}),
        (6, {"whole": dict(f=-5, d=-3), **gas(0.9, 1.06, 0.88)}),
        (12, {"whole": dict(f=-7, d=-4), "core": dict(f=-1), **gas(0.86, 1.08, 0.82)}),
        (16, {"whole": dict(f=3, d=-2), "core": dict(f=4), **gas(1.1, 0.94, 1.0, -3), "mouth": "open"}),
        (19, {"whole": dict(f=9), "core": dict(f=7), **gas(1.14, 0.92, 1.08, -6), "mouth": "open"}),
        (22, {"whole": dict(f=11), "core": dict(f=8), **gas(1.08, 0.96, 1.1, -4), "mouth": "open"}),
        (28, {"whole": dict(f=10), "core": dict(f=5), **gas(1.0, 1.0, 1.05, -1)}),
        (33, {"whole": dict(f=5), "core": dict(f=1), **gas(0.96, 1.03)}),
        (38, {"whole": dict(f=1, d=-1)}), (42, REST)]),
    "Hit": dict(length=28, what="knocked back with its eyes shut, the gas bursting outward", poses=[
        (0, REST), (2, {"whole": dict(f=-6), "core": dict(f=-2), **SHUT, **gas(0.92, 1.06, 1.15, 2)}),
        (5, {"whole": dict(f=-10), "core": dict(f=-3), **SHUT, **gas(0.86, 1.1, 1.22, 3)}),
        (8, {"whole": dict(f=-8), "core": dict(f=1), **SHUT, **gas(1.06, 0.95, 1.2, 1)}),
        (12, {"whole": dict(f=-9), "core": dict(f=-1), **SHUT, **gas(0.95, 1.03, 1.12)}),
        (16, {"whole": dict(f=-5), **SHUT, **gas(1.0, 1.0, 1.06)}),
        (20, {"whole": dict(f=-2)}), (24, REST)]),
    "Faint": dict(length=58, what="its eyes close, it wavers, drops to the floor and its gas settles flat", poses=[
        (0, REST), (4, {"whole": dict(f=-2), **SHUT, **gas(0.96, 1.0)}),
        (9, {"whole": dict(f=2, d=2), **SHUT, **gas(0.94, 1.0, 0.94)}),
        (14, {"whole": dict(f=-2, d=4), **SHUT, **gas(0.92, 1.02, 0.88)}),
        (19, {"whole": dict(d=9), "core": dict(d=3), **SHUT, **gas(0.88, 1.08, 0.8, 0, -4)}),
        (22, {"whole": dict(d=15), "core": dict(d=7), **SHUT, **gas(0.86, 1.1, 0.74, 0, -6)}),
        (25, down(0.5, 1.3, 14, 14)), (29, down(0.72, 1.1, 11, 6)), (33, down(0.56, 1.24, 13, 12)), (38, down(0.6, 1.2))]),
}
