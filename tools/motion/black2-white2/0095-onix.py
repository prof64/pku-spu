import math

SPRITE = "black2-white2/0095-onix.spu"
# Onix: a chain of boulders rising from a coil on the floor, arching over and down to the head.
# No boulder is ever turned: each one slides, a little more than the one below it, so the arch
# bends like a chain. It rears back and rams head first, is knocked back along its whole length,
# and its arch gives way: the boulders drop into a low heap with the head on the floor.

# the chain from the floor up to the neck, one boulder per group, then the head; the tail from its root to its tip
CHAIN = dict(front=["body71", "body61", "body51", "body41", "body31", "body21", "body11"],
             back=["body-3", "body-4", "nody", "body-5", "body-6", "body-7", "body-8"])
TAIL = dict(front=[["bodya1"], ["bodyb1"], ["bodyc1"], ["bodyd1"]],
            back=[[], ["body-a1"], ["bdoy-b1"], ["body-c1"]])
NOWHERE = dict(front=(0, 0), back=(0, 0))          # nothing turns, so no pivot matters
GROUPS = {f"s{i + 1}": dict(front=[CHAIN["front"][i]], back=[CHAIN["back"][i]], pivot=NOWHERE) for i in range(7)}
GROUPS["head"] = dict(front=["head1", "mouth1"], back=["head1", "mouth1"], pivot=NOWHERE)
GROUPS["jaw"] = dict(front=["mouth1"], back=["mouth1"], pivot=NOWHERE, parent="head")
for i in range(4):
    GROUPS[f"t{i + 1}"] = dict(front=TAIL["front"][i], back=TAIL["back"][i], pivot=NOWHERE)

SWAPS = {"eyes": dict(front=("head1-overlay", {"open": "head1-eyes-open", "closed": "head1-eyes-closed"}),
                      back=("head1-overlay", {"open": "head1-eyes-open", "closed": "head1-eyes-closed"}))}

# where each piece ends up when the arch has given way, in screen pixels from rest (x right, y down):
# every boulder on the floor, the ones from the top of the arch lying furthest back, the head out in front
DOWN = dict(
    front=dict(s1=(0, 8), s2=(1, 13), s3=(2, 17), s4=(5, 22), s5=(7, 31), s6=(3, 33), s7=(-1, 28), head=(-7, 20),
               t1=(1, 10), t2=(2, 13), t3=(3, 16), t4=(4, 21)),
    back=dict(s1=(0, 9), s2=(-3, 19), s3=(-3, 27), s4=(-2, 35), s5=(0, 38), s6=(3, 34), s7=(4, 26), head=(5, 14),
              t1=(0, 0), t2=(0, 0), t3=(-1, 3), t4=(-2, 6)))


def pose(H=(0, 0), A=(0, 0), T=(0, 0), slide=0, jaw=0, eyes=None, fall=0.0, power=1.5):
    """H: how far the head goes (toward the foe, down); each boulder below it goes less.
    A: how far the top of the arch goes; T: the tail's tip; slide: the whole body toward the foe;
    fall: 0 standing to 1 collapsed (the head leads, the foot of the arch lags)."""
    p = {}
    names = [f"s{i}" for i in range(1, 8)] + ["head"]
    for i, n in enumerate(names, 1):
        w, u = (i / 8) ** power, math.sin(math.pi * i / 8)
        k = min(1.0, fall * (1.0 + 0.3 * i / 8))
        f, d = (w * H[0] + u * A[0]) * (1 - k), (w * H[1] + u * A[1]) * (1 - k)
        p[n] = {v: dict(f=f, d=d, x=DOWN[v][n][0] * k, y=DOWN[v][n][1] * k) for v in ("front", "back")}
    for i in range(1, 5):
        n, w = f"t{i}", i / 4
        p[n] = {v: dict(f=w * T[0] * (1 - fall), d=w * T[1] * (1 - fall), x=DOWN[v][n][0] * fall, y=DOWN[v][n][1] * fall)
                for v in ("front", "back")}
    if slide: p["all"] = dict(f=slide)
    if jaw: p["jaw"] = dict(front=dict(d=jaw), back=dict(d=min(jaw, 2)))   # the back view's jaw hangs by less: further and it comes off
    if eyes: p["eyes"] = eyes
    return p


REST = {}
MOVES = {
    "Attack": dict(length=50, what="rears back and up, then rams its head forward and down, and draws back", poses=[
        (0, REST),
        (3, pose(H=(-3, -2), A=(-1, -1), T=(0, -1))),
        (7, pose(H=(-7, -5), A=(-3, -3), T=(1, -3), slide=-1)),
        (11, pose(H=(-9, -7), A=(-4, -4), T=(1, -4), slide=-2)),
        (17, pose(H=(-10, -8), A=(-4, -5), T=(1, -4), slide=-2, jaw=1)),
        (19, pose(H=(2, -2), A=(2, -1), T=(-1, -1), slide=1, jaw=3)),
        (21, pose(H=(15, 4), A=(6, 2), T=(-2, 2), slide=4, jaw=4)),
        (24, pose(H=(13, 3), A=(5, 2), T=(-2, 1), slide=4, jaw=4)),
        (29, pose(H=(14, 4), A=(6, 2), T=(-1, 1), slide=4, jaw=3)),
        (33, pose(H=(7, 1), A=(3, 0), T=(0, 0), slide=2, jaw=1)),
        (37, pose(H=(1, -1), A=(0, -1), T=(0, -1))),
        (41, pose(H=(-2, -1), A=(-1, 0))),
        (45, REST)]),
    "Hit": dict(length=28, what="its whole arch is knocked back, eyes shut, shudders and comes back", poses=[
        (0, REST),
        (2, pose(H=(-9, -3), A=(-4, 0), T=(1, -2), slide=-2, eyes="closed")),
        (4, pose(H=(-14, -5), A=(-6, 1), T=(2, -4), slide=-4, eyes="closed", jaw=2)),
        (8, pose(H=(-10, -3), A=(-4, 0), T=(1, -2), slide=-3, eyes="closed", jaw=1)),
        (11, pose(H=(-12, -4), A=(-5, 1), T=(2, -3), slide=-4, eyes="closed", jaw=1)),
        (14, pose(H=(-7, -2), A=(-3, 0), T=(1, -2), slide=-3, eyes="closed")),
        (18, pose(H=(-3, -1), A=(-1, 0), T=(0, -1), slide=-1)),
        (21, pose(H=(1, 0))),
        (24, REST)]),
    "Faint": dict(length=58, what="reels, its arch gives way and the boulders drop into a heap, head on the floor", poses=[
        (0, REST),
        (4, pose(H=(-4, -1), A=(-1, 0), eyes="closed")),
        (10, pose(H=(3, 2), A=(1, 1), eyes="closed")),
        (16, pose(H=(-6, -3), A=(-2, -1), T=(0, -1), eyes="closed", jaw=1)),
        (22, pose(H=(-3, 0), A=(-1, 1), eyes="closed", jaw=2, fall=0.08)),
        (25, pose(eyes="closed", jaw=2, fall=0.25)),
        (28, pose(eyes="closed", jaw=2, fall=0.52)),
        (30, pose(eyes="closed", jaw=1, fall=0.8)),
        (32, pose(eyes="closed", fall=1.0)),
        (35, pose(eyes="closed", fall=0.93)),
        (38, pose(eyes="closed", fall=1.0))]),
}
