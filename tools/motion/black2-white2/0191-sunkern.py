SPRITE = "black2-white2/0191-sunkern.spu"
# Sunkern: a seed with a sprout on top and no limbs. It attacks by crouching and hopping head first into
# the foe, bounces back when struck, and when it faints its sprout wilts and it tips over onto its side.
# Squash and stretch about the bottom of the seed; it rocks over onto its side about the same point.
PIVOT = dict(front=(2, 0), back=(3, 0))
GROUPS = {
    # the stem and both leaves, rocking about where the stem enters the seed
    "sprout": dict(front=["leaf-c", "leaf-l", "leaf-r"], back=["leaf-c", "leaf-l", "leaf-r"],
                   pivot=dict(front=(3, -19), back=(1, -18))),
    # each leaf about the top of the stem; the near leaf is the one on the foe's side
    "leaf-near": dict(front=["leaf-l"], back=["leaf-r"], pivot=dict(front=(5, -24), back=(0, -24)), parent="sprout"),
    "leaf-far": dict(front=["leaf-r"], back=["leaf-l"], pivot=dict(front=(5, -24), back=(-1, -24)), parent="sprout"),
}
# the back view has no face, so only the front swaps its eyes
SWAPS = {"eyes": dict(front=("head-overlay", {"open": "head-eyes-open", "closed": "head-eyes-closed"}))}

REST = {}
SHUT = {"eyes": "closed"}
def leaves(near, far): return {"leaf-near": dict(turn=near), "leaf-far": dict(turn=far)}
def blown(a): return leaves(a, a)                  # both leaves swept the same way (+ toward the foe)
def droop(a): return leaves(a, -a)                 # both leaves hanging down
def body(sx=1.0, sy=1.0, **kw): return dict(sx=sx, sy=sy, **kw)
# rocked over away from the foe, lifted d, and slid `over` pixels toward the foe so it stays in frame
def tipped(turn, d, over, back_d=None):
    return {"all": dict(front=dict(turn=turn, d=d, x=-over), back=dict(turn=turn, d=d if back_d is None else back_d, x=over))}

MOVES = {
    "Attack": dict(length=48, what="crouches with its sprout swept back, hops head first into the foe, bounces back", poses=[
        (0, REST),
        (3, {"all": body(1.06, 0.92), "sprout": dict(turn=-8), **blown(-8)}),
        (6, {"all": body(1.12, 0.84), **SHUT, "sprout": dict(turn=-18), **blown(-16)}),
        (12, {"all": body(1.15, 0.8), **SHUT, "sprout": dict(turn=-22), **blown(-20)}),
        (15, {"all": body(0.9, 1.12, f=4, d=-8), "sprout": dict(turn=-26), **blown(-22)}),
        (18, {"all": body(0.94, 1.06, f=9, d=-7), "sprout": dict(turn=-14), **blown(-12)}),
        (21, {"all": body(1.14, 0.86, f=13), "sprout": dict(turn=24), **blown(22)}),
        (25, {"all": body(1.06, 0.93, f=13), "sprout": dict(turn=14), **blown(12)}),
        (30, {"all": body(0.96, 1.06, f=7, d=-5), "sprout": dict(turn=-10), **blown(-8)}),
        (34, {"all": body(1.08, 0.9, f=2), "sprout": dict(turn=8), **blown(6)}),
        (38, {"all": body(1.02, 0.97), "sprout": dict(turn=3)}),
        (42, REST)]),
    "Hit": dict(length=30, what="knocked back with its eyes shut, its sprout whipping, then steadies", poses=[
        (0, REST),
        (2, {"all": body(0.9, 1.1, f=-5, d=-3), **SHUT, "sprout": dict(turn=24), **blown(14)}),
        (5, {"all": body(1.12, 0.86, f=-7), **SHUT, "sprout": dict(turn=10), **blown(6)}),
        (9, {"all": body(0.96, 1.04, f=-7), **SHUT, "sprout": dict(turn=-14), **blown(-10)}),
        (13, {"all": body(1.04, 0.95, f=-5), **SHUT, "sprout": dict(turn=8), **blown(5)}),
        (17, {"all": body(f=-3), "sprout": dict(turn=-5), **blown(-3)}),
        (21, {"all": body(f=-1), "sprout": dict(turn=2)}),
        (25, REST)]),
    "Faint": dict(length=58, what="its sprout wilts, it wobbles, then tips over onto its side and lies still", poses=[
        (0, REST),
        (4, {"all": body(1.04, 0.95), **SHUT, "sprout": dict(turn=-8), **droop(10)}),
        (9, {"all": body(f=-2), **SHUT, "sprout": dict(turn=-16), **droop(18)}),
        (14, {"all": body(f=1), **SHUT, "sprout": dict(turn=4), **droop(24)}),
        (19, {"all": body(1.1, 0.88), **SHUT, "sprout": dict(turn=-14), **droop(30)}),
        (24, {**tipped(-30, -2, 2), **SHUT, "sprout": dict(turn=-16), **leaves(10, -5)}),
        (27, {**tipped(-60, -7, 3), **SHUT, "sprout": dict(turn=-10), **leaves(-20, 30)}),
        # on its side: the sprout flung out away from the foe, then lying flat along the floor
        (30, {**tipped(-90, -11, 5, back_d=-13), **SHUT, "sprout": dict(turn=-4), **leaves(-40, 55)}),
        (33, {**tipped(-90, -13, 5, back_d=-14), **SHUT, "sprout": dict(turn=-14), **leaves(-50, 72)}),
        (37, {**tipped(-90, -11, 5, back_d=-12), **SHUT, "sprout": dict(turn=-10), **leaves(-50, 75)})]),
}
