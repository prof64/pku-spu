SPRITE = "black2-white2/0179-mareep.spu"
# Mareep: a small woolly sheep on four stubby legs. It rams head first, is knocked back with its eyes shut,
# and its legs give way so it drops flat on its belly, chin on the floor, tail limp.
GROUPS = {
    # the wool squashes about its own underside; the head and tail ride on it but never squash (their
    # pixels stay clean), so they follow it by hand in `sheep` below
    "body": dict(front=["p-body01", "b-body01"], back=["p-body01", "b-body01"],
                 pivot=dict(front=(0, -6), back=(-5, -5))),
    "head": dict(front=["head01"], back=["head01"], pivot=dict(front=(-7, -21), back=(4, -27))),
    "tail": dict(front=["tail01"], back=["tail01"], pivot=dict(front=(14, -16), back=(-17, -20))),
    "legs": dict(front=["pr-leg01", "pl-leg01", "br-leg01", "bl-leg01"], back=["pr-leg01", "pl-leg01", "br-leg01", "bl-leg01"],
                 pivot=dict(front=(1, 0), back=(-6, -2))),
}
# the back view shows the back of its head: only the front has eyes to shut
SWAPS = {"eyes": dict(front=("head01-overlay", {"open": "head01-eyes-open", "closed": "head01-eyes-closed"}))}

# how far above the wool's underside the head's and the tail's roots sit, per view
HEAD_UP = dict(front=15, back=22)
TAIL_UP = dict(front=10, back=15)

def sheep(f=0, lift=0, d=0, sy=1.0, sx=1.0, hf=0, hd=0, tail=0, td=0, legs=1.0, shut=False):
    """f, lift: the whole sheep toward the foe and off the floor. d, sy, sx: the wool sinking and squashing
    about its underside. hf, hd: the head forward and down beyond riding the wool. tail: degrees toward the foe;
    td: the tail's root sunk further into the wool."""
    pose = {"all": dict(f=f, d=-lift), "body": dict(d=d, sy=sy, sx=sx), "legs": dict(sy=legs),
            "head": {v: dict(f=hf, d=hd + d + HEAD_UP[v] * (1 - sy)) for v in ("front", "back")},
            "tail": {v: dict(turn=tail, d=td + d + TAIL_UP[v] * (1 - sy)) for v in ("front", "back")}}
    if shut: pose["eyes"] = "closed"
    return pose

REST = {}

MOVES = {
    "Attack": dict(length=50, what="backs up with its head down, charges and rams head first, backs off", poses=[
        (0, REST),
        (4, sheep(f=-2, sy=0.96, hd=1, tail=-6)),
        (8, sheep(f=-4, sy=0.92, sx=1.03, hf=-1, hd=3, tail=-12, legs=0.9)),
        (14, sheep(f=-5, sy=0.89, sx=1.04, hf=-1, hd=4, tail=-15, legs=0.85)),
        (18, sheep(f=5, lift=3, sy=1.03, sx=0.98, hf=2, hd=3, tail=-20, legs=1.05)),
        (21, sheep(f=12, lift=1, sx=1.03, hf=4, hd=3, tail=-16)),
        (24, sheep(f=12, sy=0.92, sx=1.05, hf=3, hd=3, tail=10, legs=0.9)),
        (30, sheep(f=11, sy=0.95, sx=1.03, hf=2, hd=2, tail=16, legs=0.92)),
        (34, sheep(f=6, lift=2, sy=1.02, hf=1, hd=1, tail=6)),
        (38, sheep(f=2, sy=0.95, sx=1.02, hd=1, tail=-6, legs=0.92)),
        (43, sheep(sy=0.98, tail=-2)),
        (46, REST)]),
    "Hit": dict(length=30, what="is knocked back with its eyes shut, wool squashed, tail whipping", poses=[
        (0, REST),
        (2, sheep(f=-6, lift=1, sy=0.93, sx=1.04, hf=-3, hd=-1, tail=16, shut=True)),
        (5, sheep(f=-8, lift=2, sy=0.96, sx=1.02, hf=-3, hd=-1, tail=20, shut=True)),
        (9, sheep(f=-6, sy=0.94, sx=1.03, hf=-1, tail=8, legs=0.9, shut=True)),
        (13, sheep(f=-7, sy=0.96, hf=-2, tail=13, shut=True)),
        (17, sheep(f=-4, sy=0.98, hf=-1, tail=4)),
        (22, sheep(f=-1, tail=-3)),
        (26, REST)]),
    "Faint": dict(length=60, what="wobbles, its legs give way, drops flat on its belly with its chin on the floor", poses=[
        (0, REST),
        (5, sheep(sy=0.98, hd=1, shut=True)),
        (10, sheep(f=-1, sy=0.97, hd=2, tail=-8, shut=True)),
        (15, sheep(f=1, sy=0.97, hf=1, hd=2, tail=-12, shut=True)),
        (20, sheep(d=2, sy=0.95, hf=1, hd=3, tail=-25, legs=0.75, shut=True)),
        (24, sheep(d=4, sy=0.93, sx=1.02, hf=2, hd=5, tail=-55, legs=0.55, shut=True)),
        # the tail ends a quarter turned (a clean turn keeps its orb round), its root sunk so it lies on the floor
        (27, sheep(d=6, sy=0.86, sx=1.07, hf=2, hd=7, tail=-90, td=3, legs=0.35, shut=True)),
        (31, sheep(d=5, sy=0.93, sx=1.03, hf=2, hd=6, tail=-82, td=2, legs=0.4, shut=True)),
        (35, sheep(d=6, sy=0.9, sx=1.05, hf=2, hd=7, tail=-90, td=4, legs=0.35, shut=True))]),
}
