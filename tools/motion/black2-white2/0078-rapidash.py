SPRITE = "black2-white2/0078-rapidash.spu"
# Rapidash: a fire horse with a horn, drawn mid-stride with one front leg raised. Its body, neck and
# three standing legs are one drawing, so the body slides and squashes; the head, the raised leg and
# the flames move on it. It gathers itself back and low, then charges and drives its horn into the foe;
# shies back with its head up when struck; and when it faints its legs give way, it drops flat to the
# floor with its head down in front of it, and its flames gutter low.
GROUPS = {
    # body, neck and standing legs with their hooves and fetlock flames; it squashes about the hooves
    "body": dict(front=["karada", "hi03", "hi04", "hi06", "br-foot01", "bl-foot01", "pl-foot"],
                 back=["body01", "ef03", "ef04", "ef05"],
                 pivot=dict(front=(0, -3), back=(-3, -3))),
    "head": dict(front=["atama"], back=["head01"], pivot=dict(front=(-16, -48), back=(14, -47)), parent="body"),
    # the two long flames, each turning about where it leaves the body
    "mane": dict(front=["hi02"], back=["ef02"], pivot=dict(front=(-18, -56), back=(16, -56)), parent="body"),
    "tail": dict(front=["hi01"], back=["ef01"], pivot=dict(front=(-8, -40), back=(10, -36)), parent="body"),
    # the raised front leg (its flame rides on it): upper from the shoulder, lower from the knee
    "leg": dict(front=["asi01", "hi05"], back=["leg01", "ef06"], pivot=dict(front=(-15, -31), back=(10, -28)), parent="body"),
    "leg-low": dict(front=["asi02"], back=["leg02"], pivot=dict(front=(-27, -21), back=(20, -19)), parent="leg"),
}
SWAPS = {"eyes": dict(front=("atama-overlay", {"open": "atama-eyes-open", "closed": "atama-eyes-closed"}),
                      back=("head01-overlay", {"open": "head01-eyes-open", "closed": "head01-eyes-closed"}))}

REST = {}
SHUT = {"eyes": "closed"}

def body(sy=1.0, sx=1.0, turn=0): return {"body": dict(sy=sy, sx=sx, turn=turn)}
def head(f=0, d=0, turn=0, sy=1.0):
    """The head slid on the neck; it keeps its own shape whatever the body's squash (sy is the body's).
    From behind the mane hangs in front of it, so there it goes back and up only half as far."""
    return {"head": dict(front=dict(f=f, d=d / sy, turn=turn, sy=1 / sy),
                         back=dict(f=f / 2 if f < 0 else f, d=(d / 2 if d < 0 else d) / sy, turn=turn, sy=1 / sy))}
def leg(up, low=0): return {"leg": dict(turn=up), "leg-low": dict(turn=low)}
def fire(mane, tail=None):
    """The long flames swung up (positive) or pressed down. From behind the mane hangs over the head: it swings less."""
    return {"mane": dict(front=dict(turn=mane), back=dict(turn=mane * 0.4)), "tail": dict(turn=mane if tail is None else tail)}

def flat(sy, d=0, hd=0, hf=0, hs=1.0, fl=1.0, sx=1.0, up=0, low=0):
    """Legs given way: the body flattened to `sy` and dropped `d`; the head `hd` down the neck at scale `hs`,
    the mane settling on the neck; the two long flames shrunk to `fl` of their size."""
    def at(scale, down, f): return dict(sy=scale / sy, sx=scale / sx, d=down / sy, f=f)
    return {"body": dict(sy=sy, sx=sx, d=d),
            "head": dict(front=at(hs, hd, hf), back=at(hs, hd - 2, hf / 2)),
            "mane": dict(front=at(fl, hd * 0.4, 0), back=at(fl, hd * 0.4, 0)),
            "tail": dict(sy=fl / sy, sx=fl / sx), **leg(up, low), **SHUT}

MOVES = {
    # the long flames keep the Idle's flicker, so the last tick of a move shows them at another moment of it
    # than tick 0 does: within 40 to 60 ticks no length brings both views' flames round to their first drawings
    "Attack": dict(length=46, what="gathers itself back and low, then charges and drives its horn into the foe", poses=[
        (0, REST),
        (3, {"all": dict(f=-2), **body(0.96), **head(-1, 0, sy=0.96), **leg(8, -6), **fire(4)}),
        (6, {"all": dict(f=-5), **body(0.91), **head(-2, -1, sy=0.91), **leg(16, -12), **fire(8)}),
        (10, {"all": dict(f=-6), **body(0.88), **head(-3, -2, sy=0.88), **leg(22, -18), **fire(11)}),
        (14, {"all": dict(f=-6), **body(0.9), **head(-2, 0, sy=0.9), **leg(18, -14), **fire(9)}),
        (16, {"all": dict(f=3, d=-2), **body(1.03, 1.0, 5), **head(3, 3, sy=1.03), **leg(-25, -20), **fire(-4)}),
        (19, {"all": dict(f=10), **body(1.0, 1.03), **head(4, 5, 8), **leg(-40, -30), **fire(-8, -6)}),
        (23, {"all": dict(f=10), **body(0.96), **head(3, 4, sy=0.96), **leg(-25, -10), **fire(6, 5)}),
        (28, {"all": dict(f=8), **head(1, 1), **leg(-8), **fire(3)}),
        (33, {"all": dict(f=5, d=-1), **leg(8, -6)}),
        (38, {"all": dict(f=2)}),
        (42, REST)]),
    "Hit": dict(length=33, what="shies back with its head thrown up and its eyes shut, the raised leg flailing", poses=[
        (0, REST),
        (2, {"all": dict(f=-5), **body(1.03, 1.0, -7), **head(-2, -2, sy=1.03), **leg(-20, 20), **fire(8), **SHUT}),
        (5, {"all": dict(f=-9), **body(0.95), **head(-4, -4, sy=0.95), **leg(-38, 36), **fire(14), **SHUT}),
        (9, {"all": dict(f=-8), **body(0.97), **head(-2, -2, sy=0.97), **leg(-24, 20), **fire(6), **SHUT}),
        (13, {"all": dict(f=-9), **body(0.95), **head(-3, -3, sy=0.95), **leg(-32, 30), **fire(10), **SHUT}),
        (17, {"all": dict(f=-7), **head(-1, -1), **leg(-14, 10), **fire(4), **SHUT}),
        (21, {"all": dict(f=-4), **leg(-6)}),
        (25, {"all": dict(f=-2, d=-1)}),
        (28, REST)]),
    "Faint": dict(length=60, what="sways, its legs give way, it drops flat to the floor with its head down, and its flames gutter low", poses=[
        (0, REST),
        (5, {"all": dict(f=-2), **head(-1, 1), **fire(4), **SHUT}),
        (11, {"all": dict(f=1), **flat(0.95, 0, 3, 0, 1.0, 0.95)}),
        (17, {**flat(0.86, 0, 5, 1, 1.0, 0.9, up=10, low=10)}),
        (21, {**flat(0.72, 2, 8, 2, 0.95, 0.84, up=20, low=25)}),
        (24, {**flat(0.6, 4, 11, 3, 0.9, 0.78, up=30, low=40)}),
        (27, {**flat(0.46, 6, 15, 4, 0.85, 0.72, 1.06, up=40, low=60)}),
        (30, {**flat(0.56, 5, 12, 4, 0.85, 0.68, 1.03, up=40, low=60)}),
        (33, {**flat(0.5, 6, 15, 3, 0.85, 0.62, 1.05, up=40, low=60)}),
        (40, {**flat(0.5, 6, 15, 3, 0.85, 0.54, 1.05, up=40, low=60)}),
        (48, {**flat(0.5, 6, 15, 3, 0.85, 0.48, 1.05, up=40, low=60)})]),
}
