SPRITE = "black2-white2/0109-koffing.spu"
# Koffing: a floating balloon of gas. It swells up and rams the foe, venting gas behind it; when struck it is
# knocked back dented, a puff jolted out of it; fainting, it leaks, deflates, drops to the floor and lies
# there flat.
#
# The six gas puffs are invisible at rest (a blank drawing at a tenth of its size): the Idle swaps a puff in,
# grows it and lets it drift. Here each puff is a group of its own on the body, so it can be shown (swap
# "on"), grown (sx, sy of 10 is full size) and pushed out of its vent.
PUFFS = {  # name: front part, its puff drawing, the way out of its vent; and the same for the back view
    "ga": dict(front=("gs4", "gs4", (11, -2)), back=("kemu1", "kemu1", (-8, -1))),      # behind it, high
    "gb": dict(front=("gs6", "gs6-2", (10, -5)), back=("kemu6", "kemu6-2", (-9, 3))),  # behind it, low
    "gc": dict(front=("gs5", "gs5", (11, -2)), back=("kemu2", "kemu2", (-2, -6))),      # behind it, middle
    "gt": dict(front=("gs2", "gs2", (-5, -8)), back=("kemu3", "kemu3", (4, -5))),       # on top
    "gf": dict(front=("gs1", "gs1", (-11, -2)), back=("kemu4", "kemu4", (11, -6))),     # the foe's side
    "gl": dict(front=("gs3", "gs3", (-11, 8)), back=("kemu5", "kemu5", (9, 9))),        # the foe's side, low
}
AT = dict(gs1=(-16, -29), gs2=(1, -38), gs3=(-13, -20), gs4=(20, -36), gs5=(18, -25), gs6=(17, -16),
          kemu1=(-23, -46), kemu2=(-6, -57), kemu3=(16, -58), kemu4=(25, -30), kemu5=(13, -21), kemu6=(-14, -20))

GROUPS = {
    # the balloon: swells and squashes about its middle
    "body": dict(front=["atama", "kuti"], back=["body"], pivot=dict(front=(0, -37), back=(2, -36))),
    "mouth": dict(front=["kuti"], back=[], pivot=dict(front=(-2, -41), back=(2, -36)), parent="body"),
}
SWAPS = {"eyes": dict(front=("atama-overlay", {"open": "atama-eyes-open", "closed": "atama-eyes-closed"}))}
for name, p in PUFFS.items():
    GROUPS[name] = dict(front=[p["front"][0]], back=[p["back"][0]], parent="body",
                        pivot=dict(front=AT[p["front"][0]], back=AT[p["back"][0]]))
    SWAPS[name + "-puff"] = dict(front=(p["front"][0], {"on": p["front"][1]}), back=(p["back"][0], {"on": p["back"][1]}))


def puff(name, size, out, body=(1.0, 1.0)):
    """One puff showing: `size` of its full size, `out` of the way along its path out of the vent. It follows
    the balloon, so on a flattened balloon say how flat (`body`) and the puff keeps its own shape."""
    p = PUFFS[name]
    return {name: {v: dict(x=round(p[v][2][0] * out / body[0]), y=round(p[v][2][1] * out / body[1]), sx=10 * size / body[0], sy=10 * size / body[1])
                   for v in ("front", "back")},
            name + "-puff": "on"}

def vent(size, out, names=("ga", "gb", "gc")):
    pose = {}
    for n in names: pose.update(puff(n, size, out))
    return pose

def ball(f=0, d=0, sx=1.0, sy=1.0, mouth=None, **more):
    pose = {"all": dict(f=f, d=d), "body": dict(sx=sx, sy=sy), **more}
    if mouth: pose["mouth"] = dict(sx=mouth[0], sy=mouth[1])
    return pose

REST = {}
SHUT = {"eyes": "closed"}
WIDE = (1.3, 1.3)       # the mouth as wide as the Idle ever opens it
TIGHT = (0.85, 0.7)

# on the floor: the balloon stays upright and goes flat, its underside resting on the ground (the floor is
# 37 below its middle in the front view, 36 in the back view; its half height is 20)
def floor(sx, sy, lift=0, f=-3, **more):
    return {"all": dict(front=dict(f=f, d=37 - 20 * sy - lift), back=dict(f=f, d=36 - 20 * sy - lift)),
            "body": dict(sx=sx, sy=sy), "mouth": dict(sx=TIGHT[0], sy=TIGHT[1]), **SHUT, **more}

MOVES = {
    "Attack": dict(length=50, what="swells up, rams the foe venting gas behind it, drifts back", poses=[
        (0, REST),
        (3, ball(f=-2, sx=0.96, sy=0.96, mouth=TIGHT)),
        (6, ball(f=-5, d=-2, sx=1.08, sy=1.08, mouth=TIGHT, **SHUT)),
        (10, ball(f=-7, d=-3, sx=1.16, sy=1.16, mouth=TIGHT, **SHUT)),
        (14, ball(f=-8, d=-3, sx=1.22, sy=1.2, mouth=TIGHT, **SHUT)),
        (18, ball(f=2, d=-2, sx=1.14, sy=0.94, mouth=WIDE, **vent(0.55, 0.2))),
        (20, ball(f=9, d=-1, sx=1.16, sy=0.9, mouth=WIDE, **vent(0.9, 0.5))),
        (22, ball(f=13, sx=1.1, sy=0.92, mouth=WIDE, **vent(1.0, 0.8))),
        (25, ball(f=13, sx=0.9, sy=1.08, mouth=WIDE, **vent(1.0, 1.1))),
        (30, ball(f=11, sx=1.04, sy=0.98, mouth=WIDE, **vent(0.6, 1.4))),
        (34, ball(f=6, d=-1, mouth=(1.1, 1.1), **vent(0.3, 1.6, ("ga", "gb")))),
        (38, ball(f=2, d=-2)),
        (42, ball(f=-1, d=-1, sx=1.03, sy=0.98)),
        (45, REST)]),
    "Hit": dict(length=30, what="knocked back and dented, eyes shut, a puff jolted out of it, wobbles back", poses=[
        (0, REST),
        (2, ball(f=-5, sx=0.84, sy=1.1, mouth=TIGHT, **SHUT, **vent(0.5, 0.3, ("ga", "gt")))),
        (5, ball(f=-9, d=-2, sx=0.9, sy=1.06, mouth=TIGHT, **SHUT, **vent(0.85, 0.8, ("ga", "gt")))),
        (8, ball(f=-8, d=-2, sx=1.08, sy=0.93, mouth=TIGHT, **SHUT, **vent(0.7, 1.3, ("ga", "gt")))),
        (12, ball(f=-8, d=-1, sx=0.95, sy=1.04, mouth=TIGHT, **SHUT, **vent(0.35, 1.8, ("ga", "gt")))),
        (16, ball(f=-6, sx=1.03, sy=0.98, **SHUT)),
        (20, ball(f=-3, d=-1)),
        (24, ball(f=-1)),
        (26, REST)]),
    "Faint": dict(length=60, what="shudders and leaks, deflates, drops to the floor, bounces and lies flat", poses=[
        (0, REST),
        (4, ball(d=-2, sx=1.06, sy=0.95, mouth=TIGHT, **SHUT)),
        (9, ball(f=-1, d=-3, sx=0.95, sy=1.05, mouth=TIGHT, **SHUT, **puff("gt", 0.55, 0.3))),
        (14, ball(f=-2, d=-1, sx=0.93, sy=0.95, mouth=TIGHT, **SHUT, **puff("gt", 0.85, 1.0))),
        (19, ball(f=-2, d=3, sx=0.88, sy=0.9, mouth=TIGHT, **SHUT, **puff("gt", 0.6, 2.2))),
        (23, ball(f=-3, d=12, sx=0.84, sy=0.94, mouth=TIGHT, **SHUT, **puff("gt", 0.3, 3.2))),
        (26, floor(1.1, 0.66)),
        (29, floor(0.92, 0.86, lift=6)),
        (32, floor(1.14, 0.6)),
        (36, floor(1.06, 0.7, **puff("gt", 0.4, 1.6, (1.06, 0.7)))),
        (41, floor(1.1, 0.64, **puff("gt", 0.6, 2.4, (1.1, 0.64)))),
        (46, floor(1.1, 0.64, **puff("gt", 0.3, 3.2, (1.1, 0.64)))),
        (50, floor(1.1, 0.64))]),
}
