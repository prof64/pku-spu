SPRITE = "black2-white2/0154-meganium.spu"
# Meganium: a big four-legged dinosaur with a long neck and a ring of petals. It draws its neck back with
# the petals flared and swings its head down at the foe, is knocked back with its head thrown up, and
# sinks onto its belly with its neck slumped and its head on the floor.
import math
GROUPS = {
    # everything above the feet: squashes and slides as one, about the feet
    "upper": dict(front=["body-a", "tail-a", "hanabira-u-a", "hanabira-s-a", "neck02-a", "neck-a", "head-a", "syokkaku-a"],
                  back=["o", "body", "hana", "hana-2", "kubi", "atama", "syokkaku"],
                  pivot=dict(front=(2, -2), back=(-4, -2))),
    "legs": dict(front=["foot-fr-a", "foot-fl-a", "foot-b-a"], back=["asi-l", "asi-r1", "asi-r2"],
                 pivot=dict(front=(2, 0), back=(-4, 0))),
    "petals": dict(front=["hanabira-u-a", "hanabira-s-a"], back=["hana", "hana-2"],
                   pivot=dict(front=(-7, -32), back=(4, -16)), parent="upper"),
    "neck": dict(front=["neck-a"], back=["kubi"], pivot=dict(front=(-8, -31), back=(7, -30)), parent="upper"),
    "head": dict(front=["head-a", "syokkaku-a"], back=["atama", "syokkaku"],
                 pivot=dict(front=(-4, -55), back=(7, -56)), parent="upper"),
    "antennae": dict(front=["syokkaku-a"], back=["syokkaku"], pivot=dict(front=(-10, -73), back=(13, -72)), parent="head"),
    "tail": dict(front=["tail-a"], back=["o"], pivot=dict(front=(18, -27), back=(-15, -21)), parent="upper"),
}
SWAPS = {"eyes": dict(front=("head-a-overlay", {"open": "head-a-eyes-open", "closed": "head-a-eyes-closed"}),
                      back=("atama-overlay", {"open": "atama-eyes-open", "closed": "atama-eyes-closed"})),
         # the front head has a second drawing with its mouth shut
         "mouth": dict(front=("head-a", {"open": "head-a", "shut": "head-a-2"}))}

REST = {}
SHUT = {"eyes": "closed"}
OUT = {"eyes": "closed", "mouth": "shut"}
# The neck leans `a` degrees toward the foe about its base; the head rides its tip without turning much
# (`tilt`, as the Idle does): it is slid to where the tip goes. hf, hd: the head further toward the foe and
# down, one number or (front, back). ns: the neck's stretch. la: the antennae's swing.
BASE = dict(front=(-8, -31), back=(7, -30))
TIP = dict(front=(-4, -55), back=(7, -56))
SIDE = dict(front=-1, back=1)
def neck(a, tilt=0, hf=0, hd=0, ns=1.0, la=0, hs=1.0):
    """any argument may be one number or (front, back); hs: the head's own stretch (to undo a squashed body)"""
    pv = lambda v, i: v[i] if isinstance(v, tuple) else v
    n, h = {}, {}
    for i, view in enumerate(("front", "back")):
        A, S = pv(a, i), pv(ns, i)
        th = math.radians(SIDE[view] * A); c, s = math.cos(th), math.sin(th)
        vx, vy = TIP[view][0] - BASE[view][0], TIP[view][1] - BASE[view][1]
        n[view] = dict(turn=A, sy=S)
        h[view] = dict(x=c * vx - s * vy * S - vx + SIDE[view] * pv(hf, i), y=s * vx + c * vy * S - vy + pv(hd, i),
                       turn=pv(tilt, i), sy=pv(hs, i))
    return {"neck": n, "head": h, "antennae": dict(turn=la)}
def petals(sx, sy, turn=0): return {"petals": dict(sx=sx, sy=sy, turn=turn)}
def tail(a): return {"tail": dict(turn=a)}

MOVES = {
    "Attack": dict(length=56, what="rears its neck back with the petals flared, then lunges and swings its head down at the foe", poses=[
        (0, REST), (3, {"upper": dict(sy=0.97), **neck(-6, ns=1.03, la=-6), **petals(1.04, 1.06)}),
        (7, {"all": dict(f=-2), "upper": dict(sy=0.94), **neck(-14, -2, ns=1.07, hd=(0, -3), la=-12), **petals(1.08, 1.12), **tail(8)}),
        (13, {"all": dict(f=-3), "upper": dict(sy=0.92), **neck(-20, -4, ns=1.1, hd=(0, -5), la=-16), **petals(1.1, 1.15), **tail(12)}),
        (17, {"all": dict(f=4, d=-2), "upper": dict(sy=1.03), **neck(6, ns=1.04, la=-20), **petals(1.0, 1.0)}),
        (20, {"all": dict(f=11, d=-1), "upper": dict(sy=1.02), **neck(30, 8, la=-30), **petals(0.97, 0.95), **tail(-12)}),
        (23, {"all": dict(f=13), "upper": dict(sy=0.94), **neck(42, 15, la=-25), **petals(1.04, 0.92), **tail(-16)}),
        (27, {"all": dict(f=13), "upper": dict(sy=0.95), **neck(38, 10, la=12), **petals(1.02, 0.96), **tail(-10)}),
        (32, {"all": dict(f=12), "upper": dict(sy=0.97), **neck(32, 6, la=6), **tail(-6)}),
        (37, {"all": dict(f=6, d=-1), **neck(12, la=-4), **petals(1.02, 1.04)}),
        (42, {"all": dict(f=2), "upper": dict(sy=0.97), **neck(-4, la=2)}), (47, REST)]),
    "Hit": dict(length=30, what="knocked back with its head thrown up and its eyes shut", poses=[
        (0, REST), (2, {"all": dict(f=-5, d=-1), "upper": dict(sy=0.95), **neck(-14, -4, ns=1.04, hd=(0, -2), la=18), **SHUT, **petals(1.04, 0.94), **tail(10)}),
        (5, {"all": dict(f=-8), "upper": dict(sy=0.92), **neck(-26, -8, ns=1.08, hd=(0, -4), la=28), **SHUT, **petals(1.06, 0.9), **tail(14)}),
        (9, {"all": dict(f=-6), "upper": dict(sy=0.96), **neck(-14, -4, ns=1.03, la=10), **SHUT, **petals(1.02, 0.97), **tail(6)}),
        (13, {"all": dict(f=-7), "upper": dict(sy=0.94), **neck(-20, -6, ns=1.05, hd=(0, -2), la=16), **SHUT, **petals(1.04, 0.94), **tail(9)}),
        (18, {"all": dict(f=-3), **neck(-6, la=6)}), (23, REST)]),
    "Faint": dict(length=60, what="sways, its legs fold, and it sinks onto its belly with its neck slumped and its head on the floor", poses=[
        (0, REST), (5, {"upper": dict(sy=0.97), **neck(-10, -3, la=6), **OUT}),
        (11, {"upper": dict(sy=0.98), **neck(12, 4, la=-6), **OUT}),
        (18, {"upper": dict(sy=0.94, d=1), **neck(-14, -4, la=10), **OUT, **petals(0.98, 0.95)}),
        (24, {"upper": dict(sy=0.92, d=2), "legs": dict(sy=0.8), **neck(40, 10, ns=1.05, la=-10), **OUT, **petals(0.98, 0.92)}),
        (28, {"upper": dict(sy=0.88, d=4), "legs": dict(sy=0.6), **neck((95, 80), 6, ns=1.08, la=-20, hs=1 / 0.88), **OUT, **petals(1.0, 0.88), **tail(-15)}),
        (31, {"upper": dict(sy=0.86, d=6), "legs": dict(sy=0.5), **neck((155, 125), 0, ns=(1.05, 1.15), la=30, hs=1 / 0.86), **OUT, **petals(1.02, 0.84), **tail(-25)}),
        (35, {"upper": dict(sy=0.88, d=5), "legs": dict(sy=0.5), **neck((147, 118), 0, ns=(1.03, 1.12), la=20, hs=1 / 0.88), **OUT, **petals(1.02, 0.86), **tail(-18)}),
        (39, {"upper": dict(sy=0.86, d=6), "legs": dict(sy=0.5), **neck((155, 125), 0, ns=(1.05, 1.15), la=35, hs=1 / 0.86), **OUT, **petals(1.03, 0.84), **tail(-28)}),
        (47, {"upper": dict(sy=0.86, d=6), "legs": dict(sy=0.5), **neck((155, 125), 0, ns=(1.05, 1.15), la=40, hs=1 / 0.86), **OUT, **petals(1.03, 0.84), **tail(-30)})]),
}
