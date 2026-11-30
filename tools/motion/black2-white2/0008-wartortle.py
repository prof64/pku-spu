SPRITE = "black2-white2/0008-wartortle.spu"
# Wartortle: a turtle with feathery ears and a big furled tail. It winds an arm back and lunges with a claw
# swipe, is knocked back with ears and tail flung forward, and pitches onto its face with the tail left standing.
GROUPS = {
    "upper": dict(front=["te1", "mimi2", "atama", "mimi", "karada", "te2", "o2", "o"],
                  back=["tail02", "tail01", "body01", "l-arm01", "r-arm01", "r-ear01", "head01", "l-ear01", "body02"],
                  pivot=dict(front=(5, -8), back=(0, -8))),
    "head": dict(front=["atama", "mimi", "mimi2"], back=["head01", "r-ear01", "l-ear01"],
                 pivot=dict(front=(1, -30), back=(4, -33)), parent="upper"),
    "ear-a": dict(front=["mimi"], back=["r-ear01"], pivot=dict(front=(-8, -40), back=(13, -43)), parent="head"),
    "ear-b": dict(front=["mimi2"], back=["l-ear01"], pivot=dict(front=(9, -40), back=(-3, -43)), parent="head"),
    # the arm held out at the foe, and the other one
    "claw": dict(front=["te2"], back=["r-arm01"], pivot=dict(front=(-6, -25), back=(11, -28)), parent="upper"),
    "arm": dict(front=["te1"], back=["l-arm01"], pivot=dict(front=(10, -28), back=(-2, -27)), parent="upper"),
    "tail": dict(front=["o", "o2"], back=["tail01", "tail02"], pivot=dict(front=(8, -10), back=(-4, -8)), parent="upper"),
}
SWAPS = {"eyes": dict(front=("atama-overlay", {"open": "atama-eyes-open", "closed": "atama-eyes-closed"}),
                      back=("head01-overlay", {"open": "head01-eyes-open", "closed": "head01-eyes-closed"}))}

def ears(a): return {"ear-a": dict(turn=a), "ear-b": dict(turn=a)}
REST = {}
SHUT = {"eyes": "closed"}
WIND = {"all": dict(f=-3), "upper": dict(sy=0.92), "head": dict(f=-1), **ears(12), "claw": dict(turn=-55), "arm": dict(turn=15), "tail": dict(turn=8)}
# face down: the whole body a quarter turn toward the foe, lifted so the belly rests on the floor; the tail stays upright
def down(lift, ear=-30, bump=0):
    return {"all": dict(front=dict(turn=90, x=22, y=lift[0] + bump), back=dict(turn=90, x=-22, y=lift[1] + bump)), **SHUT,
            "ear-a": dict(turn=ear - 25), "ear-b": dict(turn=ear), "tail": dict(turn=-90), "claw": dict(turn=-80), "arm": dict(turn=-40)}
LIFT = (-9, -17)

MOVES = {
    "Attack": dict(length=48, what="winds an arm back, lunges and swipes its claws down", poses=[
        (0, REST), (3, {"all": dict(f=-1), "upper": dict(sy=0.96), "claw": dict(turn=-25)}), (6, WIND),
        (13, {**WIND, "all": dict(f=-4), "upper": dict(sy=0.89), "claw": dict(turn=-70)}),
        (17, {"all": dict(f=5, d=-2), "upper": dict(sy=1.03), "head": dict(f=2), **ears(-15), "claw": dict(turn=-30), "tail": dict(turn=-10)}),
        (20, {"all": dict(f=11, d=-2), "head": dict(f=3), **ears(-28), "claw": dict(turn=35), "arm": dict(turn=-20), "tail": dict(turn=-16)}),
        (23, {"all": dict(f=12), "upper": dict(sy=0.94), "head": dict(f=3, d=1), **ears(-18), "claw": dict(turn=60), "arm": dict(turn=-25), "tail": dict(turn=-10)}),
        (29, {"all": dict(f=11), "upper": dict(sy=0.96), "head": dict(f=2), **ears(-6), "claw": dict(turn=45), "arm": dict(turn=-15)}),
        (33, {"all": dict(f=5, d=-2), "claw": dict(turn=15), **ears(8)}),
        (37, {"upper": dict(sy=0.95), **ears(5)}), (41, REST)]),
    "Hit": dict(length=30, what="knocked back, ears and tail flung forward, eyes shut", poses=[
        (0, REST),
        (2, {"all": dict(f=-5, d=-2), "upper": dict(sy=0.95), "head": dict(f=-2), **SHUT, **ears(20), "claw": dict(turn=-30), "arm": dict(turn=20), "tail": dict(turn=10)}),
        (5, {"all": dict(f=-9, d=-1), "upper": dict(sy=0.9), "head": dict(f=-3, d=1), **SHUT, **ears(32), "claw": dict(turn=-50), "arm": dict(turn=30), "tail": dict(turn=16)}),
        (9, {"all": dict(f=-7), "upper": dict(sy=0.95), "head": dict(f=-2), **SHUT, **ears(18), "claw": dict(turn=-35), "arm": dict(turn=20), "tail": dict(turn=8)}),
        (13, {"all": dict(f=-8), "upper": dict(sy=0.93), "head": dict(f=-3), **SHUT, **ears(24), "claw": dict(turn=-42), "arm": dict(turn=24), "tail": dict(turn=12)}),
        (19, {"all": dict(f=-3), "head": dict(f=-1), **ears(8), "claw": dict(turn=-15)}), (24, REST)]),
    "Faint": dict(length=60, what="staggers, pitches forward onto its face and lies still, tail standing", poses=[
        (0, REST), (5, {"upper": dict(sy=0.96), "head": dict(f=-2, d=1), **SHUT, **ears(-10), "claw": dict(turn=20)}),
        (11, {"upper": dict(sy=0.97), "head": dict(f=2, d=2), **SHUT, **ears(-18), "claw": dict(turn=35), "arm": dict(turn=-15)}),
        (17, {"upper": dict(sy=0.9), "head": dict(f=3, d=3), **SHUT, **ears(-28), "claw": dict(turn=50), "arm": dict(turn=-25)}),
        (23, {"all": dict(front=dict(turn=30, x=4, y=-2), back=dict(turn=30, x=-4, y=-4)), **SHUT, **ears(-25), "tail": dict(turn=-30), "claw": dict(turn=20)}),
        (26, {"all": dict(front=dict(turn=60, x=12, y=-6), back=dict(turn=60, x=-12, y=-11)), **SHUT, **ears(-10), "tail": dict(turn=-60), "claw": dict(turn=-30)}),
        (29, down(LIFT, 10)), (32, down(LIFT, -5, -3)), (36, down(LIFT, -20)), (42, down(LIFT, -30))]),
}
