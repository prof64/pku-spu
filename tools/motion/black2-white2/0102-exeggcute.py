SPRITE = "black2-white2/0102-exeggcute.spu"
# Exeggcute: six eggs in a pile, no limbs. Each egg is its own group, turning about its own middle.
# A, B, C are the three nearest the foe (the low row in front, the far row from behind); D, E, F the others.
GROUPS = {
    "A": dict(front=["t02"], back=["parts02"], pivot=dict(front=(-14.5, -12), back=(16.5, -23))),
    "B": dict(front=["t01"], back=["parts01"], pivot=dict(front=(2.5, -17.5), back=(1.5, -21))),
    "C": dict(front=["t06"], back=["parts06"], pivot=dict(front=(15.5, -10.5), back=(-11, -21.5))),
    "D": dict(front=["t04"], back=["parts04"], pivot=dict(front=(-7, -24), back=(10.5, -16))),
    "E": dict(front=["t05"], back=["parts05"], pivot=dict(front=(20, -22.5), back=(-16, -16.5))),
    "F": dict(front=["t03"], back=["parts03"], pivot=dict(front=(10.5, -26), back=(-5.5, -13))),
}
OC = lambda o: {"open": o + "-eyes-open", "closed": o + "-eyes-closed"}
SWAPS = {
    "eA": dict(front=("t02-overlay", OC("t02"))), "eB": dict(front=("t01-overlay", OC("t01"))),
    "eC": dict(front=("t06-overlay", OC("t06"))), "eD": dict(front=("t04-overlay", OC("t04"))),
    "eE": dict(front=("t05-overlay", OC("t05"))), "eF": dict(back=("parts03-overlay", OC("parts03"))),
}
SHUT = {k: "closed" for k in SWAPS}
REST = {}

def egg(f=0, turn=0, d=0, db=None):
    """One egg: f and turn the same in both views, the drop per view (far eggs sit higher on screen)."""
    return dict(front=dict(f=f, turn=turn, d=d), back=dict(f=f, turn=turn, d=d if db is None else db))
def spread(k):
    return {"A": egg(f=k), "C": egg(f=-k), "D": egg(f=0.6 * k), "E": egg(f=-0.6 * k)}

MOVES = {
    "Attack": dict(length=46, what="the clutch bunches up, then hops forward and rams, the lead eggs first", poses=[
        (0, REST),
        (3, {"all": dict(sy=0.94), **spread(-1)}),
        (6, {"all": dict(sy=0.87, f=-2), **spread(-2)}),
        (13, {"all": dict(sy=0.83, f=-3), **spread(-2)}),
        (17, {"all": dict(f=4, d=-6, sy=1.06), "A": egg(f=1), "B": egg(f=2), "E": egg(f=-1), "F": egg(f=-1, d=1)}),
        (20, {"all": dict(f=10, d=-4), "A": egg(f=3, d=1), "B": egg(f=4, d=1), "D": egg(f=2), "E": egg(f=-2, d=-1), "F": egg(f=-1, d=-2)}),
        (23, {"all": dict(f=10, sy=0.88), "A": egg(f=2), "B": egg(f=3), "D": egg(f=3), "C": egg(f=1), "F": egg(f=2)}),
        (29, {"all": dict(f=5, d=-4), **spread(1)}),
        (34, {"all": dict(sy=0.92)}),
        (38, REST)]),
    "Hit": dict(length=28, what="the pile is knocked back, the top eggs jolted up, eyes shut", poses=[
        (0, REST),
        (2, {"all": dict(f=-4, sy=0.93), **SHUT, "D": egg(d=-2), "E": egg(f=-2, d=-3), "F": egg(f=-1, d=-4)}),
        (5, {"all": dict(f=-7, sy=0.9), **SHUT, "D": egg(f=-1, d=-3), "E": egg(f=-3, d=-4), "F": egg(f=-2, d=-6), "A": egg(f=1)}),
        (9, {"all": dict(f=-5), **SHUT, "D": egg(d=-1), "E": egg(f=-2, d=-1), "F": egg(f=-1, d=-2)}),
        (13, {"all": dict(f=-6, sy=0.95), **SHUT, "E": egg(f=-1)}),
        (17, {"all": dict(f=-3)}),
        (22, REST)]),
    "Faint": dict(length=60, what="the pile sways, then tumbles apart: every egg rolls onto its side on the floor, eyes shut", poses=[
        (0, REST),
        (5, {**SHUT, "D": egg(f=2), "E": egg(f=2), "F": egg(f=2)}),
        (11, {**SHUT, "D": egg(f=-2), "E": egg(f=-2), "F": egg(f=-2)}),
        (17, {**SHUT, "all": dict(sy=0.93), **spread(1)}),
        (22, {**SHUT, "A": egg(f=3), "C": egg(f=-3), "B": egg(d=1, db=2),
              "D": egg(f=3, d=3, db=2), "E": egg(f=-4, d=4, db=1), "F": egg(d=3, db=0)}),
        (25, {**SHUT, "A": egg(f=6, turn=90, d=0, db=5), "C": egg(f=-6, turn=-90, d=2, db=1), "B": egg(d=2, db=4),
              "D": egg(f=5, turn=90, d=6, db=5), "E": egg(f=-7, turn=-90, d=8, db=2), "F": egg(turn=90, d=6, db=1)}),
        (28, {**SHUT, "A": egg(f=8, turn=90, d=-1, db=8), "C": egg(f=-8, turn=-90, d=4, db=1), "B": egg(turn=-90, d=3, db=5),
              "D": egg(f=7, turn=90, d=9, db=7), "E": egg(f=-9, turn=-90, d=12, db=3), "F": egg(turn=90, d=9, db=1)}),
        (31, {**SHUT, "A": egg(f=8, turn=90, d=-3, db=6), "C": egg(f=-8, turn=-90, d=2, db=-1), "B": egg(turn=-90, d=1, db=3),
              "D": egg(f=7, turn=90, d=7, db=5), "E": egg(f=-9, turn=-90, d=10, db=1), "F": egg(turn=90, d=7, db=-1)}),
        (34, {**SHUT, "A": egg(f=8, turn=90, d=-1, db=8), "C": egg(f=-8, turn=-90, d=4, db=1), "B": egg(turn=-90, d=3, db=5),
              "D": egg(f=7, turn=90, d=9, db=7), "E": egg(f=-9, turn=-90, d=12, db=3), "F": egg(turn=90, d=9, db=1)}),
    ]),
}
