SPRITE = "black2-white2/0127-pinsir.spu"
# Pinsir: a stag beetle with two great pincer horns on its head.
# It attacks by spreading the horns, lunging and snapping them shut; reels when struck; and tips over onto its back.
PIVOT = dict(front=(0, 0), back=(-7, 0))
GROUPS = {
    # everything above the claws of the feet: squashes and leans as one
    "upper": dict(front=["hand-l2", "mouse", "hand-r2", "hand-r1", "body", "hand-l1", "tuno-r", "tuno-l", "foot", "foot-r"],
                  back=["asi-r", "ude-r", "te-r", "karada", "karada-2", "karada-3", "karada-4", "karada-5", "asi-l", "ude-l", "te-l", "tuno-r", "tuno-l"],
                  pivot=dict(front=(0, -5), back=(-7, -6))),
    # the horn on the left of the screen and the one on the right, each about its root
    "horn-left": dict(front=["tuno-l"], back=["tuno-l"], pivot=dict(front=(-6, -38), back=(-17, -40)), parent="upper"),
    "horn-right": dict(front=["tuno-r"], back=["tuno-r"], pivot=dict(front=(9, -38), back=(3, -38)), parent="upper"),
    # the long arm reaching toward the foe, and the other one, each about its shoulder
    "arm-lead": dict(front=["hand-l1", "hand-l2"], back=["ude-r", "te-r"], pivot=dict(front=(-13, -30), back=(4, -29)), parent="upper"),
    "arm-rear": dict(front=["hand-r1", "hand-r2"], back=["ude-l", "te-l"], pivot=dict(front=(15, -30), back=(-20, -30)), parent="upper"),
}
# the back view shows no face
SWAPS = {"eyes": dict(front=("body-overlay", {"open": "body-eyes-open", "closed": "body-eyes-closed"})),
         "mouth": dict(front=("mouse", {"shut": "mouse", "half": "mouse-2", "open": "mouse-3"}))}

REST = {}
SHUT = {"eyes": "closed"}
def horns(a, lean=0):          # a > 0 spreads the pincers, a < 0 closes them; lean tips both toward the foe
    return {"horn-left": dict(rot=-a, turn=lean), "horn-right": dict(rot=a, turn=lean)}
def arms(up):                  # both arms lifted (up > 0) or dropped
    return {"arm-lead": dict(turn=-up), "arm-rear": dict(turn=up)}

# on its back: the whole body turned a quarter away from the foe, the horns fallen open, an arm in the air
LIFT = dict(front=-19, back=-12); SLIDE = dict(front=9, back=17)
def tip(turn, k, by=0):        # k: how far through the fall (0 to 1)
    return {"all": {v: dict(turn=turn, f=SLIDE[v] * k, d=LIFT[v] * k + by) for v in ("front", "back")}}
# the horn underneath lies along the floor; the one on top falls open
def flop(top, under=-6):
    return {"horn-left": dict(front=dict(rot=-top), back=dict(rot=-under)), "horn-right": dict(front=dict(rot=under), back=dict(rot=top))}
def down(by=0, spread=30, lead=0, rear=180):
    return {**tip(-90, 1, by), **SHUT, "mouth": "open", **flop(spread), "arm-lead": dict(turn=lead), "arm-rear": dict(turn=rear)}

MOVES = {
    "Attack": dict(length=48, what="crouches with its pincers spread wide, lunges and snaps them shut", poses=[
        (0, REST),
        (3, {"upper": dict(sy=0.96), **horns(8)}),
        (6, {"all": dict(f=-2), "upper": dict(sy=0.92), **horns(18), **arms(12), "mouth": "half"}),
        (9, {"all": dict(f=-4), "upper": dict(sy=0.89), **horns(26), **arms(22), "mouth": "open"}),
        (15, {"all": dict(f=-4), "upper": dict(sy=0.88), **horns(30), **arms(26), "mouth": "open"}),
        (17, {"all": dict(f=4, d=-3), "upper": dict(sy=1.05), **horns(30), **arms(10), "mouth": "open"}),
        (20, {"all": dict(f=11, d=-3), "upper": dict(sy=1.03), **horns(16, 6), **arms(-5), "mouth": "open"}),
        (22, {"all": dict(f=13), "upper": dict(sy=0.94), **horns(-15, 8), **arms(-12), "mouth": "half"}),
        (25, {"all": dict(f=13), "upper": dict(sy=0.96), **horns(-18, 8), **arms(-10)}),
        (31, {"all": dict(f=8), **horns(-8, 3), **arms(-4)}),
        (35, {"all": dict(f=3), **horns(4)}),
        (39, {"upper": dict(sy=0.97), **horns(2)}),
        (43, REST)]),
    "Hit": dict(length=30, what="knocked back, eyes shut, horns and arms thrown back, then steadies", poses=[
        (0, REST),
        (2, {"all": dict(f=-4), "upper": dict(turn=-5, sy=0.95), **SHUT, **horns(8, -10), **arms(18), "mouth": "open"}),
        (5, {"all": dict(f=-7), "upper": dict(turn=-8, sy=0.93), **SHUT, **horns(12, -16), **arms(30), "mouth": "open"}),
        (9, {"all": dict(f=-6), "upper": dict(turn=-4, sy=0.96), **SHUT, **horns(6, -8), **arms(20), "mouth": "open"}),
        (13, {"all": dict(f=-6), "upper": dict(sy=0.97), **SHUT, **horns(8, -10), **arms(24), "mouth": "half"}),
        (17, {"all": dict(f=-4), "upper": dict(sy=0.98), **SHUT, **horns(3, -4), **arms(10), "mouth": "half"}),
        (21, {"all": dict(f=-2), **arms(4)}),
        (25, REST)]),
    "Faint": dict(length=60, what="staggers, sags, then tips over backward onto its back and lies still", poses=[
        (0, REST),
        (4, {"all": dict(f=-3), "upper": dict(turn=-6), **SHUT, **horns(8, -10), **arms(20), "mouth": "open"}),
        (9, {"all": dict(f=-4), "upper": dict(turn=4, sy=0.97), **SHUT, **horns(4, 6), **arms(6), "mouth": "half"}),
        (15, {"all": dict(f=-3), "upper": dict(sy=0.92), **SHUT, **horns(10), **arms(-12), "mouth": "half"}),
        (21, {"all": dict(f=-3), "upper": dict(turn=-8, sy=0.9), **SHUT, **horns(16, -8), **arms(-20), "mouth": "open"}),
        (26, {**tip(-30, 0.45), **SHUT, **horns(20, -6), **arms(10), "mouth": "open"}),
        (29, {**tip(-60, 0.9), **SHUT, **flop(26, 8), "arm-lead": dict(turn=-10), "arm-rear": dict(turn=90), "mouth": "open"}),
        (32, down(1)), (35, down(-2, spread=36, lead=-12)), (38, down(0, spread=32)),
        (44, down(0, spread=34, lead=8))]),
}
