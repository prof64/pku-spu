SPRITE = "black2-white2/0082-magneton.spu"
# Magneton: three Magnemite floating as one. It draws back with its magnets cocked and rams forward as a block,
# is jolted back with all three eyes shut when struck, and drops out of the air: the two lower units land and
# the top one rolls off behind them.
# Units: "top"; "lead" (the lower one on the foe's side); "rear" (the lower one away from the foe).
GROUPS = {
    "top": dict(front=["body3b", "h", "part-3"], back=["body-2", "b1-hand1", "b1-hand2"],
                pivot=dict(front=(1, -58), back=(-4, -58))),
    "lead": dict(front=["body2b", "part-7", "part-1"], back=["body", "b2-hand2", "b2-hand1"],
                 pivot=dict(front=(-10, -42), back=(9, -45))),
    "rear": dict(front=["body4b", "part-0", "part-2"], back=["body-3", "b3-hand2", "b3-hand1", "b3-neji"],
                 pivot=dict(front=(9, -38), back=(-8, -39))),
    # each magnet turns where it joins its unit
    "top-fore": dict(front=["h"], back=["b1-hand2"], pivot=dict(front=(-7, -60), back=(3, -61)), parent="top"),
    "top-aft": dict(front=["part-3"], back=["b1-hand1"], pivot=dict(front=(10, -52), back=(-11, -53)), parent="top"),
    "lead-fore": dict(front=["part-7"], back=["b2-hand2"], pivot=dict(front=(-18, -40), back=(17, -46)), parent="lead"),
    "lead-low": dict(front=["part-1"], back=["b2-hand1"], pivot=dict(front=(-9, -35), back=(10, -38)), parent="lead"),
    "rear-aft": dict(front=["part-2"], back=["b3-hand1"], pivot=dict(front=(17, -34), back=(-15, -38)), parent="rear"),
    "rear-low": dict(front=["part-0"], back=["b3-hand2"], pivot=dict(front=(4, -31), back=(-2, -31)), parent="rear"),
}
# the back view shows no eyes
SWAPS = {
    "eye-top": dict(front=("body3b-overlay", {"open": "body3b-eyes-open", "closed": "body3b-eyes-closed"})),
    "eye-lead": dict(front=("body2b-overlay", {"open": "body2b-eyes-open", "closed": "body2b-eyes-closed"})),
    "eye-rear": dict(front=("body4b-overlay", {"open": "body4b-eyes-open", "closed": "body4b-eyes-closed"})),
}
REST = {}
SHUT = {"eye-top": "closed", "eye-lead": "closed", "eye-rear": "closed"}
def mags(fore, aft=None, low=None):
    aft = fore if aft is None else aft; low = fore if low is None else low
    return {"top-fore": dict(turn=fore), "lead-fore": dict(turn=fore), "top-aft": dict(turn=aft), "rear-aft": dict(turn=aft),
            "lead-low": dict(turn=low), "rear-low": dict(turn=low)}
DROOP = mags(25, -25, 0)
# on the floor: how far the whole thing drops for its lowest magnet to touch down, per view
def drop(k=1.0, extra=0): return dict(front=dict(d=18 * k + extra), back=dict(d=19 * k + extra))
# the top unit's way down: screen pixels from its place on the other two, rolling away from the foe
def roll(x, y, turn): return dict(front=dict(x=x, y=y, turn=turn), back=dict(x=3 - x, y=y, turn=turn))

MOVES = {
    "Attack": dict(length=46, what="draws back with its magnets cocked, rams forward as one block, drifts back", poses=[
        (0, REST),
        (3, {"all": dict(f=-2, d=-1), **mags(-8)}),
        (6, {"all": dict(f=-5, d=-3), **mags(-20)}),
        (12, {"all": dict(f=-7, d=-4), "top": dict(d=-1), **mags(-30)}),
        (16, {"all": dict(f=3, d=-1), **mags(10)}),
        (18, {"all": dict(f=11, d=1), "lead": dict(f=2), "top": dict(f=1, d=1), **mags(30)}),
        (22, {"all": dict(f=13, d=1), "lead": dict(f=1), "top": dict(d=2), "rear": dict(f=1), **mags(35)}),
        (27, {"all": dict(f=9), **mags(15)}),
        (31, {"all": dict(f=4, d=-1), **mags(-5)}),
        (36, {"all": dict(f=-1), **mags(-8)}),
        (40, REST)]),
    "Hit": dict(length=30, what="jolted back, eyes shut, the three units knocked askew, then pulls together", poses=[
        (0, REST),
        (2, {"all": dict(f=-5, d=-1), **SHUT, "top": dict(f=-1), "rear": dict(d=1), **mags(-25)}),
        (5, {"all": dict(f=-9, d=-2), **SHUT, "top": dict(f=-2, d=-1), "rear": dict(d=1), **mags(-40)}),
        (9, {"all": dict(f=-7), **SHUT, "top": dict(f=-1), **mags(-20)}),
        (13, {"all": dict(f=-8, d=-1), **SHUT, "top": dict(f=-2), "rear": dict(d=1), **mags(-30)}),
        (17, {"all": dict(f=-4), **SHUT, **mags(-10)}),
        (22, {"all": dict(f=-1), **mags(5)}),
        (25, REST)]),
    "Faint": dict(length=60, what="flickers, drops to the floor, and the top unit rolls off behind the other two", poses=[
        (0, REST),
        (4, {"all": dict(d=-2), **SHUT, **mags(10, -10, 0)}),
        (9, {"all": dict(d=2), "top": dict(d=1), **SHUT, **DROOP}),
        (13, {"all": dict(d=-1), **SHUT, **DROOP}),
        (18, {"all": drop(0.35), "top": dict(d=1), **SHUT, **DROOP}),
        (21, {"all": drop(0.75), "top": dict(d=1), **SHUT, **DROOP}),
        (24, {"all": drop(), "top": dict(d=3), "lead": dict(d=2), **SHUT, **DROOP}),
        (27, {"all": drop(1, -3), "top": roll(5, -2, -20), "lead": dict(d=4), **SHUT, **DROOP}),
        (30, {"all": drop(), "top": roll(14, 3, -45), "lead": dict(d=6), **SHUT, **DROOP}),
        (33, {"all": drop(), "top": roll(23, 12, -90), "lead": dict(d=6), **SHUT, **DROOP}),
        (36, {"all": drop(), "top": roll(29, 19, -90), "lead": dict(d=6), **SHUT, **DROOP}),
        (40, {"all": drop(), "top": roll(31, 16, -90), "lead": dict(d=6), **SHUT, **DROOP}),
        (44, {"all": drop(), "top": roll(31, 19, -90), "lead": dict(d=6), **SHUT, **DROOP})]),
}
