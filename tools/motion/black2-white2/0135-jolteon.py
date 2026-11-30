SPRITE = "black2-white2/0135-jolteon.spu"
# Jolteon: a lean, spiky dog on four long legs. It crouches with its spines bristling and darts at the foe
# in a flat dash, is knocked back with its head thrown up, and when it faints its legs buckle and it
# tips over onto its side.
PIVOT = dict(front=(6, -1), back=(-2, -1))
GROUPS = {
    # everything the legs carry
    "upper": dict(front=["karada", "karada2", "ke01", "ke02", "atama", "l-ear01", "r-ear01"],
                  back=["body01", "body02", "parts01", "parts02", "parts03", "head01", "l-ear01", "r-ear01"],
                  pivot=dict(front=(6, -2), back=(-2, -2))),
    "head": dict(front=["atama", "l-ear01", "r-ear01"], back=["head01", "l-ear01", "r-ear01"],
                 pivot=dict(front=(-4, -24), back=(10, -24)), parent="upper"),
    # the ear laid back, and the one standing up
    "ear-back": dict(front=["l-ear01"], back=["l-ear01"], pivot=dict(front=(-3, -34), back=(12, -34)), parent="head"),
    "ear-up": dict(front=["r-ear01"], back=["r-ear01"], pivot=dict(front=(-10, -37), back=(17, -35)), parent="head"),
    # the spines over its haunches
    "spines": dict(front=["ke02"], back=["parts02", "parts03"], pivot=dict(front=(11, -24), back=(-5, -24)), parent="upper"),
    # the white ruff round its neck
    "ruff": dict(front=["ke01"], back=["parts01"], pivot=dict(front=(-2, -13), back=(8, -14)), parent="upper"),
    # the legs stay on the floor and shorten as the body sinks
    "fleg-a": dict(front=["pl-leg01", "pl-foot01"], back=["pl-leg01", "pl-foot01"], pivot=dict(front=(2, -1), back=(11, -3))),
    "fleg-b": dict(front=["pr-leg01", "pr-foot01"], back=["pr-leg01", "pr-foot01"], pivot=dict(front=(-5, -4), back=(4, -6))),
    "hleg-a": dict(front=["bl-leg01", "bl-foot01"], back=["bl-leg01", "bl-foot01"], pivot=dict(front=(19, -4), back=(-16, -3))),
    "hleg-b": dict(front=["br-leg01", "br-foot01"], back=["br-leg01", "br-foot01"], pivot=dict(front=(11, -7), back=(-6, -1))),
}
SWAPS = {"eyes": dict(front=("atama-overlay", {"open": "atama-eyes-open", "closed": "atama-eyes-closed"}),
                      back=("head01-overlay", {"open": "body01-2-eyes-open", "closed": "body01-2-eyes-closed"}))}

# how long each leg is, floor to where it meets the body, per view
LEGS = {"fleg-a": (16, 11), "fleg-b": (12, 8), "hleg-a": (10, 13), "hleg-b": (13, 14)}
def sink(d, **more):
    """The body lowered d pixels on bending legs."""
    out = {"upper": dict(d=d, **more)}
    for leg, (lf, lb) in LEGS.items():
        out[leg] = dict(front=dict(sy=round(max(0.45, 1 - d / lf), 2)), back=dict(sy=round(max(0.45, 1 - d / lb), 2)))
    return out
def head(f=0, d=0): return {"head": dict(f=f, d=d)}
def ears(a, b=None): return {"ear-back": dict(turn=a), "ear-up": dict(turn=a if b is None else b)}
def spines(s, a=0): return {"spines": dict(sx=s, sy=s, turn=a)}
# in the air: forelegs reaching for the foe, hind legs trailing
LEAP = {"fleg-a": dict(f=3, d=-2), "fleg-b": dict(f=2, d=-2), "hleg-a": dict(f=-2, d=-1), "hleg-b": dict(f=-2, d=-1)}
REST = {}
SHUT = {"eyes": "closed"}
def sprawl(k=1.0):
    """The legs lying flat along the floor: forelegs stretched out toward the foe, hind legs out behind (k: how far out)."""
    r = lambda v: round(v * k)
    return {"fleg-a": dict(front=dict(rot=90, x=r(-25), y=-2), back=dict(rot=-90, x=r(19), y=-2)),
            "fleg-b": dict(front=dict(rot=90, x=r(-20), y=1), back=dict(rot=-90, x=r(23), y=1)),
            "hleg-a": dict(front=dict(rot=-90, x=r(12), y=1), back=dict(rot=90, x=r(-10), y=-6)),
            "hleg-b": dict(front=dict(rot=-90, x=r(16), y=4), back=dict(rot=90, x=r(-12), y=-5))}
def flat(drop, chin, sy=1.0, ear=-40, droop=-16, k=1.0):
    """Down on its belly: the body on the floor between its splayed legs, chin `chin` pixels lower, ears and spines limp."""
    return {"upper": dict(front=dict(d=drop, sy=sy), back=dict(d=drop + 1, sy=sy)), **sprawl(k), **head(2, chin), **SHUT,
            "ear-back": dict(turn=ear), "ear-up": dict(turn=ear * 1.4), "spines": dict(sx=0.92, sy=0.88, turn=droop), "ruff": dict(sy=0.78)}

MOVES = {
    "Attack": dict(length=46, what="crouches with its spines bristling, darts at the foe in a flat dash, hops back", poses=[
        (0, REST),
        (3, {**sink(2), "all": dict(f=-2), **ears(-10), **spines(1.06)}),
        (6, {**sink(4), "all": dict(f=-4), **head(-1, 1), **ears(-20), **spines(1.12, 4)}),
        (13, {**sink(5), "all": dict(f=-5), **head(-1, 2), **ears(-26), **spines(1.18, 6)}),
        (16, {**LEAP, "all": dict(f=5, d=-2), "upper": dict(sx=1.05), **head(2, 0), **ears(-32), **spines(1.0, -8)}),
        (19, {**LEAP, "all": dict(f=13, d=-2), "upper": dict(sx=1.08), **head(4, 1), **ears(-38), **spines(0.94, -12)}),
        (23, {**sink(2), "all": dict(f=14), **head(3, 2), **ears(-20), **spines(1.0, -6)}),
        (28, {"all": dict(f=8, d=-3), **ears(8), **spines(1.04, 4)}),
        (33, {"all": dict(f=3, d=-2), **ears(4)}),
        (37, {**sink(2), **ears(-6)}),
        (41, REST)]),
    "Hit": dict(length=28, what="knocked back with its head thrown up and eyes shut, then steadies", poses=[
        (0, REST),
        (2, {"all": dict(f=-5, d=-2), **head(-2, -2), **SHUT, **ears(-20), **spines(1.08, 6)}),
        (5, {**sink(2), "all": dict(f=-9), **head(-3, -3), **SHUT, **ears(-36), **spines(1.14, 12)}),
        (8, {**sink(1), "all": dict(f=-7), **head(-2, -1), **SHUT, **ears(-22), **spines(1.06, 6)}),
        (12, {**sink(2), "all": dict(f=-8), **head(-3, -2), **SHUT, **ears(-28), **spines(1.1, 8)}),
        (17, {"all": dict(f=-3), **head(-1, 0), **ears(-10)}),
        (22, REST)]),
    "Faint": dict(length=58, what="sways, its legs buckle and splay, and it drops flat on its belly with its chin on the floor", poses=[
        (0, REST),
        (5, {"all": dict(f=-2), **head(-1, 1), **SHUT, **ears(-12)}),
        (11, {**sink(2), "all": dict(f=1), **head(1, 2), **SHUT, **ears(-20), **spines(0.96, -4)}),
        (17, {**sink(4), "all": dict(f=-1), **head(0, 4), **SHUT, **ears(-28), **spines(0.94, -8)}),
        (22, {**sink(6), **head(1, 5), **SHUT, **ears(-34), **spines(0.92, -10)}),
        (26, flat(9, 6, ear=-36, droop=-12, k=0.8)),
        (29, flat(12, 9, sy=0.9, ear=-48, droop=-20)),
        (33, flat(10, 7, ear=-36, droop=-14)),
        (37, flat(11, 8, sy=0.96, ear=-42, droop=-17))]),
}
