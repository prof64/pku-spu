import math
SPRITE = "black2-white2/0031-nidoqueen.spu"
# Nidoqueen: a heavy armored biped with a thick tail. She draws her arm back, lunges and slams it down
# with a roar; reels back with her eyes shut and arms thrown up; and when she faints she staggers, topples
# forward and lies face down, tail stretched out behind her.
GROUPS = {
    "torso": dict(front=["karada"], back=["body", "toge1", "toge2"], pivot=dict(front=(4, -12), back=(0, -8))),
    "head": dict(front=["atama", "mimi"], back=["atama", "mimi1", "mimi2"], pivot=dict(front=(-4, -46), back=(10, -44)), parent="torso"),
    "ear": dict(front=["mimi"], back=["mimi2"], pivot=dict(front=(3, -56), back=(12, -53)), parent="head"),
    # the arm on the foe's side (her right), and in the front view the other one
    "arm": dict(front=["te01", "te02"], back=["ude1", "ude2"], pivot=dict(front=(-7, -39), back=(10, -38)), parent="torso"),
    "arm2": dict(front=["te03", "te04"], back=[], pivot=dict(front=(12, -40), back=(0, 0)), parent="torso"),
    "tail": dict(front=["o"], back=["shippo"], pivot=dict(front=(0, -13), back=(-13, -11))),
}
# the roar is the Idle's own open mouth: the head without its jaw, and the dropped jaw laid over it
SWAPS = {
    "mouth": dict(front=("atama", {"shut": "atama", "open": "asi01-2"}), back=("atama", {"shut": "atama", "open": "mimi1-2"})),
    "face": dict(front=("atama-overlay", {"open": "atama-eyes-open", "closed": "atama-eyes-closed", "roar": "atama-5"}),
                 back=("atama-overlay", {"open": "atama-eyes-open", "closed": "atama-eyes-closed", "roar": "atama-5"})),
}
REST = {}
SHUT = {"face": "closed"}
ROAR = {"mouth": "open", "face": "roar"}
def arms(a, b): return {"arm": dict(turn=a), "arm2": dict(rot=b)}

# ---- the fall: the whole body turns toward the foe about the feet; some parts are then laid on the floor
def _th(view, turn): return math.radians(-turn if view == "front" else turn)
def _to(view, turn, lift, shift, pivot, target):
    """The offset, in the turned body's own frame, that puts a group's pivot at `target` on screen."""
    th = _th(view, turn); c, s = math.cos(th), math.sin(th)
    dx = target[0] - (c * pivot[0] - s * pivot[1] + shift); dy = target[1] - (s * pivot[0] + c * pivot[1] + lift)
    return dict(x=c * dx + s * dy, y=-s * dx + c * dy)
def fall(turn, lift, shift, tail, tilt=(0, 0), lying=False, head=0):
    """turn: degrees toward the foe. lift, shift, tail, tilt: per view (front, back): up, sideways, where the
    tail's root sits and how far the tail is tipped (screen degrees; 0 is flat as at rest)."""
    pose = {"all": {}, "tail": {}, **SHUT}
    for i, view in enumerate(("front", "back")):
        pose["all"][view] = dict(turn=turn, d=-lift[i], x=shift[i])
        piv = GROUPS["tail"]["pivot"][view]
        t = _to(view, turn, -lift[i], shift[i], piv, tail[i])
        # the tail stays flat on the floor; once she is down it trails behind her (mirrored in the front view)
        t.update(rot=(turn if view == "front" else -turn) + tilt[i])
        if lying and view == "front": t.update(sx=-1)
        pose["tail"][view] = t
    if lying:
        pose["arm"] = dict(front=dict(rot=90, x=-6), back=dict(rot=90))
        pose["arm2"] = dict(front=dict(rot=90))
        pose["head"] = dict(front=dict(x=-head), back=dict(x=-head))
    return pose
DOWN = dict(tail=((6, -5), (1, -7)), lying=True)

MOVES = {
    "Attack": dict(length=54, what="draws her arm back, lunges with a roar and slams it down, steps back", poses=[
        (0, REST),
        (3, {"torso": dict(sy=0.97), **arms(-10, -6)}),
        (7, {"all": dict(f=-3), "torso": dict(sy=0.94), "head": dict(f=-1), **arms(-35, -20), "tail": dict(rot=6)}),
        (14, {"all": dict(f=-5), "torso": dict(sy=0.92), "head": dict(f=-2), **arms(-55, -30), "tail": dict(rot=10)}),
        (18, {"all": dict(f=3, d=-3), "torso": dict(sy=1.03), "head": dict(f=1), **arms(-35, -20), **ROAR}),
        (21, {"all": dict(f=10, d=-2), "torso": dict(sy=1.02), "head": dict(f=3), **arms(10, -8), **ROAR, "tail": dict(rot=-5)}),
        (24, {"all": dict(f=13), "torso": dict(sy=0.95), "head": dict(f=4, d=2), **arms(45, 15), **ROAR, "tail": dict(rot=-3)}),
        (31, {"all": dict(f=13), "torso": dict(sy=0.97), "head": dict(f=3, d=1), **arms(38, 10), **ROAR}),
        (35, {"all": dict(f=8, d=-1), "head": dict(f=1), **arms(12, 4)}),
        (40, {"all": dict(f=3)}),
        (45, {"torso": dict(sy=0.98)}),
        (49, REST)]),
    "Hit": dict(length=32, what="reels back, eyes shut, arms thrown up", poses=[
        (0, REST),
        (2, {"all": dict(f=-4), "torso": dict(sy=0.97), "head": dict(f=-2, d=-2), **SHUT, **arms(-20, -20), "tail": dict(rot=8)}),
        (5, {"all": dict(f=-8, turn=-6), "torso": dict(sy=0.95), "head": dict(f=-3, d=-1), **SHUT, **arms(-40, -35), "tail": dict(rot=15), "ear": dict(turn=-15)}),
        (9, {"all": dict(f=-6), "torso": dict(sy=0.97), "head": dict(f=-2), **SHUT, **arms(-25, -20), "tail": dict(rot=8)}),
        (13, {"all": dict(f=-7), "torso": dict(sy=0.95), "head": dict(f=-3, d=1), **SHUT, **arms(-30, -25), "tail": dict(rot=12)}),
        (18, {"all": dict(f=-3), "head": dict(f=-1), **arms(-10, -8)}),
        (24, REST)]),
    "Faint": dict(length=60, what="staggers, topples forward and lies face down with her tail stretched out behind", poses=[
        (0, REST),
        (5, {"all": dict(f=-2), "head": dict(f=-1, d=1), **SHUT, **arms(15, 15)}),
        (11, {"all": dict(f=1), "torso": dict(sy=0.98), "head": dict(f=2, d=3), **SHUT, **arms(25, 22)}),
        (17, {"all": dict(f=-2), "head": dict(f=-1, d=1), **SHUT, **arms(30, 28)}),
        (23, {"all": dict(f=2), "torso": dict(sy=0.97), "head": dict(f=3, d=4), **SHUT, **arms(35, 30)}),
        (27, fall(25, (10, 6), (4, -2), ((1, -12), (-9, -20)), tilt=(0, 10))),
        (30, fall(55, (20, 15), (9, -5), ((3, -9), (-4, -30)), tilt=(0, 20))),
        (33, fall(90, (25, 21), (13, -8), head=5, **DOWN)),
        (36, fall(90, (27, 23), (13, -8), head=5, **DOWN)),
        (39, fall(90, (25, 21), (13, -8), head=5, **DOWN))]),
}
