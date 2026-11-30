SPRITE = "black2-white2/0021-spearow.spu"
# Spearow: a small, angry ground bird. It rears back and jabs its beak in with a hop, is knocked back with its
# wings thrown up, and keels over backward to lie on its back with its feet in the air.
GROUPS = {
    # everything above the feet squashes and leans as one, about the hips
    "upper": dict(front=["hane2", "atama", "karada", "hane1"], back=["r-wings01", "body01", "head01", "l-wings01"],
                  pivot=dict(front=(3, -9), back=(2, -7))),
    "head": dict(front=["atama"], back=["head01"], pivot=dict(front=(1, -23), back=(6, -22)), parent="upper"),
    "wing": dict(front=["hane2"], back=["r-wings01"], pivot=dict(front=(7, -17), back=(9, -16)), parent="upper"),
    "wing-far": dict(front=["hane1"], back=["l-wings01"], pivot=dict(front=(-6, -14), back=(-1, -19)), parent="upper"),
}
SWAPS = {"eyes": dict(front=("atama-overlay", {"open": "atama-eyes-open", "closed": "atama-eyes-closed"}))}

def wings(a): return {"wing": dict(turn=a), "wing-far": dict(turn=a * 0.35)}
REST = {}
SHUT = {"eyes": "closed"}
def down(lift=0, wing=0, head=0):
    return {"all": dict(front=dict(turn=-90, d=-19 + lift, x=-8), back=dict(turn=-90, d=-13 + lift, x=10)), "head": dict(f=-head), **SHUT, **wings(wing)}

MOVES = {
    # the wings open backward (negative turns): turned forward they would cover the face
    "Attack": dict(length=46, what="rears back, hops in and jabs with its beak, hops back", poses=[
        (0, REST), (3, {"all": dict(f=-1), "upper": dict(sy=0.94), "head": dict(f=-1, d=-1), **wings(6)}),
        (6, {"all": dict(f=-3), "upper": dict(sy=0.88), "head": dict(f=-3, d=-2), **wings(12)}),
        (12, {"all": dict(f=-3), "upper": dict(sy=0.85), "head": dict(f=-4, d=-2), **wings(16)}),
        (16, {"all": dict(f=4, d=-3), "upper": dict(sy=1.05), "head": dict(f=1), **wings(-20)}),
        (19, {"all": dict(f=10, d=-3), "upper": dict(sy=1.04), "head": dict(f=4, d=1), **wings(-40)}),
        (22, {"all": dict(f=12), "upper": dict(sy=0.92), "head": dict(f=6, d=3), **wings(-30)}),
        (27, {"all": dict(f=12), "upper": dict(sy=0.95), "head": dict(f=3, d=1), **wings(-12)}),
        (31, {"all": dict(f=6, d=-3), **wings(-25)}),
        (35, {"all": dict(f=1), "upper": dict(sy=0.93), **wings(-8)}), (39, REST)]),
    "Hit": dict(length=26, what="knocked back, eyes shut, wings thrown open", poses=[
        (0, REST), (2, {"all": dict(f=-5), "upper": dict(sy=0.94, turn=-8), "head": dict(f=-2, d=-1), **SHUT, **wings(-30)}),
        (5, {"all": dict(f=-8), "upper": dict(sy=0.91, turn=-12), "head": dict(f=-3, d=-1), **SHUT, **wings(-45)}),
        (8, {"all": dict(f=-5), "upper": dict(sy=0.96), "head": dict(f=-2), **SHUT, **wings(-20)}),
        (12, {"all": dict(f=-6), "upper": dict(sy=0.93), "head": dict(f=-2, d=-1), **SHUT, **wings(-30)}),
        (16, {"all": dict(f=-2), "head": dict(f=-1), **wings(-10)}), (21, REST)]),
    "Faint": dict(length=56, what="sways, keels over backward and lies on its back, feet up", poses=[
        (0, REST), (5, {"upper": dict(sy=0.96), "head": dict(f=-1, d=1), **SHUT, **wings(-8)}),
        (11, {"all": dict(f=2), "upper": dict(sy=0.94), "head": dict(f=2, d=2), **SHUT, **wings(-15)}),
        (17, {"all": dict(f=-1), "upper": dict(sy=0.92), "head": dict(f=-2, d=2), **SHUT, **wings(-25)}),
        (23, {"all": dict(front=dict(turn=-35, d=-4, x=-2), back=dict(turn=-35, d=-3, x=3)), **SHUT, **wings(-35)}),
        (27, {"all": dict(front=dict(turn=-70, d=-16, x=-5), back=dict(turn=-70, d=-12, x=7)), **SHUT, **wings(-10)}),
        (31, down(0, 45, 1)), (35, down(-3, 55, 0)), (39, down(0, 35, 2)), (45, down(0, 25, 3))]),
}
