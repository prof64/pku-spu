SPRITE = "black2-white2/0099-kingler.spu"
# Kingler: a crab with one huge claw. It hauls the big claw up and hammers it down on the foe, is knocked
# back behind its claws, and is dragged over onto its back by the claw's weight, legs in the air.
PIVOT = dict(front=(5, -20), back=(2, -20))          # the middle of the shell: it flips over about this
GROUPS = {
    # shell, jaw and both claws: squash about the underside while the legs stay where they are
    "upper": dict(front=["head", "mouse", "hansami-r1", "hasami-r2", "hand-r", "hasami-l1", "hansami-l2", "hand-l"],
                  back=["head01", "body01", "l-hand01", "l-hand02", "l-arm01", "r-hand01", "r-hand02", "r-arm01"],
                  pivot=dict(front=(5, -6), back=(2, -2))),
    # the huge claw (on the side away from the foe) and the small one (on the foe's side), each about its shoulder
    "big": dict(front=["hansami-r1", "hasami-r2", "hand-r"], back=["l-hand01", "l-hand02", "l-arm01"],
                pivot=dict(front=(16, -18), back=(-15, -20)), parent="upper"),
    "small": dict(front=["hasami-l1", "hansami-l2", "hand-l"], back=["r-hand01", "r-hand02", "r-arm01"],
                  pivot=dict(front=(-13, -16), back=(19, -18)), parent="upper"),
    # each claw itself, about its wrist, so it can lie flat while the arm hangs
    "fist": dict(front=["hansami-r1", "hasami-r2"], back=["l-hand01", "l-hand02"], pivot=dict(front=(30, -24), back=(-24, -36)), parent="big"),
    "sfist": dict(front=["hasami-l1", "hansami-l2"], back=["r-hand01", "r-hand02"], pivot=dict(front=(-27, -27), back=(34, -31)), parent="small"),
    # the lower finger of each pincer
    "nip-big": dict(front=["hasami-r2"], back=["l-hand02"], pivot=dict(front=(31, -33), back=(-6, -37)), parent="fist"),
    "nip-small": dict(front=["hansami-l2"], back=["r-hand02"], pivot=dict(front=(-25, -27), back=(37, -30)), parent="sfist"),
    "legs-near": dict(front=["foot-l1", "foot-l1-2", "foot-l2"], back=["pr-foot01", "br-foot01", "br-leg01", "pr-leg01"],
                      pivot=dict(front=(-10, -22), back=(16, -16))),
    "legs-far": dict(front=["foot-r2", "foot-r2-2", "foot-r1", "foot-r1-2"], back=["bl-foot01", "bl-leg01", "pl-foot01", "pl-leg01"],
                     pivot=dict(front=(20, -21), back=(-14, -20))),
}
SWAPS = {"eyes": dict(front=("head-overlay", {"open": "head-eyes-open", "closed": "head-eyes-closed"}))}

REST = {}
SHUT = {"eyes": "closed"}
def claws(big, small, lift=0, reach=0, nip=0, nipsmall=0, fist=0):
    return {"big": dict(turn=big, d=lift, f=reach), "fist": dict(turn=fist), "small": dict(turn=small), "nip-big": dict(turn=nip), "nip-small": dict(turn=nipsmall)}
def legs(near, far): return {"legs-near": dict(turn=near), "legs-far": dict(turn=far)}
BACK = -8                                             # seen from behind it lies lower: lift it to the floor
def flip(turn, lift, f, back=0): return {"all": dict(front=dict(turn=turn, d=lift, f=f), back=dict(turn=turn, d=lift + back, f=f / 3))}
def limp(big, fist, small, sfist): return {"big": dict(turn=big), "fist": dict(turn=fist), "small": dict(turn=small), "sfist": dict(turn=sfist)}
# on its back: arms hanging out to either side, each claw lying flat on the floor (a quarter turn in all, so its pixels stay clean)
LAID = {"big": dict(front=dict(turn=-20), back=dict(turn=-60)), "fist": dict(front=dict(turn=-70), back=dict(turn=-30)),
        "small": dict(front=dict(turn=25), back=dict(turn=0)), "sfist": dict(front=dict(turn=65), back=dict(turn=90))}
def over(lift, f=-6, lg=0): return {**flip(-180, lift, f, BACK), **SHUT, **LAID, **legs(lg, -lg)}

MOVES = {
    "Attack": dict(length=52, what="crouches and hauls the big claw up and back, lunges and hammers it down, settles back", poses=[
        (0, REST),
        (4, {"all": dict(f=-2), "upper": dict(sy=0.95), **claws(-8, -6, lift=-1, fist=-4)}),
        (9, {"all": dict(f=-4), "upper": dict(sy=0.9), **claws(-14, -12, lift=-3, nip=10, fist=-10)}),
        (16, {"all": dict(f=-5), "upper": dict(sy=0.88), **claws(-16, -14, lift=-5, nip=16, fist=-14)}),
        (19, {"all": dict(f=4, d=-3), "upper": dict(sy=1.05), **claws(-8, 0, lift=-6, nip=16, fist=-6), **legs(6, 6)}),
        (22, {"all": dict(f=11, d=-1), **claws(14, 10, lift=1, reach=3, fist=10), **legs(-5, -5)}),
        (25, {"all": dict(f=13), "upper": dict(sy=0.91), **claws(20, 14, lift=3, reach=5, fist=14)}),
        (32, {"all": dict(f=12), "upper": dict(sy=0.95), **claws(18, 10, lift=2, reach=4, fist=10)}),
        (36, {"all": dict(f=6, d=-1), **claws(10, 4, reach=2, fist=2), **legs(5, 5)}),
        (40, {"all": dict(f=2), **claws(-5, -2), **legs(-3, -3)}),
        (44, REST)]),
    "Hit": dict(length=30, what="knocked back and squashed down with its eyes shut, claws thrown back", poses=[
        (0, REST),
        (2, {"all": dict(f=-5, d=-1), "upper": dict(sy=0.92), **SHUT, **claws(-10, -20), **legs(8, 8)}),
        (5, {"all": dict(f=-9), "upper": dict(sy=0.87), **SHUT, **claws(-16, -30), **legs(12, 12)}),
        (9, {"all": dict(f=-8), "upper": dict(sy=0.94), **SHUT, **claws(-10, -20), **legs(6, 6)}),
        (13, {"all": dict(f=-8), "upper": dict(sy=0.9), **SHUT, **claws(-14, -26), **legs(9, 9)}),
        (18, {"all": dict(f=-5), **SHUT, **claws(-6, -10)}),
        (22, {"all": dict(f=-2), **claws(-2, -4)}),
        (26, REST)]),
    "Faint": dict(length=60, what="sags under the big claw, is dragged over backward by its weight and lands on its back, legs in the air", poses=[
        (0, REST),
        (5, {"upper": dict(sy=0.95), **SHUT, **claws(-6, 8)}),
        (11, {"all": dict(f=-2), "upper": dict(sy=0.9), **SHUT, **claws(-12, 16)}),
        (18, {"all": dict(f=-3), "upper": dict(sy=0.86), **SHUT, **claws(-16, 22)}),
        (22, {**flip(-45, -12, -4, -2), **SHUT, **limp(0, 0, -10, -6)}),
        (25, {**flip(-90, -14, -5, -2), **SHUT, **limp(10, 0, -30, -10)}),
        (28, over(-5, lg=-8)), (31, over(4, lg=5)), (34, over(1)), (37, over(4)),
        (45, over(4, lg=-7)), (48, over(4))]),
}
