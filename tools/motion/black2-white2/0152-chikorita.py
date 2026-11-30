SPRITE = "black2-white2/0152-chikorita.spu"
# Chikorita: a small four-legged leaf dinosaur. It whips its head leaf at the foe, flinches back with the
# leaf flung forward, and drops flat on its belly.
GROUPS = {
    # everything above the legs: squashes and slides as one, about the feet
    "upper": dict(front=["body-a", "head-a", "leaf-a", "tail-a"], back=["body", "atama", "ha", "o"],
                  pivot=dict(front=(-4, -4), back=(-3, -4))),
    "head": dict(front=["head-a", "leaf-a"], back=["atama", "ha"], pivot=dict(front=(-6, -20), back=(4, -18)), parent="upper"),
    "leaf": dict(front=["leaf-a"], back=["ha"], pivot=dict(front=(-10, -36), back=(5, -37)), parent="head"),
    "tail": dict(front=["tail-a"], back=["o"], pivot=dict(front=(4, -13), back=(-10, -13)), parent="upper"),
}
SWAPS = {"eyes": dict(front=("head-a-overlay", {"open": "head-a-eyes-open", "closed": "head-a-eyes-closed"}),
                      back=("atama-overlay", {"open": "ha-eyes-open", "closed": "ha-eyes-closed"}))}

REST = {}
SHUT = {"eyes": "closed"}
def leaf(a): return {"leaf": dict(turn=a)}
# flat on its belly: the body dropped onto its legs and squashed, the head down in front of it, the leaf limp
def flat(drop, sq, hf, hd, la): return {"upper": dict(d=drop, sy=sq), "head": dict(f=hf, d=hd, sy=0.92 / sq), **SHUT, **leaf(la)}

MOVES = {
    "Attack": dict(length=48, what="crouches with the leaf drawn back, lunges and whips the leaf over its head", poses=[
        (0, REST), (3, {"upper": dict(sy=0.95), **leaf(-15)}),
        (6, {"all": dict(f=-2), "upper": dict(sy=0.89), **leaf(-35)}),
        (12, {"all": dict(f=-3), "upper": dict(sy=0.86), **leaf(-45)}),
        (16, {"all": dict(f=4, d=-3), "upper": dict(sy=1.05), **leaf(0)}),
        (19, {"all": dict(f=11, d=-4), "upper": dict(sy=1.04), "head": dict(f=2), **leaf(50)}),
        (22, {"all": dict(f=12), "upper": dict(sy=0.9), "head": dict(f=2), **leaf(80)}),
        (28, {"all": dict(f=11), "upper": dict(sy=0.94), "head": dict(f=1), **leaf(65)}),
        (33, {"all": dict(f=5, d=-2), **leaf(20)}),
        (38, {"upper": dict(sy=0.95), **leaf(-10)}), (42, REST)]),
    "Hit": dict(length=28, what="knocked back with its eyes shut, the leaf flung forward", poses=[
        (0, REST), (2, {"all": dict(f=-4, d=-1), "upper": dict(sy=0.94), "head": dict(f=-1), **SHUT, **leaf(25)}),
        (5, {"all": dict(f=-7), "upper": dict(sy=0.9), "head": dict(f=-2), **SHUT, **leaf(40)}),
        (9, {"all": dict(f=-5), "upper": dict(sy=0.95), "head": dict(f=-1), **SHUT, **leaf(15)}),
        (13, {"all": dict(f=-6), "upper": dict(sy=0.93), "head": dict(f=-2), **SHUT, **leaf(-15)}),
        (18, {"all": dict(f=-2), **leaf(-8)}), (23, REST)]),
    "Faint": dict(length=58, what="sways, its legs give way, and it drops flat on its belly with the leaf wilted", poses=[
        (0, REST), (5, {"upper": dict(sy=0.96), "head": dict(f=-1), **SHUT, **leaf(-15)}),
        (11, {"upper": dict(sy=0.98), "head": dict(f=2, d=1), **SHUT, **leaf(12)}),
        (18, {"upper": dict(sy=0.93, d=1), "head": dict(f=-2, d=2), **SHUT, **leaf(-20)}),
        (24, flat(2, 0.9, 1, 3, 10)), (27, flat(3, 0.82, 4, 6, 20)), (30, flat(3, 0.76, 6, 9, -5)),
        (34, flat(2, 0.84, 6, 6, -20)), (38, flat(3, 0.8, 6, 8, -30)), (46, flat(3, 0.8, 6, 8, -36))]),
}
