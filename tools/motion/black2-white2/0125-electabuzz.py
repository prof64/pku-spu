SPRITE = "black2-white2/0125-electabuzz.spu"
# Electabuzz: a stocky striped brawler on two splayed legs, both fists held up, a thin tail behind.
# It attacks with a step in and a punch, staggers back when struck, and keels over onto its side with its arms limp.
GROUPS = {
    # everything above the legs: slides on the hips, the feet stay planted
    "upper": dict(front=["body", "head", "hear", "hear2", "mouse", "hand-l", "hand-l1", "tail"],
                  back=["body", "head", "hair-l", "hair-s", "hand-r", "hand-l", "tail"],
                  pivot=dict(front=(0, -14), back=(0, -12))),
    "head": dict(front=["head", "hear", "hear2", "mouse"], back=["head", "hair-l", "hair-s"],
                 pivot=dict(front=(-1, -36), back=(0, -34)), parent="upper"),
    # the fist on the foe's side (the one that punches), and the far one; each turns about its shoulder
    "arm-fore": dict(front=["hand-l"], back=["hand-r"], pivot=dict(front=(-8, -33), back=(7, -31)), parent="upper"),
    "arm-rear": dict(front=["hand-l1"], back=["hand-l"], pivot=dict(front=(8, -35), back=(-9, -34)), parent="upper"),
    "tail": dict(front=["tail"], back=["tail"], pivot=dict(front=(0, -14), back=(-4, -13)), parent="upper"),
    # thigh and foot, on the foe's side and the far side
    "leg-fore": dict(front=["momo-l", "foot-l"], back=["leg-r", "foot-r"], pivot=dict(front=(-9, -17), back=(10, -15))),
    "leg-rear": dict(front=["momo-r", "foot-r"], back=["leg-l", "foot-l"], pivot=dict(front=(11, -16), back=(-14, -16))),
}
# the back view has no face, so only the front swaps its eyes
SWAPS = {"eyes": dict(front=("head-overlay", {"open": "head-eyes-open", "closed": "head-eyes-closed"}))}

REST = {}
SHUT = {"eyes": "closed"}
def arms(fore, rear): return {"arm-fore": dict(turn=fore), "arm-rear": dict(turn=rear)}
# the punch: the fist swung down level at the foe (the foe is lower on screen in the front view, higher in the back)
def punch(front, back, rear): return {"arm-fore": dict(front=dict(turn=front), back=dict(turn=back)), "arm-rear": dict(turn=rear)}
LIMP = arms(145, -147)                       # both arms hanging down its sides
def legs(n): return {"leg-fore": dict(front=dict(x=n), back=dict(x=-n)), "leg-rear": dict(front=dict(x=-n), back=dict(x=n))}   # legs drawn together
# lying on its side, fallen away from the foe: the whole body a quarter turn, lifted so its flank is on the floor,
# legs together, arms limp, the tail trailing on the floor past its feet
def down(lift=0, wide=1.0):
    return {"all": dict(front=dict(turn=-90, f=6, d=-20 + lift, sx=wide), back=dict(turn=-90, f=8, d=-20 + lift, sx=wide)),
            **legs(7), **SHUT, **LIMP, "tail": dict(turn=-90)}

MOVES = {
    "Attack": dict(length=48, what="cocks its fist back, steps in and punches", poses=[
        (0, REST),
        (3, {"all": dict(f=-2, sy=0.96), **arms(-15, 0)}),
        (6, {"all": dict(f=-3, sy=0.92), "upper": dict(f=-2), **arms(-40, 10), "tail": dict(turn=10)}),
        (13, {"all": dict(f=-4, sy=0.90), "upper": dict(f=-3), **arms(-55, 15), "tail": dict(turn=15)}),
        (17, {"all": dict(f=4, d=-3, sy=1.03), "upper": dict(f=2), **arms(-10, -10)}),
        (20, {"all": dict(f=10, d=-2), "upper": dict(f=3), **punch(50, 35, -25), "tail": dict(turn=-12)}),
        (23, {"all": dict(f=12, sy=0.95), "upper": dict(f=4), **punch(80, 55, -35), "tail": dict(turn=-18)}),
        (30, {"all": dict(f=9, sy=0.98), "upper": dict(f=2), **punch(45, 32, -18), "tail": dict(turn=-8)}),
        (35, {"all": dict(f=4, d=-2), "upper": dict(f=1), **arms(15, -6)}),
        (40, {"all": dict(f=1, sy=0.96), **arms(-5, 0)}),
        (44, REST)]),
    "Hit": dict(length=28, what="staggers back with its eyes shut, fists and tail thrown forward", poses=[
        (0, REST),
        (2, {"all": dict(f=-4), "upper": dict(f=-2), **SHUT, **arms(15, 15), "tail": dict(turn=15)}),
        (5, {"all": dict(f=-8, sy=0.92), "upper": dict(f=-4), "head": dict(f=-1), **SHUT, **arms(32, 32), "tail": dict(turn=30)}),
        (9, {"all": dict(f=-6, sy=0.98), "upper": dict(f=-2), **SHUT, **arms(15, 15), "tail": dict(turn=12)}),
        (13, {"all": dict(f=-6, sy=0.95), "upper": dict(f=-3), **SHUT, **arms(22, 22), "tail": dict(turn=20)}),
        (17, {"all": dict(f=-3), "upper": dict(f=-1), **SHUT, **arms(8, 8), "tail": dict(turn=6)}),
        (21, {"all": dict(f=-1)}),
        (24, REST)]),
    "Faint": dict(length=60, what="sways as its fists drop, then keels over onto its side and lies still", poses=[
        (0, REST),
        (5, {"upper": dict(f=-2), **SHUT, **arms(35, -35)}),
        (11, {"all": dict(sy=0.96), "upper": dict(f=2), **SHUT, **arms(90, -90), "tail": dict(turn=-20)}),
        (17, {"all": dict(sy=0.91), "upper": dict(f=-3), **SHUT, **LIMP, "tail": dict(turn=-25)}),
        (23, {"all": dict(turn=-30, f=2, d=-12), **legs(2), **SHUT, **LIMP, "tail": dict(turn=-25)}),
        (27, {"all": dict(turn=-65, f=4, d=-20), **legs(5), **SHUT, **LIMP, "tail": dict(turn=-95)}),
        (31, down(2, 0.9)), (35, down(-2)), (39, down())]),
}
