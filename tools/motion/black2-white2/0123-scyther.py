SPRITE = "black2-white2/0123-scyther.spu"
# Scyther: a mantis with a scythe for each forearm. It attacks by rearing back with both scythes raised,
# then darting in and slashing them down; flinches with its wings thrown back; and collapses forward
# onto the floor, wings and scythes gone limp.
GROUPS = {
    # everything but the legs: it drops onto them in the faint
    "torso": dict(front=["atama", "te01", "kata", "ude", "hane2", "hane1", "karada1", "karada2", "te02"],
                  back=["r-wings01", "l-wings01", "r-hand01", "r-arm02", "r-arm01", "body02", "body01", "head01",
                        "l-arm01", "l-hand01"],
                  pivot=dict(front=(4, -20), back=(-2, -18))),
    "legs": dict(front=["momo", "asi02", "asi01"],
                 back=["r-foot01", "r-leg02", "r-leg01", "l-foot01", "l-leg02", "l-leg01"],
                 pivot=dict(front=(8, 2), back=(-6, 0))),
    "head": dict(front=["atama"], back=["head01"], pivot=dict(front=(-3, -27), back=(5, -30)), parent="torso"),
    # each scythe about its wrist: its right one (behind the body from the front) and its left one
    "blade-r": dict(front=["te02"], back=["r-hand01"], pivot=dict(front=(-13, -30), back=(16, -23)), parent="torso"),
    "blade-l": dict(front=["te01"], back=["l-hand01"], pivot=dict(front=(0, -15), back=(-5, -19)), parent="torso"),
    "wing-a": dict(front=["hane1"], back=["r-wings01"], pivot=dict(front=(-8, -34), back=(5, -34)), parent="torso"),
    "wing-b": dict(front=["hane2"], back=["l-wings01"], pivot=dict(front=(0, -32), back=(-1, -34)), parent="torso"),
}
SWAPS = {"eyes": dict(front=("atama-overlay", {"open": "atama-eyes-open", "closed": "atama-eyes-closed"}),
                      back=("head01-overlay", {"open": "head01-eyes-open", "closed": "head01-eyes-closed"}))}

REST = {}
SHUT = {"eyes": "closed"}
def blades(r, l=None): return {"blade-r": dict(turn=r), "blade-l": dict(turn=r if l is None else l)}
def wings(a, b=None): return {"wing-a": dict(turn=a), "wing-b": dict(turn=a if b is None else b)}
# dropped onto the floor: the torso sunk onto folded legs (each view by its own height), head down
def sunk(k, head=0): return {"torso": dict(front=dict(d=16 * k, f=3 * k), back=dict(d=10 * k, f=3 * k)),
                             "legs": dict(sy=1 - 0.5 * k), "head": dict(d=head), **SHUT}

MOVES = {
    "Attack": dict(length=50, what="rears back with both scythes raised, darts in and slashes them down", poses=[
        (0, REST),
        (3, {"all": dict(f=-2), **blades(-30), **wings(-8)}),
        (6, {"all": dict(f=-4, d=-1), "head": dict(f=-1), **blades(-60, -35), **wings(-15)}),
        (9, {"all": dict(f=-6, d=-2), "head": dict(f=-1), **blades(-90, -50), **wings(-22)}),
        (17, {"all": dict(f=2, d=-3), "head": dict(f=1), **blades(-90, -50), **wings(10)}),
        (19, {"all": dict(f=9, d=-2), "head": dict(f=2), **blades(-40, -20), **wings(20)}),
        (21, {"all": dict(f=13), "head": dict(f=2), **blades(20, 25), **wings(25)}),
        (28, {"all": dict(f=12), "head": dict(f=1), **blades(14, 18), **wings(15)}),
        (33, {"all": dict(f=7, d=-2), **blades(6, 8), **wings(-6)}),
        (38, {"all": dict(f=2, d=-1), **blades(0), **wings(-10)}),
        (42, REST)]),
    "Hit": dict(length=28, what="knocked back, eyes shut, wings and scythes thrown back", poses=[
        (0, REST),
        (2, {"all": dict(f=-5, d=-1), "head": dict(f=-2), **SHUT, **blades(-20), **wings(-20)}),
        (5, {"all": dict(f=-8, d=-2), "head": dict(f=-3), **SHUT, **blades(-32), **wings(-32)}),
        (9, {"all": dict(f=-6), "head": dict(f=-1), **SHUT, **blades(-18), **wings(-18)}),
        (13, {"all": dict(f=-7), "head": dict(f=-2), **SHUT, **blades(-24), **wings(-24)}),
        (17, {"all": dict(f=-4), "head": dict(f=-1), **blades(-10), **wings(-10)}),
        (21, {"all": dict(f=-1), **blades(-3), **wings(-4)}),
        (24, REST)]),
    "Faint": dict(length=58, what="sways, its wings droop, and it drops forward onto the floor", poses=[
        (0, REST),
        (5, {"all": dict(f=-2), "head": dict(f=-1), **SHUT, **wings(-10)}),
        (11, {"all": dict(f=1), "head": dict(f=1, d=1), **SHUT, **wings(-25), **blades(8)}),
        (18, {"all": dict(f=-1), **sunk(0.15, 2), **wings(-45), **blades(4)}),
        (24, {**sunk(0.45, 3), **wings(-60), **blades(-12, -20)}),
        (27, {**sunk(0.8, 4), **wings(-75), **blades(-10, -35)}),
        (30, {**sunk(1.05, 6), **wings(-90), **blades(-5, -46)}),
        (34, {**sunk(0.95, 4), **wings(-90), **blades(0, -46)}),
        (38, {**sunk(1, 5), **wings(-90), **blades(0, -46)})]),
}
