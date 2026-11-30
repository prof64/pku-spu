SPRITE = "black2-white2/0065-alakazam.spu"
# Alakazam: stands with a spoon raised in each hand. It rears back and swings both spoons down at the foe on a lunge,
# is knocked back with its eyes shut, and when it faints its legs give way and it sinks into a heap, spoons dropping.
GROUPS = {
    # everything above the hips: slides as one
    "upper": dict(front=["body", "head", "hige-l", "hige-r", "hand-l", "hand-r", "arm-l", "arm-r"],
                  back=["body", "sholder-l", "sholder-r", "head", "hige-l", "hige-r", "hand-l", "hand-r", "arm-l", "arm-r"],
                  pivot=dict(front=(-2, -22), back=(-3, -22))),
    "torso": dict(front=["body"], back=["body", "sholder-l", "sholder-r"], pivot=dict(front=(-2, -22), back=(-3, -22)), parent="upper"),
    "head": dict(front=["head", "hige-l", "hige-r"], back=["head", "hige-l", "hige-r"], pivot=dict(front=(-2, -36), back=(0, -38)), parent="upper"),
    # the whisker on the foe's side and the other one (they swap screen sides between the views)
    "whisker-near": dict(front=["hige-l"], back=["hige-r"], pivot=dict(front=(-9, -37), back=(7, -37)), parent="head"),
    "whisker-far": dict(front=["hige-r"], back=["hige-l"], pivot=dict(front=(-3, -36), back=(-10, -33)), parent="head"),
    # each arm from the shoulder, and its forearm with the hand and spoon from the elbow
    "arm-near": dict(front=["hand-l", "arm-l"], back=["hand-r", "arm-r"], pivot=dict(front=(-13, -44), back=(11, -39)), parent="upper"),
    "fore-near": dict(front=["hand-l"], back=["hand-r"], pivot=dict(front=(-21, -36), back=(20, -36)), parent="arm-near"),
    "arm-far": dict(front=["hand-r", "arm-r"], back=["hand-l", "arm-l"], pivot=dict(front=(12, -40), back=(-17, -39)), parent="upper"),
    "fore-far": dict(front=["hand-r"], back=["hand-l"], pivot=dict(front=(21, -34), back=(-22, -39)), parent="arm-far"),
    "legs": dict(front=["leg-l", "leg-r", "foot-l", "foot-r"], back=["leg-l", "leg-r", "foot-l", "foot-r"], pivot=dict(front=(0, -1), back=(0, -1))),
}
SWAPS = {"eyes": dict(front=("head-overlay", {"open": "head-eyes-open", "closed": "head-eyes-closed"}))}

REST = {}
SHUT = {"eyes": "closed"}
def whiskers(a): return {"whisker-near": dict(turn=a), "whisker-far": dict(turn=a)}   # positive: the ends trail away from the foe
def spoons(near, far=None): return {"fore-near": dict(turn=near), "fore-far": dict(turn=near if far is None else far)}   # positive: swung toward the foe
# the torso squashed onto the hips, with the head and arms carried down by what it loses
def squash(sy, head=0, arms=0):
    return {"torso": dict(sy=sy), "head": dict(d=head), "arm-near": dict(d=arms), "arm-far": dict(d=arms)}

# the collapse: legs folded to `legs` of their height, the torso sat down on them and squashed to `torso`, the head
# hung `head` lower still, and (k from 0 to 1) the forearms fallen outward to lie on the floor, whiskers spread flat
def heap(legs, torso, head, k):
    sit = 22 * (1 - legs)
    lose = 26 * (1 - torso)
    return {"legs": dict(sy=legs), "upper": dict(d=sit, f=2 * (1 - legs)), "torso": dict(sy=torso), **SHUT,
            "head": dict(d=lose * 0.7 + head, f=head * 0.2),
            "arm-near": dict(d=lose + 4 * k), "arm-far": dict(d=lose + 4 * k),
            "fore-near": dict(front=dict(turn=60 * k), back=dict(turn=65 * k)),
            "fore-far": dict(front=dict(turn=-80 * k), back=dict(turn=-74 * k)),
            "whisker-near": dict(turn=-45 * k), "whisker-far": dict(front=dict(turn=45 * k), back=dict(turn=35 * k))}

WIND = {"all": dict(f=-4), **squash(0.94, 2, 1), **spoons(-25, -20), **whiskers(-10)}
SWING = {"all": dict(f=10), "head": dict(f=2, d=1), "arm-near": dict(f=2, d=1), "arm-far": dict(f=2, d=1), **spoons(60, 18), **whiskers(18)}

MOVES = {
    "Attack": dict(length=54, what="rears back with both spoons, lunges and swings them down at the foe", poses=[
        (0, REST), (3, {"all": dict(f=-2), **spoons(-10)}),
        (6, WIND), (14, {**WIND, "all": dict(f=-5), **spoons(-32, -26)}),
        (17, {"all": dict(f=3), **spoons(15, 0), **whiskers(10)}),
        (20, SWING), (23, {**SWING, "all": dict(f=11), **spoons(68, 22)}), (30, {**SWING, **whiskers(5)}),
        (35, {"all": dict(f=6), **spoons(28, 10), **whiskers(-8)}),
        (40, {"all": dict(f=2), **squash(0.97, 1, 0), **spoons(8)}), (45, REST)]),
    "Hit": dict(length=30, what="is knocked back, eyes shut, spoons and whiskers thrown back, then steadies", poses=[
        (0, REST),
        (2, {"all": dict(f=-5), **SHUT, **squash(0.95, 1, 0), "head": dict(f=-2, d=1), **spoons(-12), **whiskers(-18)}),
        (5, {"all": dict(f=-9), **SHUT, **squash(0.9, 3, 1), "head": dict(f=-3, d=3), **spoons(-24), **whiskers(-30)}),
        (9, {"all": dict(f=-7), **SHUT, **squash(0.95, 1, 0), "head": dict(f=-2, d=1), **spoons(-12), **whiskers(-12)}),
        (13, {"all": dict(f=-8), **SHUT, **squash(0.92, 2, 1), "head": dict(f=-2, d=2), **spoons(-18), **whiskers(-20)}),
        (18, {"all": dict(f=-4), **SHUT, **spoons(-6), **whiskers(8)}),
        (22, {"all": dict(f=-1), **whiskers(-4)}), (25, REST)]),
    "Faint": dict(length=60, what="sways, its legs give way and it sinks into a heap, head and both spoons dropping to the floor", poses=[
        (0, REST), (4, {"all": dict(f=-2), **SHUT, **squash(0.97, 1, 0)}),
        (10, {"upper": dict(f=2), **SHUT, "head": dict(d=2, f=1), **spoons(8), **whiskers(-10)}),
        (16, {"upper": dict(f=-2), **SHUT, "head": dict(d=1), "arm-near": dict(d=2), "arm-far": dict(d=2), **spoons(-10), **whiskers(10)}),
        (22, heap(0.8, 0.95, 2, 0.2)), (25, heap(0.6, 0.85, 5, 0.5)), (28, heap(0.42, 0.62, 10, 0.8)),
        (32, heap(0.42, 0.7, 7, 1)), (38, heap(0.42, 0.66, 8, 1))]),
}
