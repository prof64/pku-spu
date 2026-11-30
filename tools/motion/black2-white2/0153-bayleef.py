SPRITE = "black2-white2/0153-bayleef.spu"
# Bayleef: a four-legged dinosaur with a short neck and a long head leaf. It rears its head back and rams
# forward head first, is knocked back with its head thrown up, and sinks down with its head on the floor.
GROUPS = {
    # everything above the feet: squashes and slides as one, about the feet
    "upper": dict(front=["body01", "tail01", "neak01", "head01", "parts01"], back=["body01", "tail01", "neak01", "head01", "parts01"],
                  pivot=dict(front=(-3, -1), back=(0, -1))),
    "legs": dict(front=["pl-leg01", "pr-leg01", "bl-leg01"], back=["br-leg01", "bl-leg01", "pr-leg01"],
                 pivot=dict(front=(-3, -1), back=(0, -1))),
    "neck": dict(front=["neak01"], back=["neak01"],
                 pivot=dict(front=(-5, -27), back=(5, -27)), parent="upper"),
    "head": dict(front=["head01", "parts01"], back=["head01", "parts01"], pivot=dict(front=(-6, -33), back=(11, -33)), parent="upper"),
    "leaf": dict(front=["parts01"], back=["parts01"], pivot=dict(front=(-16, -51), back=(20, -50)), parent="head"),
    "tail": dict(front=["tail01"], back=["tail01"], pivot=dict(front=(9, -18), back=(-10, -18)), parent="upper"),
}
SWAPS = {"eyes": dict(front=("head01-overlay", {"open": "head01-eyes-open", "closed": "head01-eyes-closed"}),
                      back=("head01-overlay", {"open": "head01-eyes-open", "closed": "head01-eyes-closed"}))}

REST = {}
SHUT = {"eyes": "closed"}
# The neck leans about its base; the head rides the neck's tip without turning (a turned head loses its
# pixels): it is slid to where the tip goes. hf, hd: the head further toward the foe and further down,
# one number or (front, back). la: the leaf's swing. hs: the head's own stretch. nd: the neck lowered
# behind the head in the front view, where it lies down.
import math
TIP = (6, -13)          # the neck's tip from its base, in both views
def neck(a, la=0, hf=0, hd=0, hs=1.0, nd=0):
    per = {}
    for i, (view, side) in enumerate((("front", -1), ("back", 1))):
        th = math.radians(side * a); c, s_ = math.cos(th), math.sin(th)
        f = hf[i] if isinstance(hf, tuple) else hf; d = hd[i] if isinstance(hd, tuple) else hd
        per[view] = dict(x=TIP[0] * c - TIP[1] * s_ - TIP[0] + side * f, y=TIP[0] * s_ + TIP[1] * c - TIP[1] + d, sy=hs)
    return {"neck": dict(front=dict(turn=a, y=nd), back=dict(turn=a)), "head": per, "leaf": dict(turn=la)}
def tail(a): return {"tail": dict(turn=a)}

MOVES = {
    "Attack": dict(length=52, what="crouches with its head drawn back, then rams forward head first", poses=[
        (0, REST), (3, {"upper": dict(sy=0.96), **neck(-6, 8)}),
        (7, {"all": dict(f=-3), "upper": dict(sy=0.9), **neck(-15, 15), **tail(10)}),
        (14, {"all": dict(f=-4), "upper": dict(sy=0.86), **neck(-20, 20), **tail(14)}),
        (17, {"all": dict(f=4, d=-2), "upper": dict(sy=1.04), **neck(0, -10)}),
        (20, {"all": dict(f=11, d=-3), "upper": dict(sy=1.02), **neck(20, -25, 2, 2), **tail(-15)}),
        (23, {"all": dict(f=13), "upper": dict(sy=0.92), **neck(30, -15, 4, 4), **tail(-20)}),
        (26, {"all": dict(f=13), "upper": dict(sy=0.94), **neck(26, 25, 3, 3), **tail(-12)}),
        (31, {"all": dict(f=12), "upper": dict(sy=0.96), **neck(20, 12, 2, 2), **tail(-8)}),
        (35, {"all": dict(f=6, d=-2), **neck(8, 0)}),
        (40, {"upper": dict(sy=0.96), **neck(-4, -8)}), (45, REST)]),
    "Hit": dict(length=28, what="knocked back, head thrown up and eyes shut", poses=[
        (0, REST), (2, {"all": dict(f=-4, d=-1), "upper": dict(sy=0.95), **neck(-10, 20), **SHUT, **tail(-12)}),
        (5, {"all": dict(f=-8), "upper": dict(sy=0.91), **neck(-18, 35), **SHUT, **tail(-20)}),
        (9, {"all": dict(f=-6), "upper": dict(sy=0.95), **neck(-10, 12), **SHUT, **tail(-8)}),
        (13, {"all": dict(f=-7), "upper": dict(sy=0.93), **neck(-13, -12), **SHUT, **tail(-12)}),
        (18, {"all": dict(f=-3), **neck(-4, -6)}), (23, REST)]),
    "Faint": dict(length=60, what="sways, its legs fold, and it sinks down with its head on the floor", poses=[
        (0, REST), (5, {"upper": dict(sy=0.97), **neck(-8, -12), **SHUT}),
        (11, {"upper": dict(sy=0.98), **neck(8, 12), **SHUT}),
        (18, {"upper": dict(sy=0.94, d=1), **neck(-12, -20), **SHUT}),
        (25, {"upper": dict(sy=0.9, d=2), "legs": dict(sy=0.8), **neck(20, 15, 0, 3, 1.1), **SHUT}),
        (28, {"upper": dict(sy=0.85, d=4), "legs": dict(sy=0.6), **neck(55, 25, (0, 5), (10, 4), 1.15), **SHUT}),
        (31, {"upper": dict(sy=0.8, d=4), "legs": dict(sy=0.5), **neck(90, 20, (0, 10), (21, 3), 1.2, 7), **SHUT, **tail(-25)}),
        (35, {"upper": dict(sy=0.86, d=3), "legs": dict(sy=0.5), **neck(90, 5, (0, 10), (18, 1), 1.15, 7), **SHUT, **tail(-15)}),
        (39, {"upper": dict(sy=0.82, d=4), "legs": dict(sy=0.5), **neck(90, -8, (0, 10), (20, 2), 1.2, 7), **SHUT, **tail(-30)}),
        (47, {"upper": dict(sy=0.82, d=4), "legs": dict(sy=0.5), **neck(90, -14, (0, 10), (20, 2), 1.2, 7), **SHUT, **tail(-35)})]),
}
