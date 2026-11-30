SPRITE = "black2-white2/0037-vulpix.spu"
# Vulpix: a small fox on four legs. It crouches and pounces, flinches back with its head thrown up,
# and its legs give way until it lies flat on its belly with its chin on the floor.
GROUPS = {
    # everything the legs carry: body, thighs, head, tails
    "upper": dict(front=["karada", "b-momo", "atama", "kami", "o3", "o2", "o01"],
                  back=["karada", "usiroasi1", "atama", "atama-k", "mimi", "shippo1", "shippo2", "shippo3"],
                  pivot=dict(front=(2, -1), back=(0, -1))),
    # the trunk alone, to flatten it on the floor without squashing the head
    "body": dict(front=["karada", "b-momo"], back=["karada", "usiroasi1"],
                 pivot=dict(front=(2, -6), back=(0, -5)), parent="upper"),
    "head": dict(front=["atama", "kami"], back=["atama", "atama-k", "mimi"],
                 pivot=dict(front=(-4, -24), back=(8, -24)), parent="upper"),
    "tail": dict(front=["o3", "o2", "o01"], back=["shippo1", "shippo2", "shippo3"],
                 pivot=dict(front=(9, -19), back=(-5, -20)), parent="upper"),
    # the feet stay on the floor and shorten as the body sinks
    "ffeet": dict(front=["asi2"], back=["maeashi", "r-ashi"], pivot=dict(front=(-3, -1), back=(4, -3))),
    "hfeet": dict(front=["b-ashi01", "b-ashi02"], back=["usiroasi2"], pivot=dict(front=(10, -3), back=(-10, -1))),
}
SWAPS = {"eyes": dict(front=("atama-overlay", {"open": "atama-eyes-open", "closed": "atama-eyes-closed"}))}

def sink(d, **more):
    """The body lowered d pixels on bending legs."""
    s = max(0.4, 1 - d / 11)
    return {"upper": dict(d=d, **more), "ffeet": dict(sy=s), "hfeet": dict(sy=s)}
def head(f=0, d=0): return {"head": dict(f=f, d=d)}
def tail(a): return {"tail": dict(turn=a)}
def flat(sy, chin, splay, droop):
    """Down on its belly: the trunk flattened, feet pushed out fore and aft, the chin `chin` pixels lower, tails drooped."""
    return {"upper": dict(d=6), "body": dict(sy=sy), "head": dict(f=3, d=chin), "eyes": "closed",
            "tail": dict(front=dict(turn=droop * 0.8, d=1), back=dict(turn=droop * 0.45, d=3)),
            "ffeet": dict(sy=0.45, f=splay), "hfeet": dict(sy=0.45, f=-splay + 1)}
REST = {}
SHUT = {"eyes": "closed"}

MOVES = {
    "Attack": dict(length=46, what="crouches back, pounces at the foe head first, hops back", poses=[
        (0, REST),
        (3, {**sink(2), "all": dict(f=-1), **tail(8)}),
        (6, {**sink(4), "all": dict(f=-3), **head(-1, 1), **tail(16)}),
        (12, {**sink(5), "all": dict(f=-4), **head(-1, 2), **tail(22)}),
        (16, {"all": dict(f=4, d=-4), **head(2, -1), **tail(-12)}),
        (19, {"all": dict(f=11, d=-6), **head(4, 0), **tail(-24)}),
        (22, {"all": dict(f=13, d=-2), **head(4, 2), **tail(-28)}),
        (26, {**sink(3), "all": dict(f=13), **head(2, 2), **tail(-10)}),
        (31, {"all": dict(f=6, d=-3), **tail(10)}),
        (36, {**sink(2), **tail(5)}),
        (40, REST)]),
    "Hit": dict(length=28, what="knocked back with its head thrown up and eyes shut, then steadies", poses=[
        (0, REST),
        (2, {"all": dict(f=-4), **head(-2, -2), **SHUT, **tail(14)}),
        (5, {**sink(2), "all": dict(f=-8), **head(-3, -4), **SHUT, **tail(28)}),
        (8, {**sink(1), "all": dict(f=-5), **head(-2, -1), **SHUT, **tail(14)}),
        (12, {**sink(2), "all": dict(f=-6), **head(-3, -2), **SHUT, **tail(20)}),
        (17, {"all": dict(f=-3), **head(-1, 0), **tail(8)}),
        (22, REST)]),
    "Faint": dict(length=58, what="sways, its legs give way, and it drops flat on its belly with its chin on the floor", poses=[
        (0, REST),
        (5, {"all": dict(f=-2), **head(-1, 1), **SHUT, **tail(-6)}),
        (11, {"all": dict(f=1), **sink(1), **head(1, 2), **SHUT, **tail(-10)}),
        (17, {"all": dict(f=-1), **sink(3), **head(0, 4), **SHUT, **tail(-16)}),
        (22, {**sink(5), **head(1, 7), **SHUT, **tail(-24)}),
        (26, {**flat(0.94, 10, 3, -32)}),
        (30, {**flat(0.82, 13, 4, -38)}),
        (34, {**flat(0.9, 11, 4, -32)}),
        (38, {**flat(0.84, 12, 4, -35)})]),
}
