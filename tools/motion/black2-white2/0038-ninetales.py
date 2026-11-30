SPRITE = "black2-white2/0038-ninetales.spu"
# Ninetales: sits with its nine tails fanned toward the foe and its head turned over them.
# It gathers itself and lashes the whole fan forward, flinches back from a blow, and sinks down
# until it lies in a low heap with its head resting on its tails.
GROUPS = {
    # the tall fan of tails
    "fan": dict(front=["o01", "o02", "o03"], back=["tail-c", "tail-lb", "tail-la", "tail-ra", "tail-rb", "tail-rc"],
                pivot=dict(front=(-2, -5), back=(4, -3))),
    # chest, haunch and legs: sinks as one about the floor
    "torso": dict(front=["mune", "karada", "karada2", "asi"], back=["body", "leg", "foot", "tail-ba", "tail-bb"],
                  pivot=dict(front=(8, -6), back=(-14, -3))),
    "head": dict(front=["atama", "ataamke", "atamake02"], back=["head", "ear", "hair-a", "hair-b"],
                 pivot=dict(front=(12, -45), back=(-20, -35))),
    "mane": dict(front=["ataamke", "atamake02"], back=["hair-a", "hair-b"],
                 pivot=dict(front=(13, -57), back=(-14, -50)), parent="head"),
}
SWAPS = {"eyes": dict(front=("atama-overlay", {"open": "atama-eyes-open", "closed": "atama-eyes-closed"}))}

REST = {}
SHUT = {"eyes": "closed"}
def head(f=0, d=0, mane=0): return {"head": dict(f=f, d=d), "mane": dict(turn=mane)}
def fan(f=0, sx=1.0, sy=1.0): return {"fan": dict(f=f, sx=sx, sy=sy)}
def torso(sy): return {"torso": dict(sy=sy)}
def heap(fsy, tsy, drop, f=5, mane=-10):
    """Sunk down: the fan and the torso flattened, the head `drop` (front, back) pixels lower, on the tails."""
    return {**fan(sy=fsy, sx=1.06), **torso(tsy), **SHUT, "mane": dict(turn=mane),
            "head": dict(front=dict(f=f, d=drop[0]), back=dict(f=f, d=drop[1]))}

MOVES = {
    "Attack": dict(length=50, what="gathers its tails in, then lashes the whole fan at the foe and darts after it", poses=[
        (0, REST),
        (3, {"all": dict(f=-2), **fan(sx=0.96), **head(-1, 1)}),
        (7, {"all": dict(f=-4), **fan(sx=0.9, sy=0.96), **torso(0.95), **head(-2, 3, -8)}),
        (14, {"all": dict(f=-5), **fan(sx=0.87, sy=0.94), **torso(0.93), **head(-2, 4, -12)}),
        (18, {"all": dict(f=3, d=-2), **fan(f=3, sx=1.08, sy=1.03), **head(2, -1, 10)}),
        (21, {"all": dict(f=11, d=-3), **fan(f=5, sx=1.15, sy=1.06), **head(5, -2, 20)}),
        (26, {"all": dict(f=11), **fan(f=4, sx=1.1, sy=1.02), **head(5, 0, 14)}),
        (31, {"all": dict(f=6), **fan(f=1, sx=1.0), **torso(0.96), **head(1, 2, -6)}),
        (36, {"all": dict(f=2, d=-1), **fan(sx=0.97), **head(0, 0, -10)}),
        (41, {**head(0, 1, -4)}),
        (44, REST)]),
    "Hit": dict(length=30, what="knocked back, head snapped away with its eyes shut and its tails pressed in, then steadies", poses=[
        (0, REST),
        (2, {"all": dict(f=-4), **fan(sx=0.94), **head(-2, -2, 14), **SHUT}),
        (5, {"all": dict(f=-8), **fan(sx=0.88, sy=0.97), **torso(0.96), **head(-4, -3, 24), **SHUT}),
        (8, {"all": dict(f=-6), **fan(sx=0.93), **head(-3, -1, 12), **SHUT}),
        (12, {"all": dict(f=-7), **fan(sx=0.9), **torso(0.97), **head(-3, -2, 18), **SHUT}),
        (18, {"all": dict(f=-3), **fan(sx=0.97), **head(-1, 0, 6)}),
        (24, REST)]),
    "Faint": dict(length=60, what="sways, its head droops, and it sinks into a low heap with its head on its tails", poses=[
        (0, REST),
        (5, {"all": dict(f=-2), **head(-1, 2), **SHUT}),
        (11, {"all": dict(f=1), **head(1, 5, -6), **SHUT, **fan(sy=0.96)}),
        (17, {**heap(0.9, 0.92, (10, 7), 2)}),
        (23, {**heap(0.78, 0.8, (19, 12), 3)}),
        (28, {**heap(0.62, 0.68, (25, 17), 4, -16)}),
        (32, {**heap(0.5, 0.58, (32, 23), 5, -26)}),
        (36, {**heap(0.56, 0.62, (28, 20), 5, -18)}),
        (40, {**heap(0.52, 0.6, (30, 21), 5, -22)})]),
}
