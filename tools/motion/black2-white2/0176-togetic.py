SPRITE = "black2-white2/0176-togetic.spu"
# Togetic: a small winged fairy that hovers. It rises and swoops into the foe, is jolted back when struck,
# and drops out of the air onto its back.
PIVOT = dict(front=(-2, -17), back=(2, -16))          # the middle of its body: it topples about it
GROUPS = {
    "head": dict(front=["head-b"], back=["atama-b"], pivot=dict(front=(-3, -30), back=(4, -27))),
    "wing-a": dict(front=["wing-l-b"], back=["wing-l-b"], pivot=dict(front=(0, -26), back=(-1, -23))),
    "wing-b": dict(front=["wing-r-b"], back=["wing-r-b"], pivot=dict(front=(0, -26), back=(-1, -23))),
    "arms": dict(front=["hand-l-b", "hand-r-b"], back=["hand-b"], pivot=dict(front=(-4, -20), back=(5, -20))),
    "legs": dict(front=["foot-l-b", "foot-r-b"], back=["foot-r-b", "foot-l1-b", "foot-l2-b"],
                 pivot=dict(front=(-2, -10), back=(-1, -11))),
}
SWAPS = {"eyes": dict(front=("head-b-overlay", {"open": "head-b-eyes-open", "closed": "head-b-eyes-closed"}))}

def wings(a, b=None): return {"wing-a": dict(turn=a), "wing-b": dict(turn=a if b is None else b)}
def legs(a): return {"legs": dict(turn=a)}
REST = {}
SHUT = {"eyes": "closed"}
def down(d, f=0, leg=30): return {"all": dict(turn=-90, d=d, f=f), **SHUT, **wings(55, 10), **legs(leg)}

MOVES = {
    "Attack": dict(length=52, what="rises with its wings raised, swoops down into the foe, flutters back", poses=[
        (0, REST), (3, {"all": dict(f=-2, d=-2), **wings(10), **legs(-8)}),
        (7, {"all": dict(f=-4, d=-6), **wings(25), **legs(-15)}),
        (11, {"all": dict(f=-5, d=-9), **wings(35), **legs(-20)}),
        (15, {"all": dict(f=-5, d=-8), **wings(15), **legs(-20)}),
        (18, {"all": dict(f=3, d=-5), **wings(-25), **legs(25), "head": dict(f=1)}),
        (21, {"all": dict(f=12, d=-2), **wings(-35), **legs(35), "head": dict(f=2)}),
        (26, {"all": dict(f=10, d=-2), **wings(-10), **legs(15)}),
        (30, {"all": dict(f=7, d=-5), **wings(20), **legs(-5)}),
        (35, {"all": dict(f=3, d=-3), **wings(-5), **legs(-8)}),
        (40, {"all": dict(f=1, d=-1), **wings(10)}), (44, REST)]),
    "Hit": dict(length=30, what="jolted back with its eyes shut and wings flung up, drifts back", poses=[
        (0, REST), (2, {"all": dict(f=-5, d=-1), "head": dict(f=2), **SHUT, **wings(25), **legs(-25)}),
        (5, {"all": dict(f=-8, d=-2), "head": dict(f=-1), **SHUT, **wings(35), **legs(-30)}),
        (9, {"all": dict(f=-7), "head": dict(f=-1), **SHUT, **wings(15), **legs(-15)}),
        (13, {"all": dict(f=-6, d=1), **SHUT, **wings(25), **legs(-8)}),
        (18, {"all": dict(f=-3), **SHUT, **wings(5)}),
        (22, {"all": dict(f=-1), **wings(10)}), (26, REST)]),
    "Faint": dict(length=60, what="flutters weakly, its wings droop, it topples onto its back and lies still", poses=[
        (0, REST), (5, {"all": dict(d=-3), **SHUT, **wings(20)}),
        (10, {"all": dict(d=-1), "head": dict(d=1), **SHUT, **wings(-15)}),
        (15, {"all": dict(d=-4), **SHUT, **wings(15)}),
        (20, {"all": dict(d=1), "head": dict(d=2), **SHUT, **wings(-35), **legs(-10)}),
        (24, {"all": dict(turn=-30, d=3), **SHUT, **wings(-10, -20)}),
        (27, {"all": dict(turn=-60, d=6), **SHUT, **wings(25, 0)}),
        (30, down(8, 0, 0)), (34, down(6, 0, 15)), (38, down(8)), (44, down(8, 0, 38))]),
}
