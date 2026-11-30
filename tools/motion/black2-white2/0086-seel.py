SPRITE = "black2-white2/0086-seel.spu"
# Seel: a seal lying on its belly, head up, tail raised behind. It scoots forward and butts with its
# horn, flinches back when struck, and slumps flat with its chin and tail on the floor.
GROUPS = {
    "head": dict(front=["atama", "kuti01", "kuti02", "sita"], back=["head", "mouth"],
                 pivot=dict(front=(6, -20), back=(4, -20))),
    "neck": dict(front=["kubi"], back=[], pivot=dict(front=(10, -16), back=(0, 0))),
    "tail": dict(front=["o01", "o02"], back=["tail"], pivot=dict(front=(12, -10), back=(-12, -16))),
    "fluke": dict(front=["o02"], back=[], pivot=dict(front=(23, -20), back=(0, 0)), parent="tail"),
}
SWAPS = {"eyes": dict(front=("atama-overlay", {"open": "atama-eyes-open", "closed": "atama-eyes-closed"}),
                      back=("head-overlay", {"open": "head-eyes-open", "closed": "head-eyes-closed"}))}

REST = {}
SHUT = {"eyes": "closed"}
def tail(a, b=0): return {"tail": dict(turn=a), "fluke": dict(turn=b)}

# slumped: the body flattens about the floor, the head keeps its shape and drops chin first, the tail sinks
def flat(sy, sx, drop, t, fl):
    return {"all": dict(sy=sy, sx=sx), "head": dict(front=dict(f=4, d=drop, sy=1 / sy, sx=1 / sx), back=dict(f=7, d=drop, sy=1 / sy, sx=1 / sx)),
            "neck": dict(f=2, d=drop * 0.5), **SHUT, **tail(t, fl)}

MOVES = {
    "Attack": dict(length=48, what="pulls back low, scoots forward and butts with its horn, slides back", poses=[
        (0, REST),
        (3, {"all": dict(f=-2, sy=0.95), "head": dict(f=-1, d=1), **tail(6)}),
        (7, {"all": dict(f=-4, sy=0.88, sx=1.04), "head": dict(f=-3, d=2), "neck": dict(f=-1, d=1), **tail(14, 8)}),
        (14, {"all": dict(f=-5, sy=0.86, sx=1.05), "head": dict(f=-3, d=3), "neck": dict(f=-1, d=1), **tail(18, 10)}),
        (17, {"all": dict(f=3, d=-2, sx=1.04), "head": dict(f=2, d=-1), **tail(-8)}),
        (20, {"all": dict(f=11, d=-3, sx=1.08, sy=0.97), "head": dict(f=5, d=1), "neck": dict(f=2), **tail(-18, -10)}),
        (25, {"all": dict(f=11, sx=1.05, sy=0.94), "head": dict(f=4, d=2), "neck": dict(f=2), **tail(-10, -6)}),
        (30, {"all": dict(f=7, sy=0.96), "head": dict(f=1), **tail(4)}),
        (35, {"all": dict(f=3, d=-1), **tail(8)}),
        (40, {"all": dict(sy=0.96), **tail(3)}),
        (43, REST)]),
    "Hit": dict(length=28, what="jolts back with its eyes shut, tail thrown up", poses=[
        (0, REST),
        (2, {"all": dict(f=-4, sx=0.95), "head": dict(f=-3, d=-1), "neck": dict(f=-1), **SHUT, **tail(14, 8)}),
        (5, {"all": dict(f=-7, sx=0.92, sy=1.03), "head": dict(f=-4, d=-2), "neck": dict(f=-2), **SHUT, **tail(22, 12)}),
        (9, {"all": dict(f=-5, sx=0.96), "head": dict(f=-2, d=-1), **SHUT, **tail(12, 6)}),
        (13, {"all": dict(f=-6, sx=0.94), "head": dict(f=-3, d=-1), "neck": dict(f=-1), **SHUT, **tail(16, 8)}),
        (17, {"all": dict(f=-3), "head": dict(f=-1), **SHUT, **tail(6)}),
        (21, {"all": dict(f=-1), **tail(2)}),
        (24, REST)]),
    "Faint": dict(length=58, what="sways, then slumps flat: chin and tail drop to the floor", poses=[
        (0, REST),
        (5, {"head": dict(f=-2, d=-1), **SHUT, **tail(6)}),
        (11, {"head": dict(f=2, d=1), "all": dict(sy=0.97), **SHUT, **tail(-4)}),
        (17, {"head": dict(f=-3, d=-1), **SHUT, **tail(8)}),
        (23, {"all": dict(sy=0.92, sx=1.03), "head": dict(f=1, d=3), "neck": dict(d=1), **SHUT, **tail(-8)}),
        (27, flat(0.84, 1.06, 9, -14, -4)),
        (31, flat(0.74, 1.10, 17, -24, -8)),
        (35, flat(0.79, 1.08, 15, -20, -6)),
        (39, flat(0.74, 1.10, 17, -24, -8))]),
}
