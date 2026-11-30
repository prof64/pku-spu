SPRITE = "black2-white2/0076-golem.spu"
# Golem: a great round shell with a small head, two short arms and two stout legs. It tucks in and rolls
# over once into the foe (Rollout); flinches back with its head drawn in; its legs give and it rolls onto its side.
# It turns about the middle of its shell, so a roll is a roll in place.
PIVOT = dict(front=(-2, -30), back=(0, -30))
GROUPS = {
    # everything above the legs: sinks onto them for a crouch
    "trunk": dict(front=["body", "head", "mouse", "hand-l1", "hand-l2", "hand-r1", "hand-r2"],
                  back=["body", "head", "l-arm", "l-hand2", "l-hand1", "r-arm"], pivot=dict(front=(-2, -10), back=(0, -10))),
    # the thighs follow the trunk part of the way; the feet (in no group) stay planted
    "thighs": dict(front=["foot-l2", "foot-r2"], back=["l-foot1", "r-foot1"], pivot=dict(front=(-2, -10), back=(0, -10))),
    "head": dict(front=["head", "mouse"], back=["head"], pivot=dict(front=(0, -24), back=(16, -30)), parent="trunk"),
    # the arm on the foe's side: screen-left from the front, screen-right (beside the head) from behind
    "arm-near": dict(front=["hand-l1", "hand-l2"], back=["l-arm", "l-hand2", "l-hand1"], pivot=dict(front=(-16, -34), back=(11, -24)), parent="trunk"),
    "arm-far": dict(front=["hand-r1", "hand-r2"], back=["r-arm"], pivot=dict(front=(14, -38), back=(-20, -28)), parent="trunk"),
}
SWAPS = {"eyes": dict(front=("head-overlay", {"open": "head-eyes-open", "closed": "head-eyes-closed"}),
                      back=("head-overlay", {"open": "body-eyes-open", "closed": "body-eyes-closed"}))}
REST = {}
SHUT = {"eyes": "closed"}
# the trunk sinks `d` onto the legs, sliding `f` level on screen; the thighs go half as far
def sit(d, f=0, sy=1.0):
    return {"trunk": dict(front=dict(f=f, d=d - 0.4 * f, sy=sy), back=dict(f=f, d=d + 0.4 * f, sy=sy)),
            "thighs": dict(front=dict(f=f / 2, d=d / 2 - 0.2 * f), back=dict(f=f / 2, d=d / 2 + 0.2 * f))}
# both arms thrown up and back (negative) or brought down and in; on screen they turn opposite ways
def arms(a, k=0.8): return {"arm-near": dict(turn=a), "arm-far": dict(turn=-a * k)}
# lying on its side: rolled a quarter turn away from the foe, the shell resting on the floor in each view
def down(bounce): return dict(front=dict(turn=-90, f=-8, d=6 - bounce), back=dict(turn=-90, f=-8, d=3 - bounce))
# once it is down the upper arm droops over toward the foe's side instead of pointing at the sky
def limp(a): return {"arm-near": dict(turn=a), "arm-far": dict(turn=-24)}
TUCK = {**sit(5), **arms(18), "head": dict(d=2)}
MOVES = {
    "Attack": dict(length=46, what="tucks in, rolls over once into the foe and lands hard, hops back", poses=[
        (0, REST),
        (3, {**sit(2, -1), **arms(8)}),
        (6, {**sit(4, -2), **arms(18), "head": dict(d=2)}),
        (13, {**sit(5, -3), **arms(18), "head": dict(d=2)}),
        (15, {"all": dict(turn=90, f=2, d=-4), **TUCK}),
        (17, {"all": dict(turn=180, f=6, d=-5), **TUCK}),
        (19, {"all": dict(turn=270, f=10, d=-2), **TUCK}),
        (21, {"all": dict(f=13), **sit(6, 0, 0.94), **arms(-10)}),
        (27, {"all": dict(f=13), **sit(2)}),
        (31, {"all": dict(f=7, d=-4), **arms(-8)}),
        (35, {"all": dict(f=2), **sit(3)}),
        (39, REST)]),
    "Hit": dict(length=30, what="knocked back on its heels, eyes shut, head drawn in, arms thrown up", poses=[
        (0, REST),
        (2, {"all": dict(f=-3), **sit(1, -2, 0.97), **SHUT, **arms(-20), "head": dict(d=1)}),
        (5, {"all": dict(f=-5), **sit(2, -4, 0.94), **SHUT, **arms(-32), "head": dict(d=2)}),
        (9, {"all": dict(f=-5), **sit(1, -2, 0.97), **SHUT, **arms(-18), "head": dict(d=2)}),
        (13, {"all": dict(f=-5), **sit(2, -3), **SHUT, **arms(-25), "head": dict(d=1)}),
        (18, {"all": dict(f=-2), **sit(1), **SHUT, **arms(-8)}),
        (23, REST)]),
    "Faint": dict(length=60, what="sways, its legs give, and it rolls over onto its side and lies still", poses=[
        (0, REST),
        (5, {**sit(1, -2), **SHUT, **arms(-8)}),
        (11, {**sit(2, 2), **SHUT, **arms(10)}),
        (17, {**sit(4, -2), **SHUT, **arms(15), "head": dict(d=2)}),
        (23, {**sit(7, -3), **SHUT, **arms(25), "head": dict(d=3)}),
        (28, {"all": dict(turn=-35, f=-3), **sit(5), **SHUT, **arms(25), "head": dict(d=3)}),
        (31, {"all": dict(turn=-70, f=-6, d=3), **sit(4), **SHUT, **limp(35), "head": dict(d=3)}),
        (34, {"all": down(0), **sit(4), **SHUT, **limp(55), "head": dict(d=3)}),
        (38, {"all": down(3), **sit(3), **SHUT, **limp(40), "head": dict(d=3)}),
        (42, {"all": down(0), **sit(4), **SHUT, **limp(60), "head": dict(d=3)})]),
}
