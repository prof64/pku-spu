SPRITE = "black2-white2/0111-rhyhorn.spu"
# Rhyhorn: a four-legged rock rhino. It paws the ground and rams horn first, jolts back when struck,
# and its legs give way front first until it lies on its belly with its head on the floor.
GROUPS = {
    # the armored trunk: slides and squashes above the legs
    "body": dict(front=["body1", "body2", "body3", "body4", "body", "bodya", "body5"],
                 back=["parts01", "parts02", "parts03", "parts04", "body02", "body01", "parts05"],
                 pivot=dict(front=(0, -9), back=(0, -6))),
    "head": dict(front=["head01"], back=["head01"], pivot=dict(front=(-8, -26), back=(10, -28)), parent="body"),
    # legs stay on the floor: each squashes about its own foot
    "leg-f": dict(front=["pr-leg01"], back=["pr-leg01", "pr-foot01"], pivot=dict(front=(-24, -3), back=(24, -7))),
    "leg-m": dict(front=["pl-leg01", "pl-foot01"], back=["br-leg01", "br-foot01"], pivot=dict(front=(-5, -1), back=(5, -1))),
    "leg-r": dict(front=["bl-leg01"], back=["bl-leg01", "bl-foot01"], pivot=dict(front=(19, -8), back=(-20, -4))),
}
SWAPS = {"eyes": dict(front=("head01-overlay", {"open": "head01-eyes-open", "closed": "head01-eyes-closed"}),
                      back=("head01-overlay", {"open": "head01-eyes-open", "closed": "head01-eyes-closed"}))}
REST = {}
SHUT = {"eyes": "closed"}

def coil(f, sy, hd, hf=0, paw=False):
    p = {"all": dict(f=f), "body": dict(sy=sy), "head": dict(d=hd, f=hf)}
    if paw: p["leg-f"] = dict(d=-3, f=-2)
    return p

def down(k, bounce=0):
    """k from 0 to 1: how far the belly has dropped; the legs fold under it."""
    return {"body": dict(front=dict(d=7 * k - bounce, sy=1 - 0.12 * k, sx=1 + 0.04 * k), back=dict(d=5 * k - bounce, sy=1 - 0.12 * k, sx=1 + 0.04 * k)),
            "leg-f": dict(sy=1 - 0.55 * k, f=3 * k), "leg-m": dict(sy=1 - 0.5 * k), "leg-r": dict(sy=1 - 0.4 * k, f=-2 * k), **SHUT}

MOVES = {
    "Attack": dict(length=54, what="paws the ground, lowers its horn and rams forward", poses=[
        (0, REST), (3, coil(-2, 0.97, 1)), (6, coil(-4, 0.94, 2, -1, paw=True)), (9, coil(-5, 0.93, 3, -1)),
        (12, coil(-5, 0.92, 4, -1, paw=True)), (15, coil(-6, 0.88, 5, -2)),
        (19, {"all": dict(f=3, d=-2), "body": dict(sy=1.03), "head": dict(f=2, d=2), "leg-f": dict(f=2, d=-2), "leg-r": dict(f=-2)}),
        (22, {"all": dict(f=10, d=-2), "body": dict(sy=1.02), "head": dict(f=4, d=1), "leg-f": dict(f=3, d=-2), "leg-r": dict(f=-3)}),
        (25, {"all": dict(f=14), "body": dict(sy=0.96), "head": dict(f=6, d=-3)}),
        (29, {"all": dict(f=13), "body": dict(sy=0.98), "head": dict(f=5, d=-4)}),
        (34, {"all": dict(f=8), "head": dict(f=2, d=-1), "leg-m": dict(d=-2)}),
        (39, {"all": dict(f=4), "leg-f": dict(d=-2)}),
        (44, {"all": dict(f=1), "body": dict(sy=0.98)}), (48, REST)]),
    "Hit": dict(length=30, what="jolts back with its head thrown up and its eyes shut", poses=[
        (0, REST),
        (2, {"all": dict(f=-4, d=-1), "body": dict(sy=0.96), "head": dict(f=-2, d=-3), **SHUT}),
        (5, {"all": dict(f=-8), "body": dict(sy=0.92, sx=1.03), "head": dict(f=-3, d=-5), "leg-f": dict(d=-2), **SHUT}),
        (9, {"all": dict(f=-6), "body": dict(sy=0.95), "head": dict(f=-2, d=-2), **SHUT}),
        (13, {"all": dict(f=-7), "body": dict(sy=0.94), "head": dict(f=-3, d=-3), **SHUT}),
        (17, {"all": dict(f=-5), "head": dict(f=-1, d=-1), **SHUT}),
        (21, {"all": dict(f=-2), "body": dict(sy=0.98)}), (25, REST)]),
    "Faint": dict(length=60, what="reels, its legs give way front first, and it drops onto its belly with its head on the floor", poses=[
        (0, REST),
        (5, {"all": dict(f=-2), "head": dict(d=-2), **SHUT}),
        (10, {"all": dict(f=-3), "head": dict(d=-3, f=-1), **SHUT}),
        (15, {"all": dict(f=-1), "body": dict(sy=0.97), "head": dict(d=1), **SHUT}),
        (20, {**down(0.3), "head": dict(d=4, f=1), "leg-r": dict()}),
        (24, {**down(0.6), "head": dict(d=5, f=2), "leg-r": dict(sy=0.9)}),
        (27, {**down(1.0), "head": dict(front=dict(d=1, f=3), back=dict(d=3, f=3))}),
        (30, {**down(1.0, bounce=2), "head": dict(front=dict(d=-1, f=3), back=dict(d=1, f=3))}),
        (34, {**down(1.0), "head": dict(front=dict(d=1, f=3), back=dict(d=3, f=3))})]),
}
