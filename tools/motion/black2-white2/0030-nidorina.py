SPRITE = "black2-white2/0030-nidorina.spu"
# Nidorina: a stocky quadruped that stands half reared, one forepaw raised. It draws back, springs and
# swipes that paw down; flinches back with its eyes shut; and when it faints its legs give way and it
# sinks flat, chin on the floor, ears and tail limp.
GROUPS = {
    "body": dict(front=["karada"], back=["body01"], pivot=dict(front=(5, -5), back=(-5, -5))),
    "head": dict(front=["atama", "mimi1", "mimi2"], back=["head01", "l-ear01", "r-ear01"],
                 pivot=dict(front=(-6, -18), back=(6, -18))),
    "ear-near": dict(front=["mimi1"], back=["r-ear01"], pivot=dict(front=(1, -26), back=(6, -27)), parent="head"),
    "ear-far": dict(front=["mimi2"], back=["l-ear01"], pivot=dict(front=(-12, -28), back=(-1, -27)), parent="head"),
    "paw": dict(front=["te1"], back=["r-arm01"], pivot=dict(front=(-10, -16), back=(5, -16))),
    "tail": dict(front=["o"], back=["tail01"], pivot=dict(front=(11, -9), back=(-6, -9))),
}
SWAPS = {"eyes": dict(front=("atama-overlay", {"open": "atama-eyes-open", "closed": "atama-eyes-closed"}),
                      back=("head01-overlay", {"open": "head01-eyes-open", "closed": "head01-eyes-closed"}))}

def ears(a, b=None): return {"ear-near": dict(turn=a), "ear-far": dict(turn=a if b is None else b)}
REST = {}
SHUT = {"eyes": "closed"}
# flat on the floor: everything pressed down to `s` of its height about the feet, the head kept whole and laid on the floor
def flat(s, head_d, ear, paw, tail, f=2):
    return {"all": dict(sy=s), "head": dict(sy=1 / s, d=head_d, f=f), **SHUT, **ears(ear, ear * 0.85),
            "paw": dict(front=dict(turn=paw), back=dict(turn=paw * 0.25, d=2)), "tail": dict(turn=tail)}

MOVES = {
    "Attack": dict(length=52, what="draws back with its paw raised, springs forward and swipes it down, hops back", poses=[
        (0, REST),
        (3, {"body": dict(sy=0.96), "head": dict(f=-1, d=1), "paw": dict(turn=-12)}),
        (7, {"all": dict(f=-3), "body": dict(sy=0.9), "head": dict(f=-2, d=2), "paw": dict(turn=-35), **ears(-12), "tail": dict(turn=15)}),
        (14, {"all": dict(f=-4), "body": dict(sy=0.87), "head": dict(f=-3, d=3), "paw": dict(turn=-48), **ears(-18), "tail": dict(turn=22)}),
        (17, {"all": dict(f=4, d=-4), "body": dict(sy=1.05), "head": dict(f=3), "paw": dict(turn=-25), **ears(-25)}),
        (20, {"all": dict(f=10, d=-3), "body": dict(sy=1.03), "head": dict(f=5, d=1), "paw": dict(turn=20), **ears(-30), "tail": dict(turn=-12)}),
        (23, {"all": dict(f=11), "body": dict(sy=0.92), "head": dict(f=6, d=3), "paw": dict(turn=50), **ears(-10), "tail": dict(turn=-6)}),
        (29, {"all": dict(f=11), "body": dict(sy=0.95), "head": dict(f=5, d=2), "paw": dict(turn=42), **ears(-4)}),
        (33, {"all": dict(f=5, d=-3), "head": dict(f=1), "paw": dict(turn=12), **ears(10)}),
        (38, {"all": dict(f=1, d=-1), **ears(5)}),
        (42, {"body": dict(sy=0.95), "head": dict(d=1), **ears(-4)}),
        (46, REST)]),
    "Hit": dict(length=30, what="jerks back, eyes shut, ears flat, paw flung up", poses=[
        (0, REST),
        (2, {"all": dict(f=-4), "body": dict(sy=0.95), "head": dict(f=-3, d=-2), **SHUT, **ears(-22), "paw": dict(turn=-25), "tail": dict(turn=15)}),
        (5, {"all": dict(f=-7), "body": dict(sy=0.9), "head": dict(f=-4, d=-1), **SHUT, **ears(-36), "paw": dict(turn=-40), "tail": dict(turn=25)}),
        (9, {"all": dict(f=-5), "body": dict(sy=0.95), "head": dict(f=-2), **SHUT, **ears(-22), "paw": dict(turn=-22), "tail": dict(turn=12)}),
        (13, {"all": dict(f=-6), "body": dict(sy=0.92), "head": dict(f=-3, d=1), **SHUT, **ears(-28), "paw": dict(turn=-30), "tail": dict(turn=18)}),
        (18, {"all": dict(f=-3), "head": dict(f=-1), **ears(-12), "paw": dict(turn=-10)}),
        (24, REST)]),
    "Faint": dict(length=60, what="sways, its legs give way, sinks flat with its chin on the floor and lies still", poses=[
        (0, REST),
        (5, {"head": dict(f=-2, d=-1), **SHUT, **ears(-10), "paw": dict(turn=15)}),
        (11, {"all": dict(sy=0.97), "head": dict(f=2, d=2), **SHUT, **ears(-16), "paw": dict(turn=30)}),
        (17, {"all": dict(f=-2), "head": dict(f=-2, d=1), **SHUT, **ears(-22), "paw": dict(turn=40), "tail": dict(turn=-10)}),
        (23, flat(0.88, 3, -35, 50, -18, f=1)),
        (27, flat(0.74, 5, -55, 60, -28)),
        (31, flat(0.58, 7, -80, 70, -38)),
        (35, flat(0.65, 6, -72, 66, -34)),
        (39, flat(0.58, 7, -80, 70, -38))]),
}
