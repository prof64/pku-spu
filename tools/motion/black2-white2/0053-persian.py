SPRITE = "black2-white2/0053-persian.spu"
# Persian: a long cat on four legs. It crouches and pounces, flinches back with its eyes shut, and its legs
# give way: it sinks to its belly, legs splayed, head on the floor.
GROUPS = {
    # the trunk; head, tail and all four legs hang from it
    "body": dict(front=["karada"], back=["body"], pivot=dict(front=(0, -20), back=(0, -18))),
    "head": dict(front=["atanma", "hige01", "hige02"], back=["head", "ear-l", "ear-r", "hige-l", "hige-r"],
                 pivot=dict(front=(-10, -38), back=(14, -36)), parent="body"),
    "tail": dict(front=["o"], back=["tail"], pivot=dict(front=(11, -26), back=(-9, -33)), parent="body"),
    # legs turn about the hip or shoulder, each with its paw
    "hind-a": dict(front=["asi01", "foot01"], back=["leg-br", "foot-br"], pivot=dict(front=(13, -27), back=(-3, -28)), parent="body"),
    "hind-b": dict(front=["asi02", "foot02"], back=["leg-bl", "foot-bl"], pivot=dict(front=(7, -22), back=(-12, -30)), parent="body"),
    "fore-a": dict(front=["asi03", "foot03"], back=["foot-f"], pivot=dict(front=(-7, -26), back=(12, -14)), parent="body"),
    "fore-b": dict(front=["asi04", "foot04"], back=[], pivot=dict(front=(-14, -27), back=(12, -14)), parent="body"),
}
SWAPS = {"eyes": dict(front=("atanma-overlay", {"open": "atanma-eyes-open", "closed": "atanma-eyes-closed"}))}
REST = {}
SHUT = {"eyes": "closed"}

# its legs giving way: the trunk drops by `drop`, the fore legs slide out toward the foe and the hind legs away
# (each turned `ang` about its hip and shortened), the head sinks `head` further, the tail droops
def sag(drop, ang, sy, head, hf, tail):
    df, db = drop
    return {"body": dict(front=dict(d=df), back=dict(d=db)),
            "fore-a": dict(front=dict(turn=-ang, sy=sy), back=dict(d=-db)),      # the back view's fore paws stay on the floor, under the chest
            "fore-b": dict(turn=-ang * 0.85, sy=sy),
            "hind-a": dict(turn=ang, sy=sy),
            # the far hind leg is drawn higher up the screen: lifted in the front view so its paw stays on the floor
            "hind-b": dict(front=dict(turn=ang, sy=sy, d=-ang / 14), back=dict(turn=ang * 0.85, sy=sy)),
            "head": dict(d=head, f=hf), "tail": dict(front=dict(turn=tail[0]), back=dict(turn=tail[1])), **SHUT}

MOVES = {
    "Attack": dict(length=52, what="crouches low, pounces forward and lands on the foe, springs back", poses=[
        (0, REST),
        (3, {"all": dict(sy=0.95), "head": dict(d=1)}),
        (6, {"all": dict(f=-2, sy=0.88), "head": dict(d=3, f=1), "tail": dict(turn=10)}),
        (13, {"all": dict(f=-3, sy=0.84), "head": dict(d=4, f=1), "tail": dict(turn=16)}),
        (17, {"all": dict(f=4, d=-6, turn=-10, sy=1.04), "tail": dict(turn=-12)}),
        (20, {"all": dict(f=11, d=-8, turn=-4), "head": dict(f=1), "tail": dict(turn=-16)}),
        (23, {"all": dict(f=13, sy=0.9), "head": dict(f=2, d=2), "tail": dict(turn=12)}),
        (29, {"all": dict(f=13, sy=0.95), "head": dict(f=1, d=1), "tail": dict(turn=6)}),
        (33, {"all": dict(f=6, d=-4), "tail": dict(turn=-6)}),
        (38, {"all": dict(sy=0.94), "head": dict(d=1)}),
        (42, REST)]),
    "Hit": dict(length=30, what="jolts back, head thrown up and eyes shut", poses=[
        (0, REST),
        (2, {"all": dict(f=-4, turn=-9), "head": dict(f=-2, d=-2), **SHUT, "tail": dict(turn=14)}),
        (5, {"all": dict(f=-7, sy=0.95), "head": dict(f=-4, d=-2), **SHUT, "tail": dict(turn=22)}),
        (9, {"all": dict(f=-6), "head": dict(f=-3, d=-1), **SHUT, "tail": dict(turn=14)}),
        (13, {"all": dict(f=-6, sy=0.96), "head": dict(f=-4, d=-1), **SHUT, "tail": dict(turn=18)}),
        (18, {"all": dict(f=-3), "head": dict(f=-1), "tail": dict(turn=6)}),
        (23, REST)]),
    "Faint": dict(length=60, what="staggers, its legs slide out from under it, and it sinks to its belly with its head on the floor", poses=[
        (0, REST),
        (5, {"all": dict(f=-2), "head": dict(d=2), **SHUT, "tail": dict(turn=-6)}),
        (11, {"all": dict(f=1), "head": dict(d=4, f=1), **SHUT, "tail": dict(turn=-10)}),
        (18, sag((5, 4), 25, 0.92, 4, 1, (-12, -6))),
        (24, sag((11, 9), 50, 0.86, 6, 2, (-18, -10))),
        (29, sag((19, 15), 82, 0.8, 13, 4, (-28, -16))),
        (32, sag((17, 13), 76, 0.8, 11, 4, (-22, -12))),
        (36, sag((18, 14), 80, 0.8, 13, 4, (-25, -15)))]),
}
