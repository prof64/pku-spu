SPRITE = "black2-white2/0059-arcanine.spu"
# Arcanine: a big maned dog on four legs. It gathers itself, lowers its head and charges into the foe;
# staggers back with its head thrown up when struck; and when it faints its legs fold under it, its
# head drops to the floor between its paws and its tail falls.
GROUPS = {
    # everything the paws carry (the body's drawing includes the legs)
    "upper": dict(front=["karada", "munage", "atama", "mimi1", "mimi2", "usiroiagmi", "o1", "o2", "asige", "kakato"],
                  back=["body", "head-a", "head-b", "ear-l", "ear-r", "fur-mune", "tail-a", "tail-b", "fur-ra", "fur-rb", "fur-l", "fur-f"],
                  pivot=dict(front=(6, -4), back=(0, -4))),
    "head": dict(front=["atama", "mimi1", "mimi2", "usiroiagmi"], back=["head-a", "head-b", "ear-l", "ear-r"],
                 pivot=dict(front=(-6, -42), back=(14, -42)), parent="upper"),
    "mane": dict(front=["munage"], back=["fur-mune"], pivot=dict(front=(-6, -40), back=(24, -38)), parent="upper"),
    "tail": dict(front=["o1", "o2"], back=["tail-a", "tail-b"], pivot=dict(front=(21, -40), back=(-13, -33)), parent="upper"),
    # the paws stay on the floor and flatten as the body sinks onto them
    "ffeet": dict(front=["asi"], back=["foot-f"], pivot=dict(front=(-3, -1), back=(11, -5))),
    "hfeet": dict(front=["asi2"], back=["foot-b"], pivot=dict(front=(20, -7), back=(-9, -1))),
}
SWAPS = {"eyes": dict(front=("atama-overlay", {"open": "atama-eyes-open", "closed": "atama-eyes-closed"}))}

def sink(d, **more):
    """The body lowered d pixels on folding legs."""
    s = max(0.5, 1 - d / 16)
    return {"upper": dict(d=d, **more), "ffeet": dict(sy=s), "hfeet": dict(sy=s)}
def head(f=0, d=0, m=0.4): return {"head": dict(f=f, d=d), "mane": dict(f=f * m, d=d * m)}
def tail(a): return {"tail": dict(turn=a)}
REST = {}
SHUT = {"eyes": "closed"}

MOVES = {
    "Attack": dict(length=52, what="gathers itself back and low, then charges head down into the foe and strides back", poses=[
        (0, REST),
        (3, {**sink(2), "all": dict(f=-2), **head(0, -1), **tail(6)}),
        (7, {**sink(4), "all": dict(f=-5), **head(-1, 1), **tail(12)}),
        (14, {**sink(6), "all": dict(f=-6), **head(-1, 3), **tail(16)}),
        (18, {**sink(2), "all": dict(f=3), **head(3, 4), **tail(-10)}),
        (20, {**sink(1, sx=1.04), "all": dict(front=dict(f=10, d=-2), back=dict(f=9, d=-2)), **head(4, 5), **tail(-20)}),
        (23, {**sink(2, sx=1.05), "all": dict(front=dict(f=14), back=dict(f=12)), **head(4, 6), **tail(-26)}),
        (29, {**sink(3), "all": dict(front=dict(f=13), back=dict(f=11)), **head(3, 3), **tail(-12)}),
        (34, {"all": dict(f=8, d=-2), **head(0, -1), **tail(8)}),
        (39, {**sink(2), "all": dict(f=3), **tail(4)}),
        (44, REST)]),
    "Hit": dict(length=30, what="staggers back with its head thrown up and eyes shut, then steadies", poses=[
        (0, REST),
        (2, {"all": dict(f=-4), **head(-2, -3), **SHUT, **tail(10)}),
        (5, {**sink(3), "all": dict(f=-8), **head(-4, -4), **SHUT, **tail(20)}),
        (9, {**sink(1), "all": dict(f=-6), **head(-2, -2), **SHUT, **tail(10)}),
        (13, {**sink(3), "all": dict(f=-7), **head(-3, -3), **SHUT, **tail(16)}),
        (18, {"all": dict(f=-3), **head(-1, 0), **tail(6)}),
        (24, REST)]),
    "Faint": dict(length=60, what="sways, its legs fold under it, and its head drops to the floor between its paws", poses=[
        (0, REST),
        (5, {"all": dict(f=-2), **head(-1, 1), **SHUT, **tail(-5)}),
        (11, {"all": dict(f=1), **sink(2), **head(1, 3), **SHUT, **tail(-10)}),
        (17, {"all": dict(f=-1), **sink(4), **head(0, 7), **SHUT, **tail(-18)}),
        (22, {**sink(7), **head(1, 12), **SHUT, **tail(-30)}),
        (26, {**sink(10, sy=0.9), **head(2, 18, 0.2), **SHUT, **tail(-46)}),
        (30, {**sink(11, sy=0.78), **head(3, 25, 0.15), **SHUT, **tail(-64)}),
        (34, {**sink(11, sy=0.84), **head(3, 22, 0.15), **SHUT, **tail(-56)}),
        (38, {**sink(11, sy=0.76), **head(3, 26, 0.15), **SHUT, **tail(-68)})]),
}
