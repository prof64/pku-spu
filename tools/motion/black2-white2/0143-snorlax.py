SPRITE = "black2-white2/0143-snorlax.spu"
# Snorlax: a huge, round sleeper that sits. It attacks with a body slam (heaves itself up, throws its
# belly forward and lands heavily), jolts back when struck, and keels over onto its side and lies there.
GROUPS = {
    # everything above the seat: squashes and stretches as one; the feet stay on the floor
    "upper": dict(front=["eye", "mouth", "head", "body", "hand-l", "hand-r"], back=["hand-r", "body", "body-2", "head", "hand-l"],
                  pivot=dict(front=(4, -2), back=(-4, 0))),
    "head": dict(front=["eye", "mouth", "head"], back=["head"], pivot=dict(front=(2, -40), back=(-5, -36)), parent="upper"),
    # arms by where they are on screen
    "armR": dict(front=["hand-l"], back=["hand-r"], pivot=dict(front=(17, -38), back=(8, -29)), parent="upper"),
    "armL": dict(front=["hand-r"], back=["hand-l"], pivot=dict(front=(-11, -35), back=(-15, -33)), parent="upper"),
}
SWAPS = {
    "eyes": dict(front=("eye-overlay", {"open": "eye-eyes-open", "closed": "eye-eyes-closed"})),
    "mouth": dict(front=("mouth", {"shut": "mouth", "open": "mouth-2"})),
}

def arms(a): return {"armR": dict(rot=-a), "armL": dict(rot=a)}     # a > 0 lifts both arms, a < 0 drops them
SHUT = {"eyes": "closed"}
OPEN = {"mouth": "open"}
REST = {}
def side(turn, lift, slide, arm):
    """Keeling over: the whole body turned away from the foe about its seat, lifted so its flank stays on the floor."""
    return {"all": dict(front=dict(turn=turn, d=lift * 1.25, f=slide), back=dict(turn=turn, d=lift * 0.77, f=slide)), **SHUT, **OPEN, **arms(arm)}

MOVES = {
    "Attack": dict(length=56, what="sinks down, heaves itself up and throws its belly forward, lands heavily, shuffles back", poses=[
        (0, REST),
        (4, {"upper": dict(sy=0.95, sx=1.03), **arms(-10)}),
        (8, {"all": dict(f=-2), "upper": dict(sy=0.9, sx=1.06), "head": dict(d=1), **arms(-22)}),
        (15, {"all": dict(f=-3), "upper": dict(sy=0.88, sx=1.07), "head": dict(d=1), **arms(-26)}),
        (19, {"all": dict(f=1, d=-5), "upper": dict(sy=1.08, sx=0.96), **arms(25), **OPEN}),
        (22, {"all": dict(f=8, d=-9), "upper": dict(sy=1.1, sx=0.95), **arms(38), **OPEN}),
        (25, {"all": dict(f=13, d=-3), "upper": dict(sy=1.0), **arms(20), **OPEN}),
        (28, {"all": dict(f=13), "upper": dict(sy=0.82, sx=1.1), "head": dict(d=2), **arms(-18), **OPEN, **SHUT}),
        (33, {"all": dict(f=13), "upper": dict(sy=0.9, sx=1.05), "head": dict(d=1), **arms(-8), **OPEN}),
        (38, {"all": dict(f=8, d=-4), "upper": dict(sy=1.03), **arms(10)}),
        (42, {"all": dict(f=3), "upper": dict(sy=0.94, sx=1.03), **arms(-6)}),
        (46, {"all": dict(f=1, d=-1), **arms(4)}),
        (49, REST)]),
    "Hit": dict(length=30, what="jolts back with its arms flung up, face clenched, then settles", poses=[
        (0, REST),
        (2, {"all": dict(f=-4), "upper": dict(sy=0.94, sx=1.03), "head": dict(f=-1, d=1), **SHUT, **OPEN, **arms(22)}),
        (5, {"all": dict(f=-7), "upper": dict(sy=0.9, sx=1.05), "head": dict(f=-2, d=2), **SHUT, **OPEN, **arms(36)}),
        (9, {"all": dict(f=-5), "upper": dict(sy=0.96, sx=1.02), "head": dict(f=-1, d=1), **SHUT, **OPEN, **arms(24)}),
        (13, {"all": dict(f=-6), "upper": dict(sy=0.92, sx=1.04), "head": dict(f=-2, d=2), **SHUT, **OPEN, **arms(30)}),
        (17, {"all": dict(f=-3), "upper": dict(sy=1.03), **SHUT, **arms(10)}),
        (21, {"all": dict(f=-1), "upper": dict(sy=0.97, sx=1.01), **arms(-6)}),
        (25, REST)]),
    "Faint": dict(length=60, what="sways, its arms drop, and it keels over onto its side and lies still", poses=[
        (0, REST),
        (5, {"upper": dict(sy=0.96, sx=1.02), "head": dict(d=1), **SHUT, **arms(-12)}),
        (11, {"all": dict(f=2), "upper": dict(sy=0.98), "head": dict(d=2, f=1), **SHUT, **arms(-24)}),
        (17, {"all": dict(f=-2), "upper": dict(sy=0.93, sx=1.03), "head": dict(d=3, f=-1), **SHUT, **OPEN, **arms(-34)}),
        (23, {"all": dict(f=-3), "upper": dict(sy=0.9, sx=1.05), "head": dict(d=4, f=-1), **SHUT, **OPEN, **arms(-40)}),
        (27, side(-30, -8, 3, -20)),
        (30, side(-60, -19, 9, 0)),
        (33, side(-90, -30, 14, 15)),
        (36, side(-90, -34, 14, 28)),
        (40, side(-90, -30, 14, 8)),
        (44, side(-90, -31, 14, 16)),
        (48, side(-90, -30, 14, 12)),
    ]),
}
