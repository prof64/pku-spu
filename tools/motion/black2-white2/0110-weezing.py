SPRITE = "black2-white2/0110-weezing.spu"
# Weezing: two floating heads of gas joined by a small orb, wreathed in six puffs. It draws its gas in and
# swells, rams the foe with the big head and blasts the gas out, the small head whipping after it; struck, it
# is knocked back dented with both pairs of eyes shut, its gas jolted loose; fainting, the gas thins away, it
# deflates, drops to the floor and lies flat, the small head slumped on the ground beside the big one.
#
# The six puffs show at rest (the Idle shrinks them away and grows them back). Each is a group of its own on
# the head it wreathes, so a pose can size it and push it along its own way out. They are in SWAPS so the
# Idle's swapping of their drawings is not copied into these moves.
PUFFS = {  # name: (front part, its way out), (back part, its way out), the head it belongs to
    "g1": dict(front=("kemuri01", (-9, 0)), back=("gas-4", (9, 0)), on="big"),        # the foe's side
    "g2": dict(front=("kemuri02", (-10, -4)), back=("gas-5", (10, -4)), on="big"),    # the foe's side, high
    "g3": dict(front=("kemuri03", (0, -10)), back=("gas-6", (0, -10)), on="orb"),     # on top
    "g4": dict(front=("kemuri04", (9, 3)), back=("gas", (-9, 3)), on="big"),          # behind it, low
    "g5": dict(front=("kemuri05", (9, -3)), back=("gas-3", (-9, 3)), on="small"),     # behind it
    "g6": dict(front=("kemuri06", (7, -7)), back=("gas-2", (-7, -7)), on="small"),    # behind it, high
}
AT = {"kemuri01": (-31, -44), "kemuri02": (-28, -66), "kemuri03": (5, -75), "kemuri04": (24, -26), "kemuri05": (34, -44),
      "kemuri06": (19, -70), "gas": (-21, -23), "gas-2": (-20, -69), "gas-3": (-36, -45), "gas-4": (32, -46),
      "gas-5": (26, -66), "gas-6": (-5, -74)}

GROUPS = {
    # the big head: swells and squashes about its middle, and carries the rest
    "big": dict(front=["atama1", "kuti"], back=["body-a"], pivot=dict(front=(-6, -35), back=(8, -35))),
    "mouth": dict(front=["kuti"], back=[], pivot=dict(front=(-9, -27), back=(8, -35)), parent="big"),
    "small": dict(front=["atama3"], back=["body-c"], pivot=dict(front=(15, -48), back=(-16, -47)), parent="big"),
    "orb": dict(front=["atama2"], back=["body-b"], pivot=dict(front=(-1, -61), back=(1, -61)), parent="big"),
}
SWAPS = {
    "eyes": dict(front=("atama1-overlay", {"open": "atama1-eyes-open", "closed": "atama1-eyes-closed"})),
    "eyes2": dict(front=("atama3-overlay", {"open": "atama3-eyes-open", "closed": "atama3-eyes-closed"})),
}
for name, p in PUFFS.items():
    GROUPS[name] = dict(front=[p["front"][0]], back=[p["back"][0]], parent=p["on"],
                        pivot=dict(front=AT[p["front"][0]], back=AT[p["back"][0]]))
    SWAPS[name + "-puff"] = dict(front=(p["front"][0], {"puff": p["front"][0]}), back=(p["back"][0], {"puff": p["back"][0]}))

ALL = tuple(PUFFS)

def gas(size, out, names=ALL):
    """The puffs at `size` of their own size, `out` of the way along their paths (negative: drawn in)."""
    return {n: {v: dict(x=round(PUFFS[n][v][1][0] * out), y=round(PUFFS[n][v][1][1] * out), sx=size, sy=size) for v in ("front", "back")}
            for n in names}

AHEAD, TOP, TRAIL = ("g1", "g2"), ("g3",), ("g4", "g5", "g6")

def cloud(size, foe, top, trail):
    """The whole wreath, each side its own way out: the gas hangs where it was while the heads move through it."""
    return {**gas(size, foe, AHEAD), **gas(size, top, TOP), **gas(size, trail, TRAIL)}

GONE = gas(0.02, 0)

def heads(f=0, d=0, sx=1.0, sy=1.0, small=None, orb=None, mouth=None, **more):
    pose = {"all": dict(f=f, d=d), "big": dict(sx=sx, sy=sy), **more}
    if small: pose["small"] = dict(f=small[0], d=small[1])
    if orb: pose["orb"] = dict(f=orb[0], d=orb[1])
    if mouth: pose["mouth"] = dict(sx=mouth[0], sy=mouth[1])
    return pose

REST = {}
SHUT = {"eyes": "closed", "eyes2": "closed"}
WIDE = (1.15, 1.3)
TIGHT = (0.9, 0.75)

# on the floor: the big head flat on the ground (the floor is 35 below its middle, its half height is 20),
# the small head dropped beside it (`drop`, in the big head's own squashed measure)
def floor(sx, sy, lift=0, f=-3, drop=0, back=-3, orb=3):
    return {"all": dict(f=f, d=35 - 20 * sy - lift), "big": dict(sx=sx, sy=sy), "small": dict(f=back, d=drop),
            "orb": dict(d=orb, f=-1), "mouth": dict(sx=TIGHT[0], sy=TIGHT[1]), **SHUT, **GONE}

MOVES = {
    "Attack": dict(length=52, what="draws its gas in and swells, rams the foe and blasts the gas out, drifts back", poses=[
        (0, REST),
        (3, heads(f=-2, sx=0.97, sy=0.97, **gas(0.9, -0.2))),
        (7, heads(f=-5, d=-2, sx=1.06, sy=1.06, mouth=TIGHT, **SHUT, **gas(0.7, -0.5))),
        (11, heads(f=-7, d=-3, sx=1.12, sy=1.12, mouth=TIGHT, **SHUT, **gas(0.45, -0.8))),
        (15, heads(f=-8, d=-3, sx=1.16, sy=1.14, mouth=TIGHT, **SHUT, **gas(0.3, -1.0))),
        (19, heads(f=3, d=-1, sx=1.1, sy=0.94, small=(-3, 0), orb=(-2, 0), mouth=WIDE, **cloud(0.8, 0.0, 0.3, 0.4))),
        (22, heads(f=11, sx=1.14, sy=0.9, small=(-4, -1), orb=(-3, 0), mouth=WIDE, **cloud(1.1, 0.1, 0.6, 0.9))),
        (25, heads(f=14, sx=0.92, sy=1.06, small=(3, 1), orb=(2, 0), mouth=WIDE, **cloud(1.15, 0.2, 0.8, 1.3))),
        (29, heads(f=13, sx=1.03, sy=0.98, small=(1, 0), mouth=WIDE, **cloud(1.1, 0.2, 0.9, 1.5))),
        (34, heads(f=8, d=-1, mouth=(1.05, 1.1), **cloud(0.9, 0.2, 0.6, 1.1))),
        (39, heads(f=3, d=-1, **cloud(0.9, 0.2, 0.4, 0.6))),
        (44, heads(f=-1, sx=1.02, sy=0.99, **cloud(1.0, 0.1, 0.1, 0.2))),
        (48, REST)]),
    "Hit": dict(length=30, what="knocked back and dented, all eyes shut, the small head thrown further, gas jolted loose", poses=[
        (0, REST),
        (2, heads(f=-5, sx=0.86, sy=1.08, small=(-3, -2), orb=(-2, 0), mouth=TIGHT, **SHUT, **cloud(0.85, 0.8, 0.5, 0.1))),
        (5, heads(f=-9, d=-2, sx=0.9, sy=1.05, small=(-5, -3), orb=(-3, 0), mouth=TIGHT, **SHUT, **cloud(0.6, 1.4, 0.9, 0.2))),
        (8, heads(f=-8, d=-1, sx=1.07, sy=0.94, small=(-2, 1), orb=(1, 0), mouth=TIGHT, **SHUT, **cloud(0.45, 1.7, 1.1, 0.3))),
        (12, heads(f=-8, sx=0.96, sy=1.03, small=(-3, 0), mouth=TIGHT, **SHUT, **cloud(0.5, 1.3, 0.8, 0.3))),
        (16, heads(f=-6, small=(-1, 0), **SHUT, **cloud(0.7, 0.8, 0.5, 0.2))),
        (20, heads(f=-3, d=-1, **cloud(0.9, 0.4, 0.3, 0.1))),
        (24, heads(f=-1, **cloud(1.0, 0.1, 0.1, 0.0))),
        (27, REST)]),
    "Faint": dict(length=62, what="its gas thins away, it deflates, drops to the floor and lies flat, the small head slumped beside it", poses=[
        (0, REST),
        (4, heads(d=-2, sx=1.05, sy=0.95, mouth=TIGHT, **SHUT, **gas(0.9, 0.3))),
        (9, heads(f=-1, d=-3, sx=0.95, sy=1.04, small=(0, 2), mouth=TIGHT, **SHUT, **gas(0.7, 0.8))),
        (14, heads(f=-2, sx=0.93, sy=0.94, small=(-1, 4), orb=(0, 2), mouth=TIGHT, **SHUT, **gas(0.5, 1.2))),
        (19, heads(f=-2, d=4, sx=0.9, sy=0.9, small=(-1, 6), orb=(0, 3), mouth=TIGHT, **SHUT, **gas(0.3, 1.6))),
        (23, heads(f=-3, d=11, sx=0.88, sy=0.94, small=(-1, 2), orb=(0, 1), mouth=TIGHT, **SHUT, **gas(0.15, 2.0))),
        (26, floor(1.1, 0.68, drop=8)),
        (29, floor(0.95, 0.88, lift=5, drop=6)),
        (32, floor(1.12, 0.64, drop=14)),
        (37, floor(1.08, 0.7, drop=15, back=-5)),
        (42, floor(1.1, 0.66, drop=17, back=-5))]),
}
