SPRITE = "black2-white2/0058-growlithe.spu"
# Growlithe: a puppy on four legs. It crouches, pounces with a bark, and hops back; yelps backward when
# struck; and when it faints its legs give way until it lies flat on its belly, chin on the floor.
GROUPS = {
    # everything the legs carry
    "upper": dict(front=["karada", "atam", "munage", "o01"],
                  back=["karada1", "karada2a", "karada2b", "kata", "ke", "atama", "shippo", "r-asi1a", "p-u-foot-l1"],
                  pivot=dict(front=(4, -3), back=(0, -2))),
    "head": dict(front=["atam"], back=["atama"], pivot=dict(front=(2, -24), back=(10, -26)), parent="upper"),
    "ruff": dict(front=["munage"], back=["ke"], pivot=dict(front=(-2, -20), back=(16, -22)), parent="upper"),
    "tail": dict(front=["o01"], back=["shippo"], pivot=dict(front=(17, -28), back=(-7, -23)), parent="upper"),
    # the lower legs stay on the floor and shorten as the body sinks
    "ffeet": dict(front=["asi01"], back=["r-asi2", "l-asi2"], pivot=dict(front=(-2, -3), back=(8, -6))),
    "hfeet": dict(front=["asi02"], back=["r-asi1b", "p-u-foot-l2"], pivot=dict(front=(22, -9), back=(-10, -1))),
}
SWAPS = {
    "mouth": dict(front=("atam", {"shut": "atam", "open": "atam-2"}), back=("atama", {"shut": "l-asi2", "open": "l-asi2-2"})),
    "eyes": dict(front=("atam-overlay", {"open": "atam-eyes-open", "closed": "atam-eyes-closed",
                                         "bark": "atam-2-eyes-open", "bark-closed": "atam-2-eyes-closed"})),
}

def sink(d, **more):
    """The body lowered d pixels on bending legs."""
    s = max(0.4, 1 - d / 12)
    return {"upper": dict(d=d, **more), "ffeet": dict(sy=s), "hfeet": dict(sy=s)}
def head(f=0, d=0): return {"head": dict(f=f, d=d), "ruff": dict(f=f * 0.5, d=d * 0.5)}
def tail(a): return {"tail": dict(turn=a)}
REST = {}
SHUT = {"eyes": "closed"}
BARK = {"mouth": "open", "eyes": "bark"}
YELP = {"mouth": "open", "eyes": "bark-closed"}

MOVES = {
    "Attack": dict(length=46, what="crouches back, pounces at the foe with a bark, hops back", poses=[
        (0, REST),
        (3, {**sink(2), "all": dict(f=-1), **tail(8)}),
        (6, {**sink(4), "all": dict(f=-3), **head(-1, 1), **tail(16)}),
        (12, {**sink(5), "all": dict(f=-4), **head(-1, 2), **tail(22)}),
        (16, {"all": dict(f=4, d=-4), **head(2, -1), **tail(-12), **BARK}),
        (19, {"all": dict(f=11, d=-6), **head(3, 0), **tail(-24), **BARK}),
        (22, {"all": dict(f=13, d=-2), **head(3, 1), **tail(-28), **BARK}),
        (26, {**sink(3), "all": dict(f=13), **head(2, 2), **tail(-10)}),
        (31, {"all": dict(f=6, d=-3), **tail(10)}),
        (36, {**sink(2), **tail(5)}),
        (40, REST)]),
    "Hit": dict(length=28, what="knocked back with a yelp, head thrown up and eyes shut, then steadies", poses=[
        (0, REST),
        (2, {"all": dict(f=-4), **head(-2, -2), **YELP, **tail(14)}),
        (5, {**sink(2), "all": dict(f=-7), **head(-3, -3), **YELP, **tail(26)}),
        (8, {**sink(1), "all": dict(f=-5), **head(-2, -1), **SHUT, **tail(14)}),
        (12, {**sink(2), "all": dict(f=-6), **head(-3, -2), **SHUT, **tail(20)}),
        (17, {"all": dict(f=-3), **head(-1, 0), **tail(8)}),
        (22, REST)]),
    "Faint": dict(length=58, what="sways, its legs give way, and it drops flat on its belly with its chin on the floor", poses=[
        (0, REST),
        (5, {"all": dict(f=-2), **head(-1, 1), **SHUT, **tail(-6)}),
        (11, {"all": dict(f=1), **sink(1), **head(1, 2), **SHUT, **tail(-10)}),
        (17, {"all": dict(f=-1), **sink(3), **head(0, 4), **SHUT, **tail(-18)}),
        (22, {**sink(5), **head(1, 6), **SHUT, **tail(-30)}),
        (26, {**sink(7, sy=0.92), **head(2, 9), **SHUT, **tail(-45), "ffeet": dict(sy=0.45, f=2), "hfeet": dict(sy=0.45, f=-2)}),
        (30, {**sink(8, sy=0.82), **head(3, 12), **SHUT, **tail(-62), "ffeet": dict(sy=0.4, f=4), "hfeet": dict(sy=0.4, f=-3)}),
        (34, {**sink(8, sy=0.88), **head(3, 10), **SHUT, **tail(-55), "ffeet": dict(sy=0.4, f=4), "hfeet": dict(sy=0.4, f=-3)}),
        (38, {**sink(8, sy=0.8), **head(3, 13), **SHUT, **tail(-66), "ffeet": dict(sy=0.4, f=4), "hfeet": dict(sy=0.4, f=-3)})]),
}
