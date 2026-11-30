SPRITE = "black2-white2/0064-kadabra.spu"
# Kadabra: stands with a spoon in the hand nearer the foe. It draws the spoon back and jabs it forward on a lunge,
# is knocked back with its eyes shut, and when it faints its legs give way and it sinks into a heap, head down.
GROUPS = {
    # everything above the hips: slides as one
    "upper": dict(front=["karada01", "karada02", "atama", "hige01", "hige02", "te01", "te02", "te03", "te04"],
                  back=["body", "kata1", "kata2", "head", "hige", "l-arm1", "l-arm2", "r-arm1", "r-arm2"],
                  pivot=dict(front=(5, -18), back=(-5, -18))),
    "torso": dict(front=["karada01", "karada02"], back=["body", "kata1", "kata2"], pivot=dict(front=(5, -18), back=(-5, -20)), parent="upper"),
    "head": dict(front=["atama", "hige01", "hige02"], back=["head", "hige"], pivot=dict(front=(2, -32), back=(-1, -41)), parent="upper"),
    "whisker-near": dict(front=["hige02"], back=["hige"], pivot=dict(front=(-3, -34), back=(10, -33)), parent="head"),
    "whisker-far": dict(front=["hige01"], back=[], pivot=dict(front=(2, -34), back=(0, 0)), parent="head"),
    # the spoon arm (nearer the foe) and its hand; the clawed arm on the far side
    "arm-near": dict(front=["te01", "te03"], back=["r-arm1", "r-arm2"], pivot=dict(front=(-10, -37), back=(12, -34)), parent="upper"),
    "spoon": dict(front=["te03"], back=["r-arm1"], pivot=dict(front=(-20, -31), back=(19, -29)), parent="arm-near"),
    "arm-far": dict(front=["te02", "te04"], back=["l-arm1", "l-arm2"], pivot=dict(front=(16, -39), back=(-19, -34)), parent="upper"),
    "claw": dict(front=["te04"], back=["l-arm1"], pivot=dict(front=(24, -35), back=(-24, -33)), parent="arm-far"),
    "legs": dict(front=["asi01", "asi02", "asi03", "asi04"], back=["l-foot", "r-foot1", "r-foot2", "r-foot3", "hip"], pivot=dict(front=(5, -1), back=(0, -1))),
    "tail": dict(front=["o01", "o02"], back=["tail1", "tail2"], pivot=dict(front=(5, -14), back=(-10, -8))),
    "tail-tip": dict(front=["o02"], back=["tail2"], pivot=dict(front=(21, -28), back=(-21, -22)), parent="tail"),
}
SWAPS = {"eyes": dict(front=("atama-overlay", {"open": "atama-eyes-open", "closed": "atama-eyes-closed"}))}

REST = {}
SHUT = {"eyes": "closed"}
def whiskers(a): return {"whisker-near": dict(turn=a), "whisker-far": dict(turn=a)}   # positive: the ends trail away from the foe
# the torso squashed onto the hips, with the head and arms carried down by what it loses
def squash(sy, head=0, arms=0):
    return {"torso": dict(sy=sy), "head": dict(d=head), "arm-near": dict(d=arms), "arm-far": dict(d=arms)}

# the collapse: legs folded to `legs` of their height, the torso sat down on them and squashed to `torso`,
# the head hung `head` lower still, both arms dropped and turned outward, the spoon tipped over toward the floor
def heap(legs, torso, head, arm, spoon):
    sit = 17 * (1 - legs)                     # how far the hips come down
    lose = 20 * (1 - torso)                   # how far the shoulders come down on top of that
    k = arm / 60.0                            # 0 standing .. 1 fully down
    return {"legs": dict(sy=legs), "upper": dict(d=sit, f=2 * (1 - legs)), "torso": dict(sy=torso), **SHUT,
            "head": dict(d=lose * 0.7 + head, f=head * 0.3),
            "arm-near": dict(front=dict(d=lose, turn=arm * 0.5), back=dict(d=lose + 3 * k)), "spoon": dict(turn=spoon),
            "arm-far": dict(d=lose, turn=-arm * 0.5), "claw": dict(turn=-arm * 0.6), "tail": dict(sy=1 - 0.4 * (1 - legs)),
            "tail-tip": dict(turn=-arm * 0.3),
            # the whiskers spread out flat to either side instead of hanging through the floor
            "whisker-near": dict(turn=-65 * k), "whisker-far": dict(turn=65 * k)}

WIND = {"all": dict(f=-4), **squash(0.93, 2, 1), "arm-near": dict(f=-4, d=-2), "spoon": dict(turn=-30), "arm-far": dict(d=1, f=-1),
        **whiskers(-12), "tail-tip": dict(turn=-10)}
JAB = {"all": dict(f=10), "head": dict(f=2), "arm-near": dict(f=5, d=1), "spoon": dict(turn=70), "arm-far": dict(f=-2),
       **whiskers(22), "tail-tip": dict(turn=14)}

MOVES = {
    "Attack": dict(length=52, what="draws its spoon back, lunges and jabs it at the foe", poses=[
        (0, REST), (3, {"all": dict(f=-2), "arm-near": dict(f=-2, d=-1), "spoon": dict(turn=-12)}),
        (6, WIND), (14, {**WIND, "all": dict(f=-5), "spoon": dict(turn=-40)}),
        (17, {"all": dict(f=3), "arm-near": dict(f=1), "spoon": dict(turn=20), **whiskers(12)}),
        (20, JAB), (23, {**JAB, "all": dict(f=11), "arm-near": dict(f=6, d=1)}), (29, {**JAB, "all": dict(f=10), "spoon": dict(turn=60), **whiskers(6)}),
        (34, {"all": dict(f=6), "arm-near": dict(f=2), "spoon": dict(turn=25), **whiskers(-8)}),
        (39, {"all": dict(f=2), **squash(0.96, 1, 0), "spoon": dict(turn=8)}), (44, REST)]),
    "Hit": dict(length=30, what="is knocked back, eyes shut, arms and whiskers thrown up, then steadies", poses=[
        (0, REST),
        (2, {"all": dict(f=-5), **SHUT, **squash(0.95, 1, 0), "head": dict(f=-2, d=1), "arm-near": dict(turn=-10), "arm-far": dict(turn=10), **whiskers(-20), "tail-tip": dict(turn=12)}),
        (5, {"all": dict(f=-9), **SHUT, **squash(0.9, 3, 1), "head": dict(f=-3, d=3), "arm-near": dict(turn=-18, d=1), "spoon": dict(turn=-20), "arm-far": dict(turn=18, d=1), **whiskers(-32), "tail-tip": dict(turn=20)}),
        (9, {"all": dict(f=-7), **SHUT, **squash(0.95, 1, 0), "head": dict(f=-2, d=1), "arm-near": dict(turn=-10), "spoon": dict(turn=-10), "arm-far": dict(turn=10), **whiskers(-14), "tail-tip": dict(turn=8)}),
        (13, {"all": dict(f=-8), **SHUT, **squash(0.92, 2, 1), "head": dict(f=-2, d=2), "arm-near": dict(turn=-14, d=1), "spoon": dict(turn=-14), "arm-far": dict(turn=14, d=1), **whiskers(-22), "tail-tip": dict(turn=12)}),
        (18, {"all": dict(f=-4), **SHUT, "arm-near": dict(turn=-5), "arm-far": dict(turn=5), **whiskers(8)}),
        (22, {"all": dict(f=-1), **whiskers(-4)}), (25, REST)]),
    "Faint": dict(length=60, what="sways, its legs give way and it sinks into a heap, head and spoon dropping to the floor", poses=[
        (0, REST), (4, {"all": dict(f=-2), **SHUT, **squash(0.97, 1, 0)}),
        (10, {"upper": dict(f=2), **SHUT, "head": dict(d=2, f=1), **whiskers(-10)}),
        (16, {"upper": dict(f=-2), **SHUT, "head": dict(d=1), "arm-near": dict(d=2), "arm-far": dict(d=2), "spoon": dict(turn=15), **whiskers(10)}),
        (22, heap(0.8, 0.95, 2, 12, 20)), (25, heap(0.6, 0.85, 5, 30, 45)), (28, heap(0.42, 0.62, 10, 50, 70)),
        (32, heap(0.42, 0.72, 12, 60, 90)), (38, heap(0.42, 0.7, 14, 60, 90))]),
}
