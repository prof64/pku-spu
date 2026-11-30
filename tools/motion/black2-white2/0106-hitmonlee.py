SPRITE = "black2-white2/0106-hitmonlee.spu"
# Hitmonlee: stands on one leg with the other cocked high. It attacks with a jump kick, is knocked back
# on its standing leg when struck, and faints by dropping the raised leg and toppling onto its side.
GROUPS = {
    # everything above the standing leg
    "upper": dict(front=["atama", "te01", "te02", "momo", "asi02", "asi04", "asi03"],
                  back=["body", "r-arm1", "r-arm2", "r-hand", "l-arm", "l-hand", "r-momo", "r-foot3", "r-foot2", "r-foot1"],
                  pivot=dict(front=(1, -20), back=(-2, -20))),
    # the raised (right) leg, about the hip (the back's r-foot3 is a piece hidden behind the body: it stays there)
    "kick": dict(front=["momo", "asi02", "asi04", "asi03"], back=["r-momo", "r-foot2", "r-foot1"],
                 pivot=dict(front=(-5, -33), back=(3, -33)), parent="upper"),
    "foot": dict(front=["asi03"], back=["r-foot1"], pivot=dict(front=(-14, -44), back=(11, -42)), parent="kick"),
    # its right arm (the far one in front, the near one in back) and its left arm
    "armR": dict(front=["te02"], back=["r-arm1", "r-arm2", "r-hand"], pivot=dict(front=(-3, -43), back=(1, -44)), parent="upper"),
    "armL": dict(front=["te01"], back=["l-arm", "l-hand"], pivot=dict(front=(8, -35), back=(-18, -40)), parent="upper"),
    # the standing (left) leg, about its hip: only the fall moves it
    "stand": dict(front=["asi01", "asi011"], back=["l-momo", "l-foot2", "l-foot"], pivot=dict(front=(1, -20), back=(-3, -22))),
}
SWAPS = {"eyes": dict(front=("atama-overlay", {"open": "atama-eyes-open", "closed": "atama-eyes-closed"}))}

REST = {}
SHUT = {"eyes": "closed"}
def arms(a, b=None): return {"armR": dict(turn=a), "armL": dict(turn=a if b is None else b)}
def leg(front, back=None): return {"kick": dict(front=dict(turn=front), back=dict(turn=front if back is None else back))}
# lying on its side: the whole body a quarter turn away from the foe, slid so it stays in the frame
def down(lift_f, lift_b, k=180): return {"all": dict(front=dict(turn=-90, x=-24, d=lift_f), back=dict(turn=-90, x=22, d=lift_b)),
                                         **SHUT, **leg(k), **arms(90), "stand": dict(turn=45)}

MOVES = {
    "Attack": dict(length=50, what="coils, then springs forward with a jump kick", poses=[
        (0, REST),
        (3, {"upper": dict(sy=0.95), **leg(-12), **arms(-8)}),
        (6, {"all": dict(f=-2), "upper": dict(sy=0.89, f=-1), **leg(-28), **arms(-18)}),
        (13, {"all": dict(f=-3), "upper": dict(sy=0.86, f=-2), **leg(-34), **arms(-24)}),
        (17, {"all": dict(f=4, d=-4), "upper": dict(sy=1.04), **leg(35, 12), **arms(10)}),
        (19, {"all": dict(f=11, d=-7), "upper": dict(sy=1.05, f=1), **leg(90, 34), **arms(22)}),
        (22, {"all": dict(f=13, d=-6), "upper": dict(sy=1.03, f=1), **leg(90, 34), "kick": dict(front=dict(turn=90, f=2), back=dict(turn=34, f=2)), **arms(26)}),
        (28, {"all": dict(f=11, d=-2), "upper": dict(sy=0.95), **leg(55, 20), **arms(12)}),
        (32, {"all": dict(f=6), "upper": dict(sy=0.9), **leg(20, 8), **arms(-6)}),
        (37, {"all": dict(f=2, d=-2), **leg(-8), **arms(-10)}),
        (41, {"upper": dict(sy=0.95), **leg(-4)}),
        (45, REST)]),
    "Hit": dict(length=30, what="knocked back on its standing leg, eyes shut, leg and arms thrown up", poses=[
        (0, REST),
        (2, {"all": dict(f=-4), "upper": dict(f=-2, sy=0.95), **SHUT, **leg(-16), **arms(-22)}),
        (5, {"all": dict(f=-7), "upper": dict(f=-3, sy=0.9), **SHUT, **leg(-28), **arms(-36)}),
        (9, {"all": dict(f=-6), "upper": dict(f=-2, sy=0.94), **SHUT, **leg(-20), **arms(-26)}),
        (13, {"all": dict(f=-7), "upper": dict(f=-3, sy=0.92), **SHUT, **leg(-25), **arms(-32)}),
        (18, {"all": dict(f=-4), "upper": dict(f=-1), **SHUT, **leg(-10), **arms(-14)}),
        (22, {"all": dict(f=-1), "upper": dict(sy=0.97), **leg(-4)}),
        (26, REST)]),
    "Faint": dict(length=60, what="sways, its raised leg drops, and it topples onto its side and lies still", poses=[
        (0, REST),
        (5, {"upper": dict(f=-2), **SHUT, **leg(-10), **arms(-12)}),
        (11, {"upper": dict(f=2, sy=0.97), **SHUT, **leg(25), **arms(10)}),
        (17, {"upper": dict(f=-3, sy=0.93), **SHUT, **leg(55), **arms(-15, 15)}),
        (23, {"all": dict(front=dict(turn=-35, x=-8, d=-2), back=dict(turn=-35, x=8, d=-2)), **SHUT, **leg(90), **arms(30), "stand": dict(turn=10)}),
        (27, {"all": dict(front=dict(turn=-70, x=-18, d=-10), back=dict(turn=-70, x=17, d=-12)), **SHUT, **leg(140), **arms(65), "stand": dict(turn=30)}),
        (31, down(-20, -30)), (35, down(-23, -33)), (39, down(-20, -30))]),
}
