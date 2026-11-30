SPRITE = "black2-white2/0050-diglett.spu"
# Diglett: a mole in its hole. The rocks are the rim of the hole; the head slides down behind them
# (in front of the trunk). The rim is only solid from y = -8 to -4 in the middle, so the head never
# slides lower than that.
GROUPS = {
    "head": dict(front=["head", "nouse"], back=["head"], pivot=dict(front=(0, -11), back=(2, -11))),
    "trunk": dict(front=["body"], back=["body"], pivot=dict(front=(0, -3), back=(2, -2))),
}
SWAPS = {"eyes": dict(front=("head-overlay", {"open": "head-eyes-open", "closed": "head-eyes-closed"}))}

REST = {}
SHUT = {"eyes": "closed"}
def up(n, **kw): return {"head": dict(d=-n, **kw), "trunk": dict(sy=1 + n / 9.0)}   # rises n pixels out of the hole
def dn(n, **kw):
    # sinks n pixels into it: the head slides 7 (to the foot of the rim), past that it flattens behind the rocks
    head = dict(d=n, **kw) if n <= 7 else dict(d=7, sy=(23 - n) / 16.0, **kw)
    return {"head": head, "trunk": dict(sy=max(0.4, 1 - n / 12.0))}
def at(f, pose): return {"all": dict(f=f), **pose}

MOVES = {
    "Attack": dict(length=52, what="ducks into its hole, tunnels forward and bursts up under the foe", poses=[
        (0, REST), (3, up(2)), (6, dn(6)), (9, {**dn(13), **SHUT}),
        (15, at(-2, {**dn(14), **SHUT})), (18, at(4, {**dn(13), **SHUT})),
        (21, at(10, up(7))), (24, at(11, up(5))), (29, at(10, up(1))),
        (33, at(10, dn(7))), (36, at(6, {**dn(13), **SHUT})), (40, at(1, {**dn(13), **SHUT})),
        (43, dn(5)), (46, up(2)), (49, REST)]),
    "Hit": dict(length=28, what="jolts back and ducks with its eyes shut", poses=[
        (0, REST), (2, at(-4, {"head": dict(d=3, f=-2), **SHUT})),
        (5, at(-6, {"head": dict(d=6, f=-3), **SHUT})),
        (8, at(-4, {"head": dict(d=4, f=-1), **SHUT})),
        (11, at(-5, {"head": dict(d=6, f=-2), **SHUT})),
        (15, at(-3, {"head": dict(d=3), **SHUT})),
        (19, at(-1, up(1))), (23, REST)]),
    "Faint": dict(length=56, what="sways, then sinks into its hole until only the crown shows", poses=[
        (0, REST), (4, {**dn(1, f=-2), **SHUT}), (10, {**dn(2, f=2), **SHUT}), (16, {**dn(3, f=-2), **SHUT}),
        (22, {**dn(5, f=-1), **SHUT}), (26, {**dn(7, f=-1), **SHUT}), (30, {**dn(10, f=-2), **SHUT}),
        (34, {**dn(14, f=-2), **SHUT}), (38, {**dn(12, f=-2), **SHUT}), (42, {**dn(13, f=-2), **SHUT})]),
}
