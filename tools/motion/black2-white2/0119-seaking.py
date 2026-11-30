SPRITE = "black2-white2/0119-seaking.spu"
# Seaking: a heavy fish with a drill horn and a tall veil tail, hanging in the air. It hauls back, then
# plunges forward horn first; is knocked back nose up when struck; and faints by sinking to the floor
# and keeling over belly up, its tail flopped flat. It has no closed-eye drawing: its mouth gapes instead.
PIVOT = dict(front=(-5, -36), back=(12, -48))          # the middle of the body: it has no feet
GROUPS = {
    # both tail fins swing about the tail's root; each also turns about its own base (used when it is belly up)
    "tail": dict(front=["tail", "tail1"], back=["tail-r", "tail-l"], pivot=dict(front=(8, -34), back=(-3, -42))),
    "t-a": dict(front=["tail"], back=["tail-r"], pivot=dict(front=(7, -29), back=(-5, -42)), parent="tail"),
    "t-b": dict(front=["tail1"], back=["tail-l"], pivot=dict(front=(23, -23), back=(-11, -39)), parent="tail"),
    "fin": dict(front=["hand-r"], back=["hand"], pivot=dict(front=(2, -29), back=(15, -43))),
    "fin-far": dict(front=["hand-l"], back=[], pivot=dict(front=(-10, -27), back=(0, 0))),
    "dorsal": dict(front=["sebire"], back=["sebire"], pivot=dict(front=(0, -47), back=(8, -54))),
}
SWAPS = {"mouth": dict(front=("mouth", {"shut": "mouth", "open": "mouth-2"}), back=("mouth", {"shut": "mouth", "open": "mouth-2"}))}

REST = {}
GAPE = {"mouth": "open"}
def tail(turn=0, wide=1.0): return {"tail": dict(turn=turn, sx=wide)}
def fins(s=1.0, turn=0): return {"fin": dict(sy=s, turn=turn), "fin-far": dict(sy=s, turn=turn)}
def sink(front, back, **more): return {"all": dict(front=dict(d=front, **more), back=dict(d=back, **more))}
def belly(front, back, flop=1.0, s=-1.0):
    """Belly up: flipped top to bottom about its middle, and the tail, now hanging, swung to trail along the
    floor behind it. The two views draw the tail differently, so each has its own angle (screen degrees)."""
    rf, rb = 45 * flop, -24 * flop
    return {"all": dict(front=dict(sy=s, d=front), back=dict(sy=s, d=back)), **GAPE,
            "tail": dict(front=dict(rot=rf), back=dict(rot=rb)),
            "t-a": dict(front=dict(rot=-2 * rf), back=dict(rot=-2 * rb)), "t-b": dict(front=dict(rot=-2 * rf), back=dict(rot=-2 * rb))}

MOVES = {
    "Attack": dict(length=48, what="hauls back and up, plunges forward and down horn first, swims back", poses=[
        (0, REST),
        (3, {"all": dict(f=-3, d=-1, sx=0.96), **tail(6), **fins(0.8)}),
        (6, {"all": dict(f=-7, d=-4, sx=0.91, sy=1.05), **tail(14), **fins(0.6), "mouth": "shut"}),
        (13, {"all": dict(f=-10, d=-6, sx=0.88, sy=1.07), **tail(20), **fins(0.5), "mouth": "shut"}),
        (16, {"all": dict(f=2, d=-3, turn=10), **tail(-10, 0.9), **fins(0.5), **GAPE}),
        (19, {"all": dict(f=14, d=3, turn=12, sx=1.04), **tail(-14, 0.85), **fins(0.45), **GAPE}),
        (22, {"all": dict(f=15, d=4, sx=1.06, sy=0.96), **tail(-6, 0.9), **fins(0.6), **GAPE}),
        (27, {"all": dict(f=13, d=2), **tail(8), **fins(1.1), **GAPE}),
        (32, {"all": dict(f=7, sx=0.97), **tail(12), **fins(0.8)}),
        (37, {"all": dict(f=2), **tail(-5), **fins(0.9)}),
        (42, REST)]),
    "Hit": dict(length=30, what="knocked back nose up, mouth agape, wobbles, steadies", poses=[
        (0, REST),
        (2, {"all": dict(f=-6, turn=-10, sx=0.93), **GAPE, **tail(-12, 0.9), **fins(1.2, -12)}),
        (5, {"all": dict(f=-10, d=-1, turn=-15, sx=0.9), **GAPE, **tail(-16, 0.85), **fins(1.25, -18)}),
        (8, {"all": dict(f=-8, turn=-6), **GAPE, **tail(-6), **fins(1.1, -6)}),
        (11, {"all": dict(f=-9, turn=-10), **GAPE, **tail(8, 0.9), **fins(1.15, -10)}),
        (15, {"all": dict(f=-6, turn=-3), **GAPE, **tail(5), **fins(0.9)}),
        (20, {"all": dict(f=-3), **tail(-4), **fins(0.8)}),
        (25, REST)]),
    "Faint": dict(length=62, what="shudders, sinks to the floor, keels over belly up with its tail flopped flat", poses=[
        (0, REST),
        (5, {"all": dict(f=-3, sx=0.95), **GAPE, **tail(-8), **fins(0.7)}),
        (10, {"all": dict(f=-1, turn=6), **GAPE, **tail(6), **fins(0.6)}),
        (15, {"all": dict(f=-2, d=-2, turn=-8), **GAPE, **tail(-10), **fins(0.5)}),
        (20, {**sink(5, 5), **GAPE, **tail(8), **fins(0.6, -10)}),
        (25, {**sink(12, 12), **GAPE, **tail(13), **fins(0.7, -15)}),
        (30, {**sink(19, 20, sy=0.94), **GAPE, **tail(16), **fins(0.5)}),
        (35, {**sink(27, 31, sy=0.55), **GAPE, **tail(10), **fins(0.5)}),
        (38, belly(20, 34, flop=0.4, s=-0.55)),
        (41, belly(14, 24, flop=0.8)),
        (45, belly(12, 22, flop=0.6)),
        (49, belly(14, 24))]),
}
