SPRITE = "black2-white2/0158-totodile.spu"
# Totodile: a small crocodile that bites everything. It attacks with a lunge and a snap of its jaws,
# flinches back when struck, and topples onto its back.
GROUPS = {
    # everything above the feet: squashes and slides as one
    "upper": dict(front=["body-a", "head-a", "hand-l-a", "hand-r-a", "tail-a"],
                  back=["body", "body-t", "atama", "hand-r", "hand-l", "o", "o-t"],
                  pivot=dict(front=(0, -4), back=(1, -4))),
    "head": dict(front=["head-a"], back=["atama"], pivot=dict(front=(-2, -15), back=(5, -20)), parent="upper"),
    "arm-r": dict(front=["hand-r-a"], back=["hand-r"], pivot=dict(front=(-6, -17), back=(8, -17)), parent="upper"),
    "arm-l": dict(front=["hand-l-a"], back=["hand-l"], pivot=dict(front=(3, -18), back=(-4, -22)), parent="upper"),
    "tail": dict(front=["tail-a"], back=["o", "o-t"], pivot=dict(front=(4, -10), back=(-3, -9)), parent="upper"),
}
# the rest pose has the mouth wide open; the sprite also has a head with the jaws shut (drawn 5 right and
# 8 down of the open one in the front view, so the head is slid back by that when it is shown)
SWAPS = {
    "mouth": dict(front=("head-a", {"open": "head-a", "shut": "image-8"}), back=("atama", {"open": "atama", "shut": "atama-2"})),
    "eyes": dict(front=("head-a-overlay", {"open": "head-a-eyes-open", "closed": "head-a-eyes-closed",
                                           "open-shut": "image-8-eyes-open", "closed-shut": "image-8-eyes-closed"}),
                 back=("atama-overlay", {"open": "atama-eyes-open", "closed": "atama-eyes-closed",
                                         "open-shut": "atama-2-eyes-open", "closed-shut": "atama-2-eyes-closed"})),
}

def head(f=0, d=0, shut=False, eyes="open"):
    """The head slid f toward the foe and d down, jaws open or shut, eyes open or closed. In the front view the
    chest under the jaw is not drawn (two dark bars show if the head leaves it), so there the head only sinks."""
    fd = dict(d=max(d, 0))
    if not shut: return {"head": dict(front=fd, back=dict(f=f, d=d)), "mouth": "open", "eyes": eyes}
    return {"head": dict(front=dict(fd, x=-5, y=-8), back=dict(f=f, d=d)), "mouth": "shut", "eyes": eyes + "-shut"}
def arms(a, b=None): return {"arm-r": dict(turn=a), "arm-l": dict(turn=a if b is None else b)}
def tail(a): return {"tail": dict(turn=a)}
REST = {}
def lay(up=0, a=-40, t=60):
    """On its back, snout in the air: the whole body a quarter turn away from the foe, lifted onto its back."""
    return {"all": dict(front=dict(turn=-90, d=-11 + up, f=-2), back=dict(turn=-90, d=-10 + up, f=-2)), **head(eyes="closed"), **arms(a), **tail(t)}

MOVES = {
    "Attack": dict(length=48, what="crouches with its jaws shut, springs forward mouth wide and snaps them shut", poses=[
        (0, REST), (3, {"upper": dict(sy=0.93), **arms(-10), **tail(8)}),
        (6, {"all": dict(f=-3), "upper": dict(sy=0.87), **head(d=3, shut=True), **arms(-25), **tail(18)}),
        (13, {"all": dict(f=-4), "upper": dict(sy=0.84), **head(d=3, shut=True), **arms(-32), **tail(24)}),
        (17, {"all": dict(f=5, d=-3), "upper": dict(sy=1.05), **head(f=2, d=-1), **arms(15), **tail(-10)}),
        (20, {"all": dict(f=12, d=-4), "upper": dict(sy=1.04), **head(f=3, d=-2), **arms(28), **tail(-18)}),
        (23, {"all": dict(f=13), "upper": dict(sy=0.92), **head(f=3, d=3, shut=True), **arms(10), **tail(-6)}),
        (29, {"all": dict(f=12), "upper": dict(sy=0.95), **head(f=2, d=3, shut=True), **arms(5)}),
        (33, {"all": dict(f=6, d=-2), **head(), **arms(-10), **tail(8)}),
        (38, {"all": dict(f=2), "upper": dict(sy=0.95)}), (42, REST)]),
    "Hit": dict(length=28, what="knocked back with a yelp, eyes shut, arms thrown up", poses=[
        (0, REST), (2, {"all": dict(f=-4), "upper": dict(sy=0.95), **head(f=-2, d=-1, eyes="closed"), **arms(-30), **tail(15)}),
        (5, {"all": dict(f=-7), "upper": dict(sy=0.92), **head(f=-3, d=-1, eyes="closed"), **arms(-45), **tail(25)}),
        (9, {"all": dict(f=-5), **head(f=-1, eyes="closed"), **arms(-25), **tail(10)}),
        (13, {"all": dict(f=-6), "upper": dict(sy=0.96), **head(f=-2, eyes="closed"), **arms(-35), **tail(18)}),
        (18, {"all": dict(f=-3), **head(eyes="closed"), **arms(-12)}), (23, REST)]),
    "Faint": dict(length=58, what="wobbles, then topples onto its back and lies still, snout in the air", poses=[
        (0, REST), (5, {**head(f=-1, d=1, eyes="closed"), **arms(10)}),
        (11, {"all": dict(f=1), "upper": dict(sy=0.96), **head(f=2, d=2, eyes="closed"), **arms(20), **tail(-10)}),
        (18, {"all": dict(f=-2), "upper": dict(sy=0.93), **head(f=-2, d=1, eyes="closed"), **arms(-20), **tail(-5)}),
        (24, {"all": dict(turn=-30, d=-2, f=-2), **head(eyes="closed"), **arms(-35), **tail(20)}),
        (27, {"all": dict(front=dict(turn=-62, d=-7, f=-2), back=dict(turn=-62, d=-5, f=-2)), **head(eyes="closed"), **arms(-45), **tail(40)}),
        (30, lay(0, -50)), (33, lay(-3, -30)), (36, lay(0, -45)), (39, lay(-1)), (42, lay())]),
}
