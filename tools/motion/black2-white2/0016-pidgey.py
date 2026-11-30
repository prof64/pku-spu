SPRITE = "black2-white2/0016-pidgey.spu"
# Pidgey: a small ground bird. It darts in and pecks, flinches back with a wing thrown up, and keels over onto its back.
GROUPS = {
    # everything above the feet squashes and leans as one, about the feet
    "upper": dict(front=["hane", "atama1", "mune", "o", "karada"], back=["hane2", "atama1", "o", "karada", "mune", "hane1"],
                  pivot=dict(front=(5, -8), back=(2, -8))),
    "head": dict(front=["atama1"], back=["atama1"], pivot=dict(front=(2, -24), back=(9, -22)), parent="upper"),
    "wing": dict(front=["hane"], back=["hane2"], pivot=dict(front=(9, -26), back=(9, -22)), parent="upper"),
    "wing-far": dict(front=[], back=["hane1"], pivot=dict(front=(0, 0), back=(1, -24)), parent="upper"),
    "tail": dict(front=["o"], back=["o"], pivot=dict(front=(15, -17), back=(-7, -11)), parent="upper"),
}
SWAPS = {"eyes": dict(front=("atama1-overlay", {"open": "atama1-eyes-open", "closed": "atama1-eyes-closed"}),
                      back=("atama1-overlay", {"open": "atama1-eyes-open", "closed": "atama1-eyes-closed"}))}

def wings(a): return {"wing": dict(turn=a), "wing-far": dict(turn=a * 0.7)}
REST = {}
SHUT = {"eyes": "closed"}
def down(lift=0, wing=0, tail=-90):
    return {"all": dict(front=dict(turn=-90, d=-18 + lift, x=-6), back=dict(turn=-90, d=-10 + lift, x=8)), **SHUT, **wings(wing), "tail": dict(turn=tail)}

MOVES = {
    "Attack": dict(length=46, what="crouches back, darts forward and pecks, hops back", poses=[
        (0, REST), (3, {"all": dict(f=-1), "upper": dict(sy=0.94), "head": dict(f=-1), **wings(8)}),
        (6, {"all": dict(f=-3), "upper": dict(sy=0.87), "head": dict(f=-2, d=1), **wings(20), "tail": dict(turn=-10)}),
        (12, {"all": dict(f=-3), "upper": dict(sy=0.83), "head": dict(f=-2, d=1), **wings(32), "tail": dict(turn=-14)}),
        (16, {"all": dict(f=4, d=-3), "upper": dict(sy=1.05), "head": dict(f=1), **wings(55), "tail": dict(turn=18)}),
        (19, {"all": dict(f=10, d=-3), "upper": dict(sy=1.04), "head": dict(f=3), **wings(70), "tail": dict(turn=28)}),
        (22, {"all": dict(f=12), "upper": dict(sy=0.92), "head": dict(f=4, d=3), **wings(40), "tail": dict(turn=34)}),
        (27, {"all": dict(f=12), "upper": dict(sy=0.95), "head": dict(f=2, d=1), **wings(18), "tail": dict(turn=15)}),
        (31, {"all": dict(f=6, d=-3), **wings(40), "tail": dict(turn=-8)}),
        (35, {"all": dict(f=1), "upper": dict(sy=0.93), **wings(15)}), (39, REST)]),
    "Hit": dict(length=26, what="knocked back, eyes shut, wing thrown up", poses=[
        (0, REST), (2, {"all": dict(f=-5), "upper": dict(sy=0.94, turn=-8), "head": dict(f=-2, d=-1), **SHUT, **wings(40), "tail": dict(turn=20)}),
        (5, {"all": dict(f=-8), "upper": dict(sy=0.91, turn=-12), "head": dict(f=-3, d=-1), **SHUT, **wings(60), "tail": dict(turn=30)}),
        (8, {"all": dict(f=-5), "upper": dict(sy=0.96), "head": dict(f=-2), **SHUT, **wings(30), "tail": dict(turn=12)}),
        (12, {"all": dict(f=-6), "upper": dict(sy=0.93), "head": dict(f=-2, d=-1), **SHUT, **wings(40), "tail": dict(turn=20)}),
        (16, {"all": dict(f=-2), "head": dict(f=-1), **wings(12)}), (21, REST)]),
    "Faint": dict(length=56, what="sways, keels over backward and lies on its back, feet up", poses=[
        (0, REST), (5, {"upper": dict(sy=0.96), "head": dict(f=-1, d=1), **SHUT, **wings(10)}),
        (11, {"all": dict(f=2), "upper": dict(sy=0.94), "head": dict(f=2, d=2), **SHUT, **wings(18)}),
        (17, {"all": dict(f=-1), "upper": dict(sy=0.92), "head": dict(f=-2, d=2), **SHUT, **wings(30)}),
        (23, {"all": dict(front=dict(turn=-35, d=-4, x=-2), back=dict(turn=-35, d=-2, x=3)), **SHUT, **wings(45)}),
        (27, {"all": dict(front=dict(turn=-70, d=-17, x=-4), back=dict(turn=-70, d=-11, x=6)), **SHUT, **wings(50), "tail": dict(turn=-30)}),
        (31, down(0, -25, -70)), (35, down(-2, -12)), (39, down(0, 0))]),
}
