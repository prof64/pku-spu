SPRITE = "black2-white2/0183-marill.spu"
# Marill: a round water mouse with a float on a zigzag tail. It attacks with a hop and a belly slam,
# flinches back with its eyes shut, and topples forward onto its side, its float dropping to the floor.
# In both views its right side faces the foe, so "near" is the right ear and the right arm.
GROUPS = {
    # everything above the feet: squashes about the bottom of the body
    "body": dict(front=["head02", "r-ear02", "l-ear02", "r-arm02", "l-arm02"],
                 back=["head02", "r-ear02", "l-ear02", "r-arm02", "l-arm02"],
                 pivot=dict(front=(1, -4), back=(0, -4))),
    "ear-near": dict(front=["r-ear02"], back=["r-ear02"], pivot=dict(front=(-5, -25), back=(6, -24)), parent="body"),
    "ear-far": dict(front=["l-ear02"], back=["l-ear02"], pivot=dict(front=(5, -24), back=(-5, -24)), parent="body"),
    "arm-near": dict(front=["r-arm02"], back=["r-arm02"], pivot=dict(front=(-7, -17), back=(10, -17)), parent="body"),
    "arm-far": dict(front=["l-arm02"], back=["l-arm02"], pivot=dict(front=(8, -17), back=(-9, -17)), parent="body"),
    # the zigzag tail and its float swing about the tail's root; kept out of the body's squash, which
    # would break the thin zigzag
    "tail": dict(front=["tail02", "parts02"], back=["tail02", "parts02"], pivot=dict(front=(7, -7), back=(-1, -6))),
}
SWAPS = {"eyes": dict(front=("head02-overlay", {"open": "head02-eyes-open", "closed": "head02-eyes-closed"}))}

def ears(a, b=None): return {"ear-near": dict(turn=a), "ear-far": dict(turn=a if b is None else b)}
# arms: (near, far); for the near arm a negative turn raises it, for the far arm a positive one does
def arms(a, b): return {"arm-near": dict(turn=a), "arm-far": dict(turn=b)}
def tail(a, back=None): return {"tail": dict(turn=a) if back is None else dict(front=dict(turn=a), back=dict(turn=back))}
SHUT = {"eyes": "closed"}
REST = {}
# lying on its side, fallen toward the foe: turned a quarter and lifted so its flank rests on the floor
def down(lift=0, ear=-15, near=-70, far=-20):
    return {"all": dict(front=dict(turn=90, d=-12 + lift), back=dict(turn=90, d=-13 + lift)), **SHUT,
            **ears(ear), **arms(near, far), **tail(-160, -150)}

MOVES = {
    "Attack": dict(length=48, what="crouches, hops at the foe and lands on it in a belly slam, hops back", poses=[
        (0, REST),
        (2, {"body": dict(sy=0.94, sx=1.03), **ears(-10), **arms(-10, 10)}),
        (5, {"all": dict(f=-2), "body": dict(sy=0.87, sx=1.06), **ears(-25), **arms(-25, 20), **tail(8)}),
        (9, {"all": dict(f=-3), "body": dict(sy=0.82, sx=1.09), **SHUT, **ears(-32), **arms(-30, 25), **tail(12)}),
        (12, {"all": dict(f=5, d=-8), "body": dict(sy=1.1, sx=0.93), **ears(-20), **arms(-15, 35), **tail(-10)}),
        (15, {"all": dict(f=10, d=-10), "body": dict(sy=1.05, sx=0.96), **ears(-12), **arms(-15, 40), **tail(-12)}),
        (18, {"all": dict(f=13), "body": dict(sy=0.82, sx=1.14), **ears(25), **arms(-5, 20), **tail(18)}),
        (21, {"all": dict(f=13), "body": dict(sy=0.92, sx=1.06), **ears(14), **arms(0, 10), **tail(10)}),
        (25, {"all": dict(f=12), **ears(2), **tail(2)}),
        (31, {"all": dict(f=6, d=-5), "body": dict(sy=1.04, sx=0.97), **ears(10), **arms(-10, 10), **tail(-10)}),
        (35, {"body": dict(sy=0.9, sx=1.05), **ears(-8), **tail(6)}),
        (40, REST)]),
    "Hit": dict(length=28, what="is knocked back off its feet with its eyes shut, lands and recovers", poses=[
        (0, REST),
        (2, {"all": dict(f=-6, d=-2), "body": dict(sx=0.9, sy=1.05, turn=-10), **SHUT, **ears(-35), **arms(-35, 35), **tail(10)}),
        (5, {"all": dict(f=-8), "body": dict(sx=1.07, sy=0.9), **SHUT, **ears(-42), **arms(-40, 40), **tail(14)}),
        (9, {"all": dict(f=-7), "body": dict(sx=1.02, sy=0.97), **SHUT, **ears(-25), **arms(-15, 15), **tail(6)}),
        (13, {"all": dict(f=-7), "body": dict(sx=1.0, sy=0.99), **SHUT, **ears(-32), **arms(-20, 20), **tail(10)}),
        (17, {"all": dict(f=-3), **ears(-12), **arms(-6, 6), **tail(2)}),
        (21, {"all": dict(f=-1), **ears(-4)}),
        (24, REST)]),
    "Faint": dict(length=56, what="sways with its eyes shut, then topples forward onto its side, its float dropping to the floor", poses=[
        (0, REST),
        (5, {"body": dict(sy=0.96), **SHUT, **ears(-15), **arms(20, -20)}),
        (10, {"all": dict(f=-2), **SHUT, **ears(-25), **arms(30, -30), **tail(8)}),
        (14, {"all": dict(f=2), **SHUT, **ears(5), **arms(30, -30), **tail(-8)}),
        (18, {"body": dict(sy=0.9, sx=1.05), **SHUT, **ears(-10), **arms(35, -35)}),
        (22, {"all": dict(turn=30, d=-5), **SHUT, **ears(-20), **arms(10, -40), **tail(-40)}),
        (25, {"all": dict(turn=60, d=-10), **SHUT, **ears(-25), **arms(-30, -30), **tail(-100, -95)}),
        (28, down()),
        (31, down(-2, ear=-5, near=-60, far=-10)),
        (34, down())]),
}
