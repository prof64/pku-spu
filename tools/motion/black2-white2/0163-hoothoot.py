SPRITE = "black2-white2/0163-hoothoot.spu"
# Hoothoot: a round owl balanced on one foot, two stubby wings, two clock-hand feathers on its head.
# It hops in and pecks, is knocked back with its wings thrown up, and topples off its foot onto its side.
PIVOT = dict(front=(2, -1), back=(1, -1))
GROUPS = {
    # everything above the leg: squashes onto the leg as one
    "upper": dict(front=["body03", "l-arm03", "r-arm03", "l-angl03", "r-angl03", "tail01"],
                  back=["body03", "l-arm03", "r-arm03", "l-angl03", "r-angl03", "tail03"],
                  pivot=dict(front=(2, -9), back=(1, -9))),
    "wing-l": dict(front=["l-arm03"], back=["l-arm03"], pivot=dict(front=(11, -20), back=(-9, -22)), parent="upper"),
    "wing-r": dict(front=["r-arm03"], back=["r-arm03"], pivot=dict(front=(-9, -20), back=(10, -21)), parent="upper"),
    "crest-l": dict(front=["l-angl03"], back=["l-angl03"], pivot=dict(front=(-1, -29), back=(1, -31)), parent="upper"),
    "crest-r": dict(front=["r-angl03"], back=["r-angl03"], pivot=dict(front=(-2, -29), back=(3, -31)), parent="upper"),
}
SWAPS = {"eyes": dict(front=("body03-overlay", {"open": "body03-eyes-open", "closed": "body03-eyes-closed"}))}

def wings(a, b=None):
    """Both wings raised by a degrees (negative: pressed down); b for the right wing if it differs."""
    b = a if b is None else b
    return {"wing-l": dict(front=dict(rot=-a), back=dict(rot=a)), "wing-r": dict(front=dict(rot=b), back=dict(rot=-b))}
def feathers(l, r):
    """The two head feathers, each dropped outward from the middle by so many degrees (negative: inward)."""
    return {"crest-l": dict(front=dict(rot=l), back=dict(rot=-l)), "crest-r": dict(front=dict(rot=-r), back=dict(rot=r))}
def crest(lean=0, spread=0):
    """The two head feathers: leaning toward the foe, and spread apart."""
    return feathers(spread - lean, spread + lean)
REST = {}
SHUT = {"eyes": "closed"}
# on its side: the wing underneath lies along the floor, the one on top sticks up limp, the feathers droop;
# bx slides it back toward the middle in the back view, where its feathers reach the frame's left edge
def down(lift, wl=-65, wr=-10, fl=10, fr=-30, bx=0):
    return {"all": dict(front=dict(turn=-90, d=lift), back=dict(turn=-90, d=lift, x=bx)), **SHUT, **wings(wl, wr), **feathers(fl, fr)}

MOVES = {
    "Attack": dict(length=46, what="crouches on its foot, hops in and pecks, hops back", poses=[
        (0, REST),
        (3, {"upper": dict(sy=0.94), **wings(-8), **crest(-8)}),
        (6, {"upper": dict(sy=0.87, d=1), **wings(-18), **crest(-18)}),
        (13, {"upper": dict(sy=0.83, d=1), **wings(-24), **crest(-25)}),
        (16, {"all": dict(f=4, d=-5), "upper": dict(sy=1.06), **wings(35), **crest(-30)}),
        (19, {"all": dict(f=11, d=-5), "upper": dict(turn=14), **wings(60), **crest(-35)}),
        (22, {"all": dict(f=12, d=-1), "upper": dict(f=3, d=2, sy=0.95), **wings(35), **crest(15)}),
        (26, {"all": dict(f=11), "upper": dict(sy=0.9), **wings(-10), **crest(22)}),
        (31, {"all": dict(f=5, d=-4), **wings(30), **crest(-10)}),
        (36, {"upper": dict(sy=0.93), **wings(-8), **crest(6)}),
        (41, REST)]),
    "Hit": dict(length=28, what="is knocked back, eyes shut, wings thrown up", poses=[
        (0, REST),
        (2, {"all": dict(f=-5), "upper": dict(sy=0.93), **SHUT, **wings(45), **crest(25)}),
        (5, {"all": dict(f=-9, d=-3), "upper": dict(turn=-14), **SHUT, **wings(70), **crest(40)}),
        (8, {"all": dict(f=-10), "upper": dict(sy=0.88, d=1), **SHUT, **wings(40), **crest(10)}),
        (12, {"all": dict(f=-8), "upper": dict(sy=0.96), **SHUT, **wings(12), **crest(-14)}),
        (16, {"all": dict(f=-7), "upper": dict(sy=0.91), **SHUT, **wings(25), **crest(6)}),
        (20, {"all": dict(f=-3), **wings(8)}),
        (24, REST)]),
    "Faint": dict(length=58, what="droops, wobbles on its foot, topples onto its side and lies still", poses=[
        (0, REST),
        (5, {"upper": dict(sy=0.96), **SHUT, **wings(-12), **crest(0, 15)}),
        (11, {"upper": dict(sy=0.9, d=1), **SHUT, **wings(-22), **crest(0, 30)}),
        (17, {"all": dict(turn=8), "upper": dict(sy=0.92), **SHUT, **wings(10), **crest(-15, 30)}),
        (21, {"all": dict(turn=-14), **SHUT, **wings(30), **crest(20, 30)}),
        (25, {"all": dict(turn=-42, d=-4), **SHUT, **wings(45), **crest(30, 30)}),
        (28, {"all": dict(turn=-70, d=-9), **SHUT, **wings(55), **crest(35, 30)}),
        (31, down(-13, -40, 60, 30, 20)),
        (34, down(-16, -65, 30, 0, -10)),
        (38, down(-13, bx=3))]),
}
