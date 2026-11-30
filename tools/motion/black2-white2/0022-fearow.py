SPRITE = "black2-white2/0022-fearow.spu"
# Fearow: on the wing, all neck and beak. It rears up and back, then dives in beak first and flaps back up; is
# knocked back in the air with its head thrown back; its wings give out and it drops to the floor, wings spread.
# Every part hangs from "whole-sprite" (the Idle's bob), so "all" is never posed: "bird" is the whole bird.
# Pivots are in whole-sprite's own space: 15 below where the picture shows them.
GROUPS = {
    "bird": dict(front=["hane01", "atama", "asi01", "karada", "asi02", "o", "hane04"],
                 back=["o", "wing-r", "body", "asi", "kubi", "atama", "wing-l"], pivot=dict(front=(1, -25), back=(-5, -25))),
    "head": dict(front=["atama"], back=["kubi", "atama"], pivot=dict(front=(-11, -55), back=(-4, -50)), parent="bird"),
    "tail": dict(front=["o"], back=["o"], pivot=dict(front=(9, -28), back=(-10, -28)), parent="bird"),
    "feet": dict(front=["asi01", "asi02"], back=["asi"], pivot=dict(front=(2, -33), back=(-3, -32)), parent="bird"),
    # the wing on the right of the screen and the one on the left, each about its shoulder (the part's own origin)
    "wing-right": dict(front=["hane01"], back=["wing-r"], pivot=dict(front=(6, -44), back=(1, -47)), parent="bird"),
    "wing-left": dict(front=["hane04"], back=["wing-l"], pivot=dict(front=(2, -43), back=(-6, -48)), parent="bird"),
}
SWAPS = {
    "eyes": dict(front=("atama-overlay", {"open": "atama-eyes-open", "closed": "atama-eyes-closed"}),
                 back=("atama-overlay", {"open": "atama-eyes-open", "closed": "atama-eyes-closed"})),
    "wr": dict(front=("hane01", {"up": "hane01", "down": "hane01-2", "mid": "hane01-3"}), back=("wing-r", {"up": "wing-r", "down": "wing-r-2", "mid": "wing-r-3"})),
    "wl": dict(front=("hane04", {"up": "hane04", "down": "hane04-2", "mid": "hane04-3"}), back=("wing-l", {"up": "wing-l", "down": "wing-l-2", "mid": "wing-l-3"})),
}
# where the Idle puts each wing drawing (it shifts the wing as it swaps), per view: (x, y, rot)
AT = {"up": dict(r=dict(front=(0, 0, 0), back=(0, 0, 0)), l=dict(front=(0, 0, 0), back=(0, 0, 0))),
      "down": dict(r=dict(front=(-4, 3, 0), back=(0, 3, 0)), l=dict(front=(-4, 3, 5), back=(0, 2, 0))),
      "mid": dict(r=dict(front=(-3, 3, 0), back=(0, 1, 0)), l=dict(front=(-3, -2, -25), back=(0, 0, 0)))}
def wings(state, droop=0):
    """Both wings on one drawing of the flap; droop turns the tips down (degrees)."""
    def place(side, sign): return {v: dict(x=x, y=y, rot=r + sign * droop) for v, (x, y, r) in AT[state][side].items()}
    return {"wr": state, "wl": state, "wing-right": place("r", 1), "wing-left": place("l", -1)}
REST = {}
SHUT = {"eyes": "closed"}
UP, DOWN, MID = wings("up"), wings("down"), wings("mid")
LAND = dict(front=34, back=39)   # how far it drops for its feet to reach the floor
def floor(sink=0, sy=0.86, head=6, nod=22, droop=0, tail=40):
    return {"bird": {v: dict(d=LAND[v] + sink, sy=sy) for v in LAND}, "head": dict(d=head, turn=nod), "tail": dict(turn=tail), "feet": dict(d=-2), **SHUT, **wings("mid", droop)}

MOVES = {
    "Attack": dict(length=50, what="rears up and back, dives in beak first, flaps back up", poses=[
        (0, REST), (3, {"bird": dict(f=-2, d=-2), "head": dict(f=-1, turn=-4), **MID}),
        (6, {"bird": dict(f=-5, d=-6), "head": dict(f=-2, turn=-8), "tail": dict(turn=-8), **DOWN}),
        (10, {"bird": dict(f=-7, d=-9), "head": dict(f=-3, turn=-12), "tail": dict(turn=-14), **MID}),
        (14, {"bird": dict(f=-8, d=-10), "head": dict(f=-4, turn=-15), "tail": dict(turn=-18), **UP}),
        (18, {"bird": dict(f=2, d=-4), "head": dict(f=0, turn=4), "feet": dict(f=-1), **MID}),
        (20, {"bird": dict(f=10, d=3), "head": dict(f=4, turn=10), "feet": dict(f=-2), "tail": dict(turn=20), **DOWN}),
        (23, {"bird": dict(f=14, d=6), "head": dict(f=6, turn=14), "feet": dict(f=-3), "tail": dict(turn=28), **DOWN}),
        (28, {"bird": dict(f=13, d=5), "head": dict(f=3, turn=6), "feet": dict(f=-1), "tail": dict(turn=14), **MID}),
        (32, {"bird": dict(f=8, d=-1), "head": dict(f=1), **UP}),
        (36, {"bird": dict(f=4, d=1), **DOWN}),
        (40, {"bird": dict(f=2, d=-1), **MID}), (44, REST)]),
    "Hit": dict(length=30, what="knocked back in the air, head thrown back, eyes shut, wings crumpled", poses=[
        (0, REST), (2, {"bird": dict(f=-5, d=-2), "head": dict(f=-2, turn=-10), "tail": dict(turn=18), "feet": dict(f=2), **SHUT, **MID}),
        (5, {"bird": dict(f=-10, d=-3), "head": dict(f=-3, turn=-16), "tail": dict(turn=28), "feet": dict(f=3), **SHUT, **wings("mid", 12)}),
        (9, {"bird": dict(f=-8, d=0), "head": dict(f=-2, turn=-8), "tail": dict(turn=14), "feet": dict(f=1), **SHUT, **wings("mid", 4)}),
        (13, {"bird": dict(f=-7, d=2), "head": dict(f=-2, turn=-11), **SHUT, **DOWN}),
        (17, {"bird": dict(f=-4, d=-1), "head": dict(turn=-4), **MID}),
        (21, {"bird": dict(f=-1, d=-1), **UP}), (25, REST)]),
    "Faint": dict(length=60, what="wings give out, drops to the floor and lies with wings spread and head down", poses=[
        (0, REST), (4, {"bird": dict(d=3), "head": dict(d=1, turn=6), **SHUT, **MID}),
        (9, {"bird": dict(d=-1, f=-2), "head": dict(d=1, turn=10), **SHUT, **UP}),
        (14, {"bird": dict(d=6, f=-2), "head": dict(d=2, turn=14), "tail": dict(turn=10), **SHUT, **MID}),
        (19, {"bird": dict(d=3, f=-2), "head": dict(d=2, turn=16), **SHUT, **UP}),
        (24, {"bird": dict(d=12, f=-2), "head": dict(d=2, turn=18), "tail": dict(turn=20), **SHUT, **wings("up", -6)}),
        (27, {"bird": dict(d=24, f=-2), "head": dict(d=1, turn=18), "tail": dict(turn=32), **SHUT, **wings("up", -10)}),
        (30, floor(2, 0.78, 9, 28, 10)), (33, floor(-1, 0.88, 6, 20, 4)), (37, floor(0, 0.84, 8, 26, 16)), (43, floor(0, 0.80, 11, 30, 24))]),
}
