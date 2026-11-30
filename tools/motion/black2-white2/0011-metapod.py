SPRITE = "black2-white2/0011-metapod.spu"
# Metapod: a rigid shell with no limbs. It can only crouch and throw itself, rock when struck, and topple.
PIVOT = dict(front=(5, -2), back=(-3, -2))
GROUPS = {}
SWAPS = {"eyes": dict(front=("part-0-overlay", {"open": "part-0-eyes-open", "closed": "part-0-eyes-closed"}),
                      back=("head-overlay", {"open": "head-eyes-open", "closed": "head-eyes-closed"}))}
REST = {}
SHUT = {"eyes": "closed"}
LIFT = dict(front=-15, back=-17)
def down(extra, turn=90): return {"all": dict(front=dict(turn=turn, d=LIFT["front"] + extra), back=dict(turn=turn, d=LIFT["back"] + extra)), **SHUT}

MOVES = {
    "Attack": dict(length=46, what="sinks down, throws itself forward top first, hops back", poses=[
        (0, REST),
        (3, {"all": dict(sy=0.95)}),
        (6, {"all": dict(sy=0.88, sx=1.05, f=-2)}),
        (13, {"all": dict(sy=0.84, sx=1.07, f=-3)}),
        (16, {"all": dict(f=3, d=-5, sy=1.08, sx=0.96, turn=8)}),
        (19, {"all": dict(f=11, d=-4, turn=14)}),
        (22, {"all": dict(f=12, sy=0.9, sx=1.05)}),
        (26, {"all": dict(f=12)}),
        (30, {"all": dict(f=6, d=-3)}),
        (34, {"all": dict(f=1, sy=0.94)}),
        (38, REST)]),
    "Hit": dict(length=28, what="is knocked back and rocks, eyes shut", poses=[
        (0, REST),
        (2, {"all": dict(f=-4, turn=-10), **SHUT}),
        (5, {"all": dict(f=-7, turn=-16), **SHUT}),
        (8, {"all": dict(f=-6, turn=-6), **SHUT}),
        (11, {"all": dict(f=-6, turn=5), **SHUT}),
        (14, {"all": dict(f=-4, turn=-5), **SHUT}),
        (18, {"all": dict(f=-2)}),
        (22, REST)]),
    "Faint": dict(length=56, what="rocks, topples over onto its curved back and lies still", poses=[
        (0, REST),
        (5, {"all": dict(turn=-6), **SHUT}),
        (10, {"all": dict(turn=6), **SHUT}),
        (15, {"all": dict(turn=-10), **SHUT}),
        (20, {"all": dict(turn=8), **SHUT}),
        (25, {"all": dict(turn=30, d=-2), **SHUT}),
        (28, {"all": dict(turn=60, d=-4), **SHUT}),
        (31, down(0)), (34, down(-3, 80)), (37, down(0)), (41, down(-1, 96)), (45, down(0))]),
}
