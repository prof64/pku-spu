SPRITE = "black2-white2/0029-nidoran.spu"
# Nidoran (female): a small round quadruped with big ears. It pounces head first, flinches back with
# eyes and mouth shut, and when it faints its legs give way and it sinks flat on its belly, chin on the floor.
GROUPS = {
    "body": dict(front=["kara"], back=["body"], pivot=dict(front=(3, -3), back=(-3, -4))),
    "head": dict(front=["ata", "mimi", "mimi2"], back=["head", "jaw", "nose", "hige", "ear-l", "ear-r"],
                 pivot=dict(front=(-2, -20), back=(5, -24))),
    "ear-near": dict(front=["mimi"], back=["ear-r"], pivot=dict(front=(4, -27), back=(3, -27)), parent="head"),
    "ear-far": dict(front=["mimi2"], back=["ear-l"], pivot=dict(front=(1, -29), back=(-2, -28)), parent="head"),
    "leg-near": dict(front=["asi2"], back=["foot-fr"], pivot=dict(front=(4, -12), back=(7, -12))),
    "leg-far": dict(front=["asi"], back=[], pivot=dict(front=(-4, -14), back=(0, 0))),
}
SWAPS = {
    "eyes": dict(front=("ata-overlay", {"open": "ata-eyes-open", "closed": "ata-eyes-closed", "closed3": "ata-3-eyes-closed"}),
                 back=("head-overlay", {"open": "head-eyes-open", "closed": "head-eyes-closed", "closed3": "head-eyes-closed"})),
    "mouth": dict(front=("ata", {"open": "ata", "shut": "ata-3"})),
}

def ears(a, b=None): return {"ear-near": dict(turn=a), "ear-far": dict(turn=a if b is None else b)}
REST = {}
SHUT = {"eyes": "closed3", "mouth": "shut"}

MOVES = {
    "Attack": dict(length=48, what="crouches, pounces forward head first, hops back", poses=[
        (0, REST),
        (3, {"body": dict(sy=0.93), "head": dict(d=2), **ears(8)}),
        (6, {"all": dict(f=-2), "body": dict(sy=0.85), "head": dict(d=4, f=-1), **ears(18)}),
        (13, {"all": dict(f=-3), "body": dict(sy=0.8), "head": dict(d=5, f=-1), **ears(22)}),
        (16, {"all": dict(f=5, d=-5), "body": dict(sy=1.06), "head": dict(f=2, d=-1), **ears(-15)}),
        (19, {"all": dict(f=10, d=-6), "body": dict(sy=1.04), "head": dict(f=3, d=1), **ears(-28)}),
        (22, {"all": dict(f=11, d=-1), "body": dict(sy=0.9), "head": dict(f=4, d=3), **ears(-12)}),
        (27, {"all": dict(f=11), "body": dict(sy=0.94), "head": dict(f=3, d=2), **ears(-4)}),
        (30, {"all": dict(f=6, d=-4), "head": dict(f=1), **ears(12)}),
        (34, {"all": dict(f=2, d=-2), **ears(6)}),
        (38, {"body": dict(sy=0.93), "head": dict(d=2), **ears(-6)}),
        (42, REST)]),
    "Hit": dict(length=28, what="flinches back, eyes and mouth shut, ears flat", poses=[
        (0, REST),
        (2, {"all": dict(f=-4), "body": dict(sy=0.94), "head": dict(f=-2, d=-1), **SHUT, **ears(-22)}),
        (5, {"all": dict(f=-7), "body": dict(sy=0.9), "head": dict(f=-3, d=1), **SHUT, **ears(-34)}),
        (9, {"all": dict(f=-5), "body": dict(sy=0.95), "head": dict(f=-2), **SHUT, **ears(-22)}),
        (13, {"all": dict(f=-6), "body": dict(sy=0.92), "head": dict(f=-2, d=1), **SHUT, **ears(-28)}),
        (17, {"all": dict(f=-3), "head": dict(f=-1), **ears(-12)}),
        (22, REST)]),
    "Faint": dict(length=58, what="sways, its legs give way, sinks flat on its belly and lies still", poses=[
        (0, REST),
        (5, {"head": dict(f=-2, d=1), **SHUT, **ears(-10)}),
        (11, {"head": dict(f=2, d=3), "body": dict(sy=0.95), **SHUT, **ears(-18)}),
        (17, {"all": dict(f=-2), "head": dict(f=-1, d=2), "body": dict(sy=0.97), **SHUT, **ears(-12)}),
        (23, {"body": dict(sy=0.86), "head": dict(f=2, d=6), **SHUT, **ears(-25)}),
        (27, {"body": dict(sy=0.74, d=1), "head": dict(f=3, d=10), **SHUT, **ears(-38)}),
        (31, {"body": dict(sy=0.62, d=2), "head": dict(front=dict(f=4, d=13), back=dict(f=4, d=15)), **SHUT, **ears(-50)}),
        (35, {"body": dict(sy=0.68, d=2), "head": dict(front=dict(f=4, d=12), back=dict(f=4, d=14)), **SHUT, **ears(-42)}),
        (39, {"body": dict(sy=0.62, d=2), "head": dict(front=dict(f=4, d=13), back=dict(f=4, d=15)), **SHUT, **ears(-50)})]),
}
