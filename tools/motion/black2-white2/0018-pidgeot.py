SPRITE = "black2-white2/0018-pidgeot.spu"
# Pidgeot: a big standing bird with a long crest. It rears up with a wing flared and drives its beak down and
# forward, is knocked back with its crest whipping, and topples over backward to lie on its back.
GROUPS = {
    # everything above the legs: squashes and slides as one, about the hips
    "upper": dict(front=["hane02", "kuti", "kami01", "atama", "kami03", "kami02", "ksmi011", "karada", "hane01", "o"],
                  back=["parts01", "parts02", "parts04", "r-wings01", "tail01", "body01", "head01", "l-wings01"],
                  pivot=dict(front=(8, -12), back=(4, -10))),
    "head": dict(front=["kuti", "kami01", "atama", "kami02", "ksmi011", "kami03"], back=["parts01", "parts02", "parts04", "head01"],
                 pivot=dict(front=(5, -45), back=(14, -40)), parent="upper"),
    # the long streamer of the crest
    "crest": dict(front=["kami03"], back=["parts04"], pivot=dict(front=(20, -46), back=(0, -38)), parent="head"),
    "wing": dict(front=["hane02"], back=["r-wings01"], pivot=dict(front=(8, -44), back=(23, -38)), parent="upper"),
    "wing-far": dict(front=["hane01"], back=["l-wings01"], pivot=dict(front=(-2, -46), back=(2, -44)), parent="upper"),
    "tail": dict(front=["o"], back=["tail01"], pivot=dict(front=(10, -22), back=(-3, -20)), parent="upper"),
}
SWAPS = {"eyes": dict(front=("atama-overlay", {"open": "atama-eyes-open", "closed": "atama-eyes-closed"}),
                      back=("head01-overlay", {"open": "head01-eyes-open", "closed": "head01-eyes-closed"}))}

def wings(a): return {"wing": dict(turn=a), "wing-far": dict(turn=a * 0.3)}
REST = {}
SHUT = {"eyes": "closed"}
def down(lift=0, wing=0, crest=-40, tail=-60):
    return {"all": dict(front=dict(turn=-90, d=-29 + lift, x=-22), back=dict(turn=-90, d=-18 + lift, x=24)), **SHUT, **wings(wing),
            "crest": dict(turn=crest), "tail": dict(turn=tail)}

MOVES = {
    "Attack": dict(length=50, what="rears up with a wing flared, drives its beak forward and down, steps back", poses=[
        (0, REST), (3, {"all": dict(f=-1), "upper": dict(sy=0.96), "head": dict(f=-1), **wings(6)}),
        (6, {"all": dict(f=-3), "upper": dict(sy=0.92), "head": dict(f=-2, d=1), **wings(14), "crest": dict(turn=-8), "tail": dict(turn=-8)}),
        (10, {"all": dict(f=-4), "upper": dict(sy=1.05), "head": dict(f=-3, d=-2), **wings(35), "crest": dict(turn=10), "tail": dict(turn=-12)}),
        (15, {"all": dict(f=-4), "upper": dict(sy=1.07), "head": dict(f=-3, d=-3), **wings(48), "crest": dict(turn=16), "tail": dict(turn=-14)}),
        (18, {"all": dict(f=4, d=-3), "upper": dict(sy=1.02), "head": dict(f=2, d=0), **wings(62), "crest": dict(turn=28), "tail": dict(turn=15)}),
        (21, {"all": dict(f=11, d=-2), "upper": dict(sy=0.96), "head": dict(f=5, d=3), **wings(55), "crest": dict(turn=36), "tail": dict(turn=24)}),
        (24, {"all": dict(f=13), "upper": dict(sy=0.91), "head": dict(f=7, d=5), **wings(34), "crest": dict(turn=22), "tail": dict(turn=28)}),
        (30, {"all": dict(f=13), "upper": dict(sy=0.94), "head": dict(f=4, d=2), **wings(16), "crest": dict(turn=6), "tail": dict(turn=12)}),
        (35, {"all": dict(f=7, d=-3), "head": dict(f=1), **wings(30), "crest": dict(turn=-10)}),
        (40, {"all": dict(f=1), "upper": dict(sy=0.95), **wings(12), "crest": dict(turn=-5)}), (44, REST)]),
    "Hit": dict(length=28, what="knocked back, eyes shut, wing thrown up and crest whipping", poses=[
        (0, REST), (2, {"all": dict(f=-5), "upper": dict(sy=0.95), "head": dict(f=-2, d=-1), **SHUT, **wings(30), "crest": dict(turn=18), "tail": dict(turn=14)}),
        (5, {"all": dict(f=-9), "upper": dict(sy=0.92), "head": dict(f=-4, d=-1), **SHUT, **wings(50), "crest": dict(turn=32), "tail": dict(turn=24)}),
        (9, {"all": dict(f=-7), "upper": dict(sy=0.96), "head": dict(f=-2), **SHUT, **wings(28), "crest": dict(turn=10), "tail": dict(turn=8)}),
        (13, {"all": dict(f=-8), "upper": dict(sy=0.94), "head": dict(f=-3, d=-1), **SHUT, **wings(36), "crest": dict(turn=18), "tail": dict(turn=14)}),
        (17, {"all": dict(f=-3), "head": dict(f=-1), **wings(12), "crest": dict(turn=-6)}), (22, REST)]),
    "Faint": dict(length=60, what="sways, topples over backward and lies on its back, feet up", poses=[
        (0, REST), (5, {"upper": dict(sy=0.97), "head": dict(f=-2, d=1), **SHUT, **wings(8), "crest": dict(turn=-8)}),
        (11, {"all": dict(f=2), "upper": dict(sy=0.95), "head": dict(f=3, d=3), **SHUT, **wings(16), "crest": dict(turn=12)}),
        (18, {"all": dict(f=-1), "upper": dict(sy=0.93), "head": dict(f=-3, d=2), **SHUT, **wings(28), "crest": dict(turn=-14)}),
        (24, {"all": dict(front=dict(turn=-35, d=-9, x=-6), back=dict(turn=-35, d=-14, x=6)), **SHUT, **wings(40), "crest": dict(turn=10), "tail": dict(turn=-20)}),
        (27, {"all": dict(front=dict(turn=-70, d=-33, x=-15), back=dict(turn=-70, d=-18, x=16)), **SHUT, **wings(46), "crest": dict(turn=-15), "tail": dict(turn=-45)}),
        (30, down(0, -5, -20)), (34, down(-3, -38, -50)), (38, down(0, -25, -40))]),
}
