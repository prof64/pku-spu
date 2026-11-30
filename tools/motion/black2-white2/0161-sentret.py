SPRITE = "black2-white2/0161-sentret.spu"
# Sentret: a small scout that stands upright on its springy tail. It attacks by coiling the tail and
# springing at the foe, is knocked back on its perch when struck, and topples off it onto its side.
BODY_F = ["head01", "l-arm01", "r-arm01", "l-leg01", "r-leg01", "l-ear01", "r-ear01"]
GROUPS = {
    # the tail it stands on: squashes and stretches, and goes limp, about where the body sits on it
    "tail": dict(front=["tail01"], back=["tail01"], pivot=dict(front=(8, -24), back=(-9, -24))),
    # the whole animal on top of the tail (head and body are one drawing): slides, never turns
    "body": dict(front=BODY_F, back=BODY_F, pivot=dict(front=(8, -24), back=(-9, -24))),
    "ear-l": dict(front=["l-ear01"], back=["l-ear01"], pivot=dict(front=(10, -49), back=(-7, -49)), parent="body"),
    "ear-r": dict(front=["r-ear01"], back=["r-ear01"], pivot=dict(front=(5, -50), back=(-3, -50)), parent="body"),
    "arm-l": dict(front=["l-arm01"], back=["l-arm01"], pivot=dict(front=(11, -39), back=(-10, -40)), parent="body"),
    "arm-r": dict(front=["r-arm01"], back=["r-arm01"], pivot=dict(front=(-3, -40), back=(0, -39)), parent="body"),
}
SWAPS = {"eyes": dict(front=("head01-overlay", {"open": "head01-eyes-open", "closed": "head01-eyes-closed"}))}

def ears(a): return {"ear-l": dict(turn=a), "ear-r": dict(turn=a)}
def arms(a): return {"arm-l": dict(turn=a), "arm-r": dict(turn=a)}
# the tail is about 24 pixels tall under the body: squashing it to s drops the body by 24 * (1 - s)
def perch(s, f=0):
    k = round(24 * (1 - s)); return {"tail": dict(sy=s, d=k), "body": dict(d=k, f=f)}
REST = {}
SHUT = {"eyes": "closed"}
# toppling: the whole animal turns away from the foe about the tail's foot; x and y keep it in the frame and on the floor
def fall(a, x, lift, tail=0, ear=-40, arm=-30):
    return {"all": dict(front=dict(rot=a, x=-x, y=-lift), back=dict(rot=-a, x=x, y=-lift)),
            "tail": dict(turn=tail), **SHUT, **ears(ear), **arms(arm)}

MOVES = {
    "Attack": dict(length=48, what="coils its tail, springs at the foe body first, bounces back", poses=[
        (0, REST), (3, {**perch(0.92), **ears(-10)}),
        (6, {**perch(0.80, f=-2), **ears(-25), **arms(-20)}),
        (13, {**perch(0.74, f=-3), **ears(-30), **arms(-25)}),
        (17, {"all": dict(f=4, d=-5), **perch(1.12, f=2), **ears(15), **arms(20)}),
        (20, {"all": dict(f=11, d=-8), **perch(1.10, f=3), **ears(25), **arms(40)}),
        (25, {"all": dict(f=11), **perch(0.86, f=2), **ears(8), **arms(25)}),
        (30, {"all": dict(f=5, d=-4), **perch(1.04), **ears(-10)}),
        (35, {**perch(0.92), **ears(-6)}), (40, REST)]),
    "Hit": dict(length=28, what="knocked back on its tail, eyes shut, arms thrown up", poses=[
        (0, REST), (2, {"all": dict(f=-4), **perch(0.90, f=-2), **SHUT, **ears(-30), **arms(-25)}),
        (5, {"all": dict(f=-6), **perch(0.84, f=-3), **SHUT, **ears(-40), **arms(-35)}),
        (9, {"all": dict(f=-4), **perch(0.94, f=-2), **SHUT, **ears(-25), **arms(-20)}),
        (13, {"all": dict(f=-5), **perch(0.90, f=-2), **SHUT, **ears(-30), **arms(-25)}),
        (18, {"all": dict(f=-2), **perch(0.96, f=-1), **ears(-12)}), (23, REST)]),
    "Faint": dict(length=58, what="wobbles on its tail, the tail gives way, topples onto its side and lies still", poses=[
        (0, REST), (5, {**perch(0.96, f=-2), **SHUT, **ears(-15)}),
        (11, {**perch(0.92, f=2), **SHUT, **ears(-25)}),
        (17, {**perch(0.82, f=-3), **SHUT, **ears(-35), **arms(-15)}),
        (23, fall(35, 6, 3, 8, -40, -20)), (27, fall(70, 16, 10, 18)),
        (31, fall(90, 22, 16, 28)), (35, fall(90, 22, 19, 22, -35, -25)), (39, fall(90, 22, 16, 30))]),
}
