SPRITE = "black2-white2/0017-pidgeotto.spu"
# Pidgeotto: on the wing. It rises back and swoops in talons first, is knocked back in the air with its wings
# crumpled, and drops out of the air to lie on the floor with its wings spread.
# Every part hangs from "whole-sprite" (the Idle's bob), so "all" is never posed: "bird" is the whole bird.
GROUPS = {
    "bird": dict(front=["hane", "asi2", "atama", "karada", "o", "asi1", "hane2"],
                 back=["wing-r", "tail", "wing-l", "head", "body", "foot"], pivot=dict(front=(6, -30), back=(1, -27))),
    "head": dict(front=["atama"], back=["head"], pivot=dict(front=(3, -52), back=(4, -54)), parent="bird"),
    "tail": dict(front=["o"], back=["tail"], pivot=dict(front=(10, -33), back=(-1, -32)), parent="bird"),
    "feet": dict(front=["asi1", "asi2"], back=["foot"], pivot=dict(front=(4, -36), back=(6, -36)), parent="bird"),
    # the wing on the right of the screen and the one on the left, each about its shoulder
    "wing-right": dict(front=["hane"], back=["wing-r"], pivot=dict(front=(12, -50), back=(5, -47)), parent="bird"),
    "wing-left": dict(front=["hane2"], back=["wing-l"], pivot=dict(front=(4, -49), back=(-6, -47)), parent="bird"),
}
SWAPS = {
    "eyes": dict(front=("atama-overlay", {"open": "atama-eyes-open", "closed": "atama-eyes-closed"}),
                 back=("head-overlay", {"open": "head-eyes-open", "closed": "head-eyes-closed"})),
    "wr": dict(front=("hane", {"up": "hane", "down": "hane-2", "mid": "hane-3"}), back=("wing-r", {"up": "wing-r", "down": "wing-r-2", "mid": "wing-r-3"})),
    "wl": dict(front=("hane2", {"up": "hane2", "down": "hane2-2", "mid": "hane2-3"}), back=("wing-l", {"up": "wing-l", "down": "wing-l-2", "mid": "wing-l-3"})),
}
def wings(state, spread=0): return {"wr": state, "wl": state, "wing-right": dict(rot=-spread), "wing-left": dict(rot=spread)}
REST = {}
SHUT = {"eyes": "closed"}
UP, DOWN, MID = wings("up"), wings("down"), wings("mid")
LAND = 22
def floor(sink=0, sy=0.88, head=4, spread=0, tail=75):
    return {"bird": dict(d=LAND + sink, sy=sy), "head": dict(d=head, f=1), "tail": dict(turn=tail), "feet": dict(d=-3), **SHUT, **wings("down", spread)}

MOVES = {
    "Attack": dict(length=48, what="rises back, swoops down talons first, flaps back up", poses=[
        (0, REST), (3, {"bird": dict(f=-2, d=-3), **UP}),
        (6, {"bird": dict(f=-5, d=-7), "head": dict(f=-1), "tail": dict(turn=-12), **wings("up", 6)}),
        (12, {"bird": dict(f=-6, d=-9), "head": dict(f=-1), "tail": dict(turn=-18), **wings("up", 10)}),
        (15, {"bird": dict(f=0, d=-4), "feet": dict(f=2), **MID}),
        (17, {"bird": dict(f=7, d=2), "feet": dict(f=3, d=1), "head": dict(f=2), "tail": dict(turn=20), **DOWN}),
        (20, {"bird": dict(f=13, d=6), "feet": dict(f=5, d=2), "head": dict(f=3, d=1), "tail": dict(turn=30), **DOWN}),
        (25, {"bird": dict(f=12, d=5), "feet": dict(f=3, d=1), "head": dict(f=1), "tail": dict(turn=15), **MID}),
        (29, {"bird": dict(f=7, d=-2), **UP}),
        (34, {"bird": dict(f=3, d=1), **DOWN}),
        (38, {"bird": dict(f=1, d=0), **MID}), (42, REST)]),
    "Hit": dict(length=28, what="knocked back in the air, eyes shut, wings crumpled", poses=[
        (0, REST), (2, {"bird": dict(f=-5, d=-2), "head": dict(f=-2, d=-1), "tail": dict(turn=20), "feet": dict(f=2), **SHUT, **MID}),
        (5, {"bird": dict(f=-9, d=-3), "head": dict(f=-3, d=-1), "tail": dict(turn=32), "feet": dict(f=3), **SHUT, **MID}),
        (9, {"bird": dict(f=-8, d=1), "head": dict(f=-2), "tail": dict(turn=15), "feet": dict(f=1), **SHUT, **DOWN}),
        (13, {"bird": dict(f=-6, d=2), "head": dict(f=-1), **SHUT, **MID}),
        (17, {"bird": dict(f=-3, d=-2), **UP}), (22, REST)]),
    "Faint": dict(length=58, what="wings give out, drops to the floor and lies with its wings spread", poses=[
        (0, REST), (4, {"bird": dict(d=3, f=-1), "head": dict(d=1), **SHUT, **MID}),
        (9, {"bird": dict(d=0, f=-2), "head": dict(d=2), **SHUT, **UP}),
        (14, {"bird": dict(d=6, f=-2), "head": dict(d=3), "tail": dict(turn=15), **SHUT, **MID}),
        (19, {"bird": dict(d=12, f=-2), "head": dict(d=2), "tail": dict(turn=30), **SHUT, **wings("up", -8)}),
        (22, {"bird": dict(d=19, f=-2), "head": dict(d=1), "tail": dict(turn=40), **SHUT, **wings("up", -14)}),
        (25, floor(2, 0.80, 5, 20)), (28, floor(-2, 0.94, 2, 32)), (32, floor(0, 0.86, 4, 38)), (37, floor(0, 0.84, 5, 40))]),
}
