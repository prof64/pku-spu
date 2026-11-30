SPRITE = "black2-white2/0144-articuno.spu"
# Articuno: a tall ice bird standing with its wings spread. It attacks by crouching back and lunging beak
# first as its wings snap up; staggers back with its eyes shut when struck; and faints by letting its
# wings sag, then toppling forward onto the floor with the wings folded back along its body.
# Wings and tail streamers are named by the side of the screen they are on (the same side in both views).
GROUPS = {
    # everything above the feet and shins: squashes about the feet
    "upper": dict(front=["part-1", "mune", "mouse2", "mouse1", "hear", "foot-r2", "onaka", "body", "foot-l2",
                         "wing-l1", "wing-l2", "uneune2", "tail1a"],
                  back=["tail02", "tail01", "r-wings01", "r-wings02", "body01", "body02", "l-wings01", "l-wings2"],
                  pivot=dict(front=(1, -6), back=(5, -4))),
    "wl": dict(front=["wing-l1", "wing-l2"], back=["l-wings01", "l-wings2"], pivot=dict(front=(-4, -37), back=(-3, -38)), parent="upper"),
    "wr": dict(front=["part-1"], back=["r-wings01", "r-wings02"], pivot=dict(front=(8, -35), back=(8, -38)), parent="upper"),
    "crest": dict(front=["hear"], back=[], pivot=dict(front=(2, -51), back=(0, 0)), parent="upper"),
    "tl": dict(front=["uneune2"], back=["tail01"], pivot=dict(front=(6, -10), back=(4, -14)), parent="upper"),
    "tr": dict(front=["tail1a"], back=["tail02"], pivot=dict(front=(9, -12), back=(-2, -16)), parent="upper"),
}
# The Idle flaps by swapping each wing between its spread drawing and a raised one; the moves choose.
SWAPS = {
    "eyes": dict(front=("body-overlay", {"open": "body-eyes-open", "closed": "body-eyes-closed"}),
                 back=("body01-overlay", {"open": "body01-eyes-open", "closed": "body01-eyes-closed"})),
    "wa": dict(front=("part-1", {"spread": "part-1", "up": "part-1-2"}), back=("r-wings01", {"spread": "r-wings01", "up": "r-wings01-2"})),
    "wb": dict(front=("wing-l1", {"spread": "wing-l1", "up": "wing-l1-2"}), back=("r-wings02", {"spread": "r-wings02", "up": "r-wings02-2"})),
    "wc": dict(back=("l-wings01", {"spread": "l-wings01", "up": "l-wings01-2"})),
    "wd": dict(back=("l-wings2", {"spread": "l-wings2", "up": "r-wings02-2"})),
}

def wings(state): return {"wa": state, "wb": state, "wc": state, "wd": state}
def flap(a, sx=1.0):
    """Both wings up by a degrees (down if negative), narrowed to sx."""
    return {"wl": dict(rot=a, sx=sx), "wr": dict(rot=-a, sx=sx)}
def tails(a): return {"tl": dict(rot=a), "tr": dict(rot=-a)}
REST = {}
SHUT = {"eyes": "closed"}
UP = wings("up")

def fallen(k, lift, wl, wr, tl, tr, tld=0, trd=0):
    """Toppling toward the foe: k of a quarter turn about the feet, lifted so the chest meets the floor,
    slid back so the head stays in the frame; each wing and streamer turned (screen degrees) per view."""
    return {"all": dict(front=dict(turn=90 * k, d=lift[0] * k, x=17 * k), back=dict(turn=90 * k, d=lift[1] * k, x=-3 * k)),
            "wl": dict(front=dict(rot=wl[0]), back=dict(rot=wl[1])), "wr": dict(front=dict(rot=wr[0]), back=dict(rot=wr[1])),
            "tl": dict(front=dict(rot=tl[0], y=tld), back=dict(rot=tl[1])), "tr": dict(front=dict(rot=tr[0], y=trd), back=dict(rot=tr[1])),
            **SHUT}

MOVES = {
    "Attack": dict(length=44, what="crouches back, then lunges beak first as its wings snap up", poses=[
        (0, REST),
        (3, {"all": dict(f=-1), "upper": dict(sy=0.96), **flap(-6)}),
        (6, {"all": dict(f=-3), "upper": dict(sy=0.92), **flap(-12), "crest": dict(turn=-12), **tails(6)}),
        (12, {"all": dict(f=-4), "upper": dict(sy=0.90), **flap(-15), "crest": dict(turn=-16), **tails(8)}),
        (15, {"all": dict(f=3, d=-3), "upper": dict(sy=1.05), **flap(5, 0.75), **tails(-4)}),
        (17, {"all": dict(f=9, d=-4), "upper": dict(sy=1.05), **UP, "crest": dict(turn=14), **tails(-10)}),
        (19, {"all": dict(f=13, d=-1), "upper": dict(sy=0.98), **UP, "crest": dict(turn=18), **tails(-12)}),
        (22, {"all": dict(f=12), "upper": dict(sy=0.94), **UP, "crest": dict(turn=10), **tails(-6)}),
        (28, {"all": dict(f=7, d=-3), "upper": dict(sy=1.0), **flap(4, 0.75)}),
        (32, {"all": dict(f=2, d=-1), "upper": dict(sy=0.97), **flap(-6)}),
        (36, REST)]),
    "Hit": dict(length=28, what="staggers back, eyes shut, wings jolted", poses=[
        (0, REST),
        (2, {"all": dict(f=-4), "upper": dict(sy=0.95), **SHUT, **flap(8), "crest": dict(turn=-20), **tails(-8)}),
        (5, {"all": dict(f=-7), "upper": dict(sy=0.93), **SHUT, **flap(13), "crest": dict(turn=-30), **tails(-12)}),
        (8, {"all": dict(f=-5), "upper": dict(sy=0.96), **SHUT, **flap(6), "crest": dict(turn=-18), **tails(-6)}),
        (11, {"all": dict(f=-6), "upper": dict(sy=0.94), **SHUT, **flap(10), "crest": dict(turn=-24), **tails(-9)}),
        (15, {"all": dict(f=-3), "upper": dict(sy=0.98), **SHUT, **flap(-6), "crest": dict(turn=-8)}),
        (19, {"all": dict(f=-1), **flap(-3)}),
        (23, REST)]),
    "Faint": dict(length=60, what="its wings sag, then it topples forward and lies still, wings folded back", poses=[
        (0, REST),
        (5, {"upper": dict(sy=0.97), **SHUT, **flap(-8), "crest": dict(turn=-10)}),
        (10, {"all": dict(f=-1), **SHUT, **flap(4)}),
        (15, {"upper": dict(sy=0.94), **SHUT, **flap(-20), **tails(-6), "crest": dict(turn=-14)}),
        (20, {"upper": dict(sy=0.90), **SHUT, **flap(-35), **tails(-10), "crest": dict(turn=-18)}),
        # back view: the right wing leads the fall, so it swings up and over the body (as the front's left
        # wing does) to its folded place, rather than down through the floor
        (24, fallen(0.35, (-10, -14), (60, -50), (40, -72), (30, -30), (30, -30))),
        (27, fallen(0.7, (-10, -14), (120, -100), (80, -143), (60, -60), (60, -60))),
        (30, fallen(1.0, (-10, -14), (180, -150), (120, 155), (90, -90), (90, -90))),
        (33, fallen(1.0, (-12, -16), (175, -145), (115, 150), (90, -90), (90, -90))),
        (36, fallen(1.0, (-10, -14), (180, -150), (120, 155), (90, -90), (90, -90)))]),
}
