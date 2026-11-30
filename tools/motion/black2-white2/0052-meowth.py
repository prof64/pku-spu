SPRITE = "black2-white2/0052-meowth.spu"
# Meowth: a cat on two legs. It springs and scratches with a paw, is knocked back with its eyes shut,
# and wobbles, then falls flat on its face.
GROUPS = {
    # everything above the legs; the legs ("asi") stay with "all" so the feet keep the floor
    "upper": dict(front=["dou", "atama", "hige01", "hige02", "ude01", "ude02", "sippo"],
                  back=["body", "atama", "hige-l", "hige-r", "ude-r", "ude-l", "o"],
                  pivot=dict(front=(3, -10), back=(-3, -10))),
    "head": dict(front=["atama", "hige01", "hige02"], back=["atama", "hige-l", "hige-r"],
                 pivot=dict(front=(3, -22), back=(-1, -21)), parent="upper"),
    # the scratching paw: the one the Idle already swipes with
    "paw": dict(front=["ude01"], back=["ude-r"], pivot=dict(front=(6, -22), back=(1, -20)), parent="upper"),
    "arm": dict(front=["ude02"], back=["ude-l"], pivot=dict(front=(0, -19), back=(-3, -19)), parent="upper"),
    "tail": dict(front=["sippo"], back=["o"], pivot=dict(front=(8, -12), back=(-4, -10)), parent="upper"),
}
SWAPS = {
    "claw": dict(front=("ude01", {"rest": "ude01", "up": "ude01", "swipe": "ude01-2", "through": "ude01-3"}),
                 back=("ude-r", {"rest": "ude-r", "up": "ude-r-2", "swipe": "ude-r-3", "through": "ude-r-3"})),
    "mouth": dict(front=("atama", {"open": "atama", "shut": "atama-2"})),
    "eyes": dict(front=("atama-overlay", {"open": "atama-eyes-open", "closed": "atama-eyes-closed"})),
}
REST = {}
SHUT = {"eyes": "closed", "mouth": "shut"}
def paw(front, back): return {"paw": dict(front=front, back=back)}
def flung(k):     # both paws thrown up and back, slid rather than turned (they are too small to turn cleanly)
    return {"paw": dict(f=-k, d=-k), "arm": dict(f=-k, d=-k - 1)}
# lying on its back: the whole body a quarter turn away from the foe; the tail is flung up and over as it
# falls and ends limp along the floor past the feet
def down(lift, tf=130, tb=-110):
    return {"all": dict(turn=-90, d=lift, f=-2), **SHUT, "tail": dict(front=dict(rot=tf), back=dict(rot=tb)),
            "paw": dict(turn=-20), "arm": dict(turn=-20)}

MOVES = {
    "Attack": dict(length=48, what="crouches with a paw raised, springs forward and scratches, hops back", poses=[
        (0, REST),
        (3, {"all": dict(sy=0.96), "upper": dict(d=1), "mouth": "shut", "claw": "up", **paw(dict(d=-2), dict(d=-1))}),
        (6, {"all": dict(f=-2, sy=0.9), "upper": dict(d=3), "mouth": "shut", "claw": "up", **paw(dict(d=-6, f=-1), dict(d=-3, f=-1)), "tail": dict(turn=12)}),
        (10, {"all": dict(f=-3, sy=0.87), "upper": dict(d=4), "mouth": "shut", "claw": "up", **paw(dict(d=-8, f=-2), dict(d=-4, f=-2)), "tail": dict(turn=18)}),
        (15, {"all": dict(f=5, d=-5, sy=1.06), "claw": "swipe", "head": dict(f=1), **paw(dict(f=2, d=-3), dict(f=2, d=-2)), "tail": dict(turn=-8)}),
        (18, {"all": dict(f=11, d=-4), "claw": "through", "head": dict(f=1), **paw(dict(f=4, d=1), dict(f=3, d=1)), "tail": dict(turn=-12)}),
        (21, {"all": dict(f=12, sy=0.9), "upper": dict(d=2), "claw": "through", **paw(dict(f=4, d=2), dict(f=3, d=2)), "tail": dict(turn=15)}),
        (27, {"all": dict(f=12, sy=0.96), "claw": "through", **paw(dict(f=4, d=2), dict(f=3, d=2)), "tail": dict(turn=8)}),
        (31, {"all": dict(f=6, d=-3), "mouth": "shut"}),
        (35, {"all": dict(sy=0.94), "upper": dict(d=1), "mouth": "shut"}),
        (39, REST)]),
    "Hit": dict(length=28, what="knocked back with its eyes shut, paws thrown up", poses=[
        (0, REST),
        (2, {"all": dict(f=-4), "head": dict(f=-2, d=-1), **SHUT, **flung(2), "tail": dict(turn=15)}),
        (5, {"all": dict(f=-7, sy=0.95), "head": dict(f=-3, d=-1), **SHUT, **flung(3), "tail": dict(turn=25)}),
        (9, {"all": dict(f=-6), "head": dict(f=-2), **SHUT, **flung(2), "tail": dict(turn=15)}),
        (13, {"all": dict(f=-6, sy=0.96), "head": dict(f=-3), **SHUT, **flung(3), "tail": dict(turn=20)}),
        (17, {"all": dict(f=-3), "head": dict(f=-1), "mouth": "shut", **flung(1), "tail": dict(turn=8)}),
        (22, REST)]),
    "Faint": dict(length=58, what="wobbles, sags and falls over backward, flat on the floor", poses=[
        (0, REST),
        (4, {"all": dict(f=-2), "head": dict(f=-2), **SHUT, **flung(1)}),
        (10, {"all": dict(f=1), "head": dict(f=2, d=1), **SHUT, "tail": dict(turn=-8)}),
        (16, {"all": dict(f=-1, sy=0.94), "head": dict(f=-2, d=1), "upper": dict(d=1), **SHUT, "tail": dict(turn=-14)}),
        (22, {"all": dict(sy=0.88), "head": dict(f=-3, d=2), "upper": dict(d=3), **SHUT, "tail": dict(turn=-20)}),
        (27, {"all": dict(turn=-35, d=-6, f=-1), **SHUT, "tail": dict(front=dict(rot=-65), back=dict(rot=65)), **flung(1)}),
        (30, {"all": dict(turn=-70, d=-12, f=-2), **SHUT, "tail": dict(front=dict(rot=-160), back=dict(rot=160)), **flung(1)}),
        (33, down(-14)), (36, down(-16)), (40, down(-14))]),
}
