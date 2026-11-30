SPRITE = "black2-white2/0120-staryu.spu"
# Staryu: a floating five-armed star with a gem core. It attacks by spinning into the foe like a thrown
# star, is knocked back with its arms trailing, and faints by sinking to the floor and falling flat.
# It has no feet and no face: every part belongs to "star", which spins and swells about the gem.
GROUPS = {
    "star": dict(front=["housaki", "hand-l2", "hand-r2", "hand-l1", "hand-r1", "body1"],
                 back=["dr-parts01", "dl-parts01", "tr-parts01", "tl-parts01", "body01"],
                 pivot=dict(front=(1, -27), back=(2, -23))),
    # the four side arms, each hinged where it joins the middle (the top arm is part of the middle).
    # An arm on the foe's side in front is on the foe's side in back: left in front, right in back.
    "up-foe": dict(front=["hand-l1"], back=["tr-parts01"], pivot=dict(front=(-3, -22), back=(2, -16)), parent="star"),
    "up-far": dict(front=["hand-r1"], back=["tl-parts01"], pivot=dict(front=(7, -22), back=(3, -22)), parent="star"),
    "lo-foe": dict(front=["hand-l2"], back=["dr-parts01"], pivot=dict(front=(0, -26), back=(0, -23)), parent="star"),
    "lo-far": dict(front=["hand-r2"], back=["dl-parts01"], pivot=dict(front=(0, -21), back=(3, -24)), parent="star"),
}
SWAPS = {}

def arms(uf=0, ur=0, lf=0, lr=0):
    return {"up-foe": dict(turn=uf), "up-far": dict(turn=ur), "lo-foe": dict(turn=lf), "lo-far": dict(turn=lr)}
def trail(a): return arms(a, a, -a, -a)       # every tip swept toward the foe (negative: swept back)
def droop(a): return arms(a, -a, a, -a)       # every tip sagging toward the floor
def star(turn=0, s=1.0): return dict(turn=turn, sx=s, sy=s)
REST = {}

MOVES = {
    "Attack": dict(length=50, what="gathers itself, spins into the foe like a thrown star, drifts back", poses=[
        (0, REST),
        (3, {"all": dict(f=-2), "star": star(s=0.96), **trail(-8)}),
        (6, {"all": dict(f=-4, d=-1), "star": star(s=0.92), **trail(-15)}),
        (10, {"all": dict(f=-5, d=-2), "star": star(s=0.9), **trail(-20)}),
        (14, {"all": dict(f=0), "star": star(90), **trail(-10)}),
        (16, {"all": dict(f=5), "star": star(180), **trail(-10)}),
        (18, {"all": dict(f=10), "star": star(270), **trail(-10)}),
        (20, {"all": dict(f=13), "star": star(0, 1.1), **trail(14)}),
        (23, {"all": dict(f=13), "star": star(90)}),
        (25, {"all": dict(f=12), "star": star(180)}),
        (27, {"all": dict(f=11), "star": star(270)}),
        (29, {"all": dict(f=10)}),
        (34, {"all": dict(f=6, d=-2), **trail(-8)}),
        (38, {"all": dict(f=2, d=-1), **trail(-4)}),
        (42, {"star": star(s=0.96)}),
        (45, REST)]),
    "Hit": dict(length=28, what="knocked back and tilted, arms trailing, then steadies", poses=[
        (0, REST),
        (2, {"all": dict(f=-6, d=-1), "star": dict(turn=-14, sx=0.9), **trail(14)}),
        (5, {"all": dict(f=-8, d=-1), "star": dict(turn=-20, sx=0.92), **trail(22)}),
        (8, {"all": dict(f=-7), "star": dict(turn=-10), **trail(10)}),
        (12, {"all": dict(f=-6), "star": dict(turn=-16), **trail(16)}),
        (16, {"all": dict(f=-4), "star": dict(turn=-6), **trail(6)}),
        (20, {"all": dict(f=-2)}),
        (24, REST)]),
    "Faint": dict(length=60, what="shudders, sags, sinks to the floor and falls flat on its back", poses=[
        (0, REST),
        (4, {"all": dict(f=-2), "star": dict(turn=-8), **droop(6)}),
        (9, {"all": dict(f=-2), "star": dict(turn=6), **droop(12)}),
        (15, {"all": dict(f=-3, d=1), "star": dict(turn=-8), **droop(18)}),
        (21, {"all": dict(f=-3, d=2, sy=0.92), **droop(22)}),
        (26, {"all": dict(f=-3, d=3, sy=0.74), **droop(16)}),
        (30, {"all": dict(f=-3, d=3, sy=0.54), **droop(10)}),
        (34, {"all": dict(f=-3, d=3, sy=0.42), **droop(6)}),
        (37, {"all": dict(f=-3, d=3, sy=0.5), **droop(6)}),
        (41, {"all": dict(f=-3, d=3, sy=0.42), **droop(6)})]),
}
