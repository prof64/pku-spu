SPRITE = "black2-white2/0121-starmie.spu"
# Starmie: two stars back to back about a gem core; the rear star is always turning. It attacks by
# rising and whirling down into the foe like a saw blade, is knocked back tilted with its arms trailing,
# and faints as the rear star grinds to a stop: it sinks to the floor and falls flat.
# No feet, no face: every part belongs to "star", which spins and swells about the gem.
GROUPS = {
    "star": dict(front=["houseki", "foot-l2", "foot-l1", "hand-l1", "hand-r1", "body", "part-6"],
                 back=["hosi2", "hosi1-e", "hosi1-d", "hosi1-c", "hosi1-b", "hosi1-a"],
                 pivot=dict(front=(0, -30), back=(-3, -31))),
    # the rear star (in front of the camera in the back view), turning about its own middle
    "rear": dict(front=["part-6"], back=["hosi2"], pivot=dict(front=(4, -28), back=(-4, -30)), parent="star"),
    # the near star's four side arms (its top arm is part of the middle). Foe's side: left in front, right in back.
    "up-foe": dict(front=["hand-l1"], back=["hosi1-c"], pivot=dict(front=(-7, -25), back=(5, -32)), parent="star"),
    "up-far": dict(front=["hand-r1"], back=["hosi1-b"], pivot=dict(front=(6, -25), back=(-10, -32)), parent="star"),
    "lo-foe": dict(front=["foot-l1"], back=["hosi1-e"], pivot=dict(front=(3, -29), back=(1, -24)), parent="star"),
    "lo-far": dict(front=["foot-l2"], back=["hosi1-d"], pivot=dict(front=(0, -27), back=(-7, -26)), parent="star"),
}
# the back view turns its rear star by swapping three drawings of it; naming it here lets a move set its pace
SWAPS = {"rearpic": dict(back=("hosi2", {"a": "hosi2", "b": "hosi2-2", "c": "hosi2-3"}))}

def arms(uf=0, ur=0, lf=0, lr=0):
    return {"up-foe": dict(turn=uf), "up-far": dict(turn=ur), "lo-foe": dict(turn=lf), "lo-far": dict(turn=lr)}
def trail(a): return arms(a, a, -a, -a)       # every tip swept toward the foe (negative: swept back)
def droop(a): return arms(a, -a, a, -a)       # every tip sagging toward the floor
def star(turn=0, s=1.0): return dict(turn=turn, sx=s, sy=s)
REST = {}

CYCLE = [("a", 0), ("b", 0), ("c", 0), ("a", 15)]   # the Idle's own order, one step every 3 ticks
def whirl(poses, steps, eighth=45):
    """The poses, with the rear star advanced one step at each tick in `steps` (front: an eighth of a turn
    every second step, as in the Idle, or `eighth` degrees; back: the next drawing). After the last step it
    holds where it is: end a faint on a half turn, since a flattened star must not be left at an odd angle."""
    ticks = sorted({t for t, _ in poses} | set(steps)); out = []
    for t in ticks:
        base = [p for pt, p in poses if pt <= t][-1]
        n = sum(1 for s in steps if s <= t)
        pic, rot = CYCLE[n % 4]
        out.append((t, {**base, "rear": dict(front=dict(rot=eighth * (n // 2) % 360), back=dict(rot=rot)), "rearpic": pic}))
    return out
def then(poses, tail): return poses + tail          # poses after the whirl has stopped (the rear star at rest)

MOVES = {
    "Attack": dict(length=54, what="rises with its rear star whirring, whirls down into the foe, drifts back", poses=then(whirl([
        (0, REST),
        (3, {"all": dict(f=-2, d=-2), "star": star(s=0.97), **trail(-8)}),
        (6, {"all": dict(f=-4, d=-4), "star": star(s=0.94), **trail(-14)}),
        (10, {"all": dict(f=-5, d=-6), "star": star(s=0.92), **trail(-18)}),
        (16, {"all": dict(f=0, d=-4), "star": star(90), **trail(-10)}),
        (18, {"all": dict(f=5, d=-2), "star": star(180), **trail(-10)}),
        (20, {"all": dict(f=10), "star": star(270), **trail(-10)}),
        (22, {"all": dict(f=13), "star": star(0, 1.08), **trail(12)}),
        (25, {"all": dict(f=13), "star": star(90)}),
        (27, {"all": dict(f=13), "star": star(180)}),
        (29, {"all": dict(f=12), "star": star(270)}),
        (31, {"all": dict(f=11)}),
        (37, {"all": dict(f=7, d=-2), **trail(-8)}),
        (41, {"all": dict(f=3, d=-1), **trail(-4)}),
        (45, {"star": star(s=0.97)}),
    ], list(range(2, 46, 2))), [(48, REST)])),
    "Hit": dict(length=30, what="knocked back and tilted, arms trailing, the rear star stalling, then steadies", poses=then(whirl([
        (0, REST),
        (2, {"all": dict(f=-6, d=-1), "star": dict(turn=-12, sx=0.92), **trail(14)}),
        (5, {"all": dict(f=-9, d=-1), "star": dict(turn=-18, sx=0.94), **trail(22)}),
        (8, {"all": dict(f=-8), "star": dict(turn=-9), **trail(10)}),
        (12, {"all": dict(f=-7), "star": dict(turn=-15), **trail(16)}),
        (16, {"all": dict(f=-5), "star": dict(turn=-6), **trail(6)}),
        (20, {"all": dict(f=-2)}),
    ], [14, 17, 20, 23]), [(26, REST)])),
    "Faint": dict(length=62, what="shudders as its rear star grinds to a stop, sags, sinks to the floor and falls flat", poses=whirl([
        (0, REST),
        (4, {"all": dict(f=-2), "star": dict(turn=-8), **droop(6)}),
        (9, {"all": dict(f=-2), "star": dict(turn=6), **droop(12)}),
        (15, {"all": dict(f=-3, d=1), "star": dict(turn=-8), **droop(18)}),
        (21, {"all": dict(f=-3, d=3, sy=0.92), **droop(22)}),
        (27, {"all": dict(f=-3, d=4, sy=0.74), **droop(16)}),
        (31, {"all": dict(f=-3, d=4, sy=0.56), **droop(10)}),
        (35, {"all": dict(f=-3, d=4, sy=0.42), **droop(6)}),
        (38, {"all": dict(f=-3, d=4, sy=0.5), **droop(6)}),
        (42, {"all": dict(f=-3, d=4, sy=0.42), **droop(6)}),
    ], [3, 6, 10, 15], eighth=90)),
}
