SPRITE = "black2-white2/0083-farfetch-d.spu"
# Farfetch'd: a duck with a leek. It rears back and chops the leek down at the foe, flinches with its wings
# thrown up when struck, and topples onto its back, leek still in its wing.
GROUPS = {
    # everything above the feet leans and squashes about the hips
    "upper": dict(front=["hane03", "hane02", "atama", "karada", "hane01"],
                  back=["hand-r", "body", "head", "hand-lb", "hand-l"],
                  pivot=dict(front=(1, -10), back=(-3, -9))),
    "head": dict(front=["atama"], back=["head"], pivot=dict(front=(-1, -27), back=(1, -26)), parent="upper"),
    # the wing that holds the leek, and the leek in its grip
    "leekwing": dict(front=["hane02", "hane03"], back=["hand-lb", "hand-l"],
                     pivot=dict(front=(4, -22), back=(-4, -24)), parent="upper"),
    "leek": dict(front=["hane03"], back=["hand-l"], pivot=dict(front=(12, -19), back=(-12, -23)), parent="leekwing"),
    "wing": dict(front=["hane01"], back=["hand-r"], pivot=dict(front=(-7, -24), back=(3, -21)), parent="upper"),
}
SWAPS = {"eyes": dict(front=("atama-overlay", {"open": "atama-eyes-open", "closed": "atama-eyes-closed"}))}

REST = {}
SHUT = {"eyes": "closed"}
WIND = {"upper": dict(sy=0.92, turn=-5), "all": dict(f=-2), "head": dict(f=-1), "leekwing": dict(turn=-10),
        "leek": dict(d=-8, turn=-30), "wing": dict(turn=-18)}
# on its back: the whole bird turned a quarter away from the foe, lifted to rest on its wing, slid to stay in the frame
def fall(turn, lift, slide=1.0):
    return dict(front=dict(turn=turn, d=lift, x=-8 * slide), back=dict(turn=turn, d=lift + 1, x=11 * slide))
def down(lift, leek=-20, wing=-25):
    return {"all": fall(-90, lift), **SHUT, "leek": dict(turn=leek), "wing": dict(turn=wing), "head": dict(d=0)}

MOVES = {
    "Attack": dict(length=50, what="rears back with the leek raised, hops in and chops it down overhead, steps back", poses=[
        (0, REST),
        (3, {"upper": dict(sy=0.96), "leek": dict(d=-3, turn=-12), "wing": dict(turn=-8)}),
        (6, WIND),
        (12, {**WIND, "upper": dict(sy=0.9, turn=-7), "leek": dict(d=-12, turn=-40), "leekwing": dict(turn=-14)}),
        (16, {"all": dict(f=4, d=-4), "upper": dict(sy=1.04, turn=3), "leekwing": dict(turn=8), "leek": dict(d=-13, turn=22), "wing": dict(turn=12)}),
        (18, {"all": dict(f=10, d=-3), "upper": dict(turn=7), "head": dict(f=1), "leekwing": dict(turn=18), "leek": dict(d=-22, turn=60), "wing": dict(turn=20)}),
        (20, {"all": dict(f=11), "upper": dict(sy=0.94, turn=8), "head": dict(f=2), "leekwing": dict(turn=20), "leek": dict(front=dict(d=-23, turn=67, f=2), back=dict(d=-25, turn=66, f=2)), "wing": dict(turn=24)}),
        (26, {"all": dict(f=10), "upper": dict(sy=0.96, turn=6), "head": dict(f=1), "leekwing": dict(turn=19), "leek": dict(front=dict(d=-22, turn=63, f=3), back=dict(d=-24, turn=62, f=3)), "wing": dict(turn=18)}),
        (30, {"all": dict(f=7, d=-3), "upper": dict(turn=2), "leekwing": dict(turn=8), "leek": dict(d=-12, turn=35), "wing": dict(turn=6)}),
        (34, {"all": dict(f=3, d=-2), "leek": dict(d=-5, turn=10), "wing": dict(turn=-6)}),
        (38, {"upper": dict(sy=0.95), "leek": dict(turn=-6), "wing": dict(turn=-4)}),
        (42, REST)]),
    "Hit": dict(length=28, what="knocked back with its eyes shut and wings thrown up, shakes it off", poses=[
        (0, REST),
        (2, {"all": dict(f=-4), "upper": dict(turn=-8, sy=0.95), "head": dict(f=-2), **SHUT, "leek": dict(turn=-25), "wing": dict(turn=-25)}),
        (5, {"all": dict(f=-7), "upper": dict(turn=-12, sy=0.93), "head": dict(f=-3), **SHUT, "leek": dict(turn=-38), "leekwing": dict(turn=-10), "wing": dict(turn=-35)}),
        (9, {"all": dict(f=-5), "upper": dict(turn=-7), "head": dict(f=-1), **SHUT, "leek": dict(turn=-22), "wing": dict(turn=-20)}),
        (13, {"all": dict(f=-6), "upper": dict(turn=-10), "head": dict(f=-2), **SHUT, "leek": dict(turn=-30), "wing": dict(turn=-28)}),
        (17, {"all": dict(f=-3), "upper": dict(turn=-4), "leek": dict(turn=-10), "wing": dict(turn=-10)}),
        (21, {"all": dict(f=-1), "upper": dict(sy=0.97)}),
        (24, REST)]),
    "Faint": dict(length=58, what="sways, wings drooping, then topples onto its back and lies still", poses=[
        (0, REST),
        (5, {"upper": dict(turn=-5), **SHUT, "leek": dict(turn=-10), "wing": dict(turn=-12)}),
        (11, {"upper": dict(turn=5, sy=0.97), **SHUT, "head": dict(d=1), "leek": dict(turn=8), "wing": dict(turn=-22)}),
        (17, {"upper": dict(turn=-9, sy=0.95), **SHUT, "head": dict(d=2), "leek": dict(turn=-18), "wing": dict(turn=-30)}),
        (23, {"all": fall(-35, -3, 0.4), **SHUT, "leek": dict(turn=-25), "wing": dict(turn=-30)}),
        (27, {"all": fall(-70, -11, 1.0), **SHUT, "leek": dict(turn=-25), "wing": dict(turn=-30)}),
        (31, down(-22)), (35, down(-25, -28, -32)), (39, down(-22, -20, -22)), (44, down(-22, -15, -18))]),
}
