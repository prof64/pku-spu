SPRITE = "black2-white2/0069-bellsprout.spu"
# Bellsprout: a bulb head on a thin stem, two leaves, root feet. It whips its head forward on the stem,
# is bent back when struck, and topples over backward with its stem gone limp.
GROUPS = {
    # everything above the roots and the lower stem: bends about the middle of the stem
    "upper": dict(front=["body2", "head", "mouse", "hand-l", "hand-r"],
                  back=["body01", "head01", "mouse01", "l-arm01", "r-arm01"],
                  pivot=dict(front=(-3, -18), back=(-7, -26))),
    "head": dict(front=["head", "mouse"], back=["head01", "mouse01"],
                 pivot=dict(front=(3, -30), back=(-8, -37)), parent="upper"),
    "leaf-a": dict(front=["hand-l"], back=["l-arm01"], pivot=dict(front=(0, -20), back=(-9, -28)), parent="upper"),
    "leaf-b": dict(front=["hand-r"], back=["r-arm01"], pivot=dict(front=(3, -22), back=(-4, -26)), parent="upper"),
}
SWAPS = {"eyes": dict(front=("head-overlay", {"open": "head-eyes-open", "closed": "head-eyes-closed"}))}

def P(up=0, head=0, la=0, lb=0, shut=False, **all_):
    """The stem bent `up` degrees toward the foe, the head tilted `head` in all (it does not turn with the stem)."""
    p = {"upper": dict(turn=up), "head": dict(turn=head - up), "leaf-a": dict(turn=la), "leaf-b": dict(turn=lb)}
    if all_: p["all"] = dict(**all_)
    if shut: p["eyes"] = "closed"
    return p

def down(front, back):
    # on its back: everything turned a quarter away from the foe, the stem sagging so the head rests on the
    # floor, the leaves gone limp along the ground. Each view is its own drawing: (lift, f, stem, leaf a, leaf b)
    def one(lift, f, up, la, lb):
        return {"all": dict(turn=-90, d=lift, f=f), "upper": dict(turn=up), "head": dict(turn=-up),
                "leaf-a": dict(turn=la), "leaf-b": dict(turn=lb)}
    F, B = one(*front), one(*back)
    return {**{k: dict(front=F[k], back=B[k]) for k in F}, "eyes": "closed"}

MOVES = {
    "Attack": dict(length=52, what="bends its stem back, then whips its head forward at the foe", poses=[
        (0, {}), (3, P(-12, -5, 6, 6, sy=0.95)), (7, P(-28, -12, 12, 12, sy=0.9)), (13, P(-34, -15, 8, 8, sy=0.88)),
        (17, P(15, 10, -15, -15, f=4, d=-2)), (20, P(48, 25, -25, -25, f=9, d=-1)), (23, P(56, 30, -12, -12, f=10)),
        (28, P(34, 12, 5, 5, f=8)), (33, P(10, 0, 8, 8, f=4)), (38, P(-8, -4, 0, 0, f=1)), (43, P(3, 0)), (47, {})]),
    "Hit": dict(length=28, what="its stem is bent back, eyes shut, and springs upright again", poses=[
        (0, {}), (2, P(-25, -15, 18, 18, shut=True, f=-3)), (5, P(-38, -22, 25, 25, shut=True, f=-5)),
        (9, P(-28, -15, 12, 12, shut=True, f=-4)), (13, P(-33, -18, 16, 16, shut=True, f=-4)),
        (17, P(-15, -8, 5, 5, f=-2)), (21, P(5, 2, -4, -4)), (24, {})]),
    "Faint": dict(length=58, what="sways, wilts, and topples over backward to lie flat", poses=[
        (0, {}), (4, P(-10, -6, shut=True)), (9, P(12, 10, shut=True)), (15, P(-16, -12, 6, 6, shut=True)),
        (21, P(-30, -30, 14, 14, shut=True, sy=0.94)),
        (26, P(-22, -30, 20, 20, shut=True, turn=-30, d=-5, f=2)),
        (30, P(-18, -60, 20, 20, shut=True, turn=-62, d=-7, f=6)),
        (33, down((-14, 6, -33, -20, -30), (-19, 8, -45, -15, 10))),
        (36, down((-16, 6, -24, -35, -40), (-21, 8, -34, -30, 20))),
        (39, down((-14, 6, -33, -30, -50), (-19, 8, -45, -45, 15)))]),
}
