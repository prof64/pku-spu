SPRITE = "black2-white2/0098-krabby.spu"
# Krabby: a small crab. It scuttles in and chops with its near claw, flinches back behind its claws,
# and flips over onto its back with its legs in the air.
PIVOT = dict(front=(5, -17), back=(0, -18))          # the middle of the shell: it flips over about this
GROUPS = {
    # the shell with both claws: squashes about its underside while the legs stay where they are
    "upper": dict(front=["body", "hand-l1", "hand-l2", "hand-r1", "hand-r2", "arm-r"],
                  back=["body", "hand-ra", "hand-rb", "hand-la", "hand-lb"],
                  pivot=dict(front=(5, -5), back=(0, -4))),
    # the claw on the foe's side, and the one behind
    "claw-near": dict(front=["hand-l1", "hand-l2"], back=["hand-ra", "hand-rb"],
                      pivot=dict(front=(-11, -19), back=(19, -18)), parent="upper"),
    "claw-far": dict(front=["hand-r1", "hand-r2", "arm-r"], back=["hand-la", "hand-lb"],
                     pivot=dict(front=(15, -14), back=(-18, -22)), parent="upper"),
    # the lower finger of each pincer: opens and snaps shut
    "nip-near": dict(front=["hand-l1"], back=["hand-rb"], pivot=dict(front=(-12, -24), back=(12, -23)), parent="claw-near"),
    "nip-far": dict(front=["hand-r1"], back=["hand-lb"], pivot=dict(front=(15, -20), back=(-14, -26)), parent="claw-far"),
    "legs-near": dict(front=["foot-l1", "foot-l2"], back=["foot-r1", "foot-r2"], pivot=dict(front=(-10, -19), back=(9, -12))),
    "legs-far": dict(front=["foot-r1", "foot-r2"], back=["foot-l1", "foot-l2"], pivot=dict(front=(17, -14), back=(-13, -17))),
}
SWAPS = {"eyes": dict(front=("body-overlay", {"open": "body-eyes-open", "closed": "body-eyes-closed"}),
                      back=("body-overlay", {"open": "body-eyes-open", "closed": "body-eyes-closed"}))}

REST = {}
SHUT = {"eyes": "closed"}
def claws(near, far, nip=0, nipfar=0):
    return {"claw-near": dict(turn=near), "claw-far": dict(turn=far), "nip-near": dict(turn=nip), "nip-far": dict(turn=nipfar)}
def legs(near, far): return {"legs-near": dict(turn=near), "legs-far": dict(turn=far)}
# on its back: the whole crab turned over, claws flung out flat to either side
def flip(turn, lift, f): return {"all": dict(front=dict(turn=turn, d=lift, f=f), back=dict(turn=turn, d=lift + BACK * turn / -180, f=f))}
BACK = -11                                            # seen from behind the claws lie lower: lift it to the floor
def over(lift, f=-7, lg=0): return {**flip(-180, lift, f), **SHUT, **claws(90, -90, -20, 20), **legs(lg, -lg)}

MOVES = {
    "Attack": dict(length=48, what="rears its near claw back with the pincer open, scuttles in and chops it down shut", poses=[
        (0, REST),
        (3, {"all": dict(f=-2), "upper": dict(sy=0.95), **claws(-14, -4, -12)}),
        (7, {"all": dict(f=-4), "upper": dict(sy=0.9), **claws(-28, -8, -24)}),
        (14, {"all": dict(f=-5), "upper": dict(sy=0.88), **claws(-34, -10, -30)}),
        (17, {"all": dict(f=3, d=-2), "upper": dict(sy=1.04), **claws(5, 4, -30), **legs(8, 8)}),
        (20, {"all": dict(f=10, d=-1), **claws(48, 8, -10), **legs(-6, -6)}),
        (23, {"all": dict(f=11), "upper": dict(sy=0.93), **claws(62, 10, 6)}),
        (29, {"all": dict(f=10), "upper": dict(sy=0.96), **claws(54, 8, 6)}),
        (33, {"all": dict(f=5, d=-1), **claws(24, 4), **legs(6, 6)}),
        (37, {"all": dict(f=1), **claws(-8, -2), **legs(-4, -4)}),
        (41, REST)]),
    "Hit": dict(length=28, what="knocked back with its eyes shut and its claws thrown up", poses=[
        (0, REST),
        (2, {"all": dict(f=-5, d=-1), "upper": dict(sy=0.92), **SHUT, **claws(-22, -26, -15, -15), **legs(10, 10)}),
        (5, {"all": dict(f=-8), "upper": dict(sy=0.88), **SHUT, **claws(-32, -36, -22, -22), **legs(14, 14)}),
        (9, {"all": dict(f=-7), "upper": dict(sy=0.94), **SHUT, **claws(-22, -24, -12, -12), **legs(6, 6)}),
        (13, {"all": dict(f=-7), "upper": dict(sy=0.9), **SHUT, **claws(-28, -30, -18, -18), **legs(10, 10)}),
        (17, {"all": dict(f=-4), **SHUT, **claws(-12, -12)}),
        (21, {"all": dict(f=-1), **claws(-4, -4)}),
        (24, REST)]),
    "Faint": dict(length=58, what="sags, its claws drooping, then tips over backward and lands on its back, legs in the air", poses=[
        (0, REST),
        (5, {"upper": dict(sy=0.94), **SHUT, **claws(14, -14)}),
        (11, {"all": dict(f=-2), "upper": dict(sy=0.9), **SHUT, **claws(30, -30, -10, 10)}),
        (17, {"all": dict(f=-2), "upper": dict(sy=0.86), **SHUT, **claws(40, -40, -14, 14)}),
        (21, {**flip(-45, -6, -3), **SHUT, **claws(30, -30, -14, 14)}),
        (24, {**flip(-90, -9, -5), **SHUT, **claws(20, -20, -18, 18)}),
        (27, {**flip(-135, -9, -6), **SHUT, **claws(60, -60, -20, 20)}),
        (30, over(5, lg=-10)), (33, over(2, lg=6)), (36, over(5)),
        (43, over(5, lg=-8)), (46, over(5))]),
}
