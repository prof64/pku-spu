SPRITE = "black2-white2/0028-sandslash.spu"
# Sandslash: a hunched, spiny digger with long claws. It rears a claw and slashes with a lunge,
# is jolted back with its spines shaken when struck, and drops flat on its belly with its legs splayed.
GROUPS = {
    # everything above the feet: squashes as one about the hips
    "upper": dict(front=["atama", "hari01", "hari02", "hari03", "te01", "te02", "karada"],
                  back=["atama", "atama1", "hari1", "hari2", "hari3", "hari4", "hari5", "hari6", "ude", "hara", "shippo"],
                  pivot=dict(front=(8, -8), back=(0, -6))),
    "head": dict(front=["atama"], back=["atama", "atama1"], pivot=dict(front=(-2, -25), back=(10, -28)), parent="upper"),
    "spines": dict(front=["hari01", "hari02", "hari03"], back=["hari1", "hari2", "hari3", "hari4", "hari5", "hari6"],
                   pivot=dict(front=(10, -28), back=(0, -22)), parent="upper"),
    # the arm on the foe's side: the one that slashes
    "claw": dict(front=["te01"], back=["ude"], pivot=dict(front=(-8, -27), back=(8, -19)), parent="upper"),
    "arm": dict(front=["te02"], back=[], pivot=dict(front=(11, -25), back=(0, 0)), parent="upper"),
    "tail": dict(front=[], back=["shippo"], pivot=dict(front=(0, 0), back=(-6, -10)), parent="upper"),
    # the legs stay planted until the faint, where they splay out from under it
    "leg-near": dict(front=["asi02"], back=["asi2"], pivot=dict(front=(-1, -17), back=(2, -14))),
    "leg-far": dict(front=["asi01"], back=["asi1", "asi1-b"], pivot=dict(front=(19, -16), back=(-9, -11))),
}
SWAPS = {"eyes": dict(front=("atama-overlay", {"open": "atama-eyes-open", "closed": "atama-eyes-closed"}),
                      back=("atama-overlay", {"open": "atama-eyes-open", "closed": "atama-eyes-closed"}))}

REST = {}
SHUT = {"eyes": "closed"}
# the slashing arm hangs in the front view and points at the foe in the back view, so each view has its own angles
def claw(front, back): return {"claw": dict(front=dict(turn=front), back=dict(turn=back))}
UP, HIGH, CUT, THROUGH, EASE = claw(-105, -47), claw(-118, -58), claw(-44, 14), claw(26, 80), claw(14, 55)
def windup(sy, back, c): return {"all": dict(f=-back), "upper": dict(sy=sy), "head": dict(f=-1, d=1), **c, "arm": dict(turn=18), "tail": dict(turn=15)}
# dropped flat on its belly: the body sinks to the floor between splayed legs, chin down, claws out in front
def drop(d, sy, splay, head, arms=1.0):
    return {"upper": dict(front=dict(d=d, sy=sy), back=dict(d=d * 0.8, sy=sy)),
            "leg-near": dict(turn=-splay, d=d * 0.8), "leg-far": dict(front=dict(turn=splay, d=d * 0.8), back=dict(turn=splay * 0.45, d=d * 0.5)),
            "head": dict(front=dict(f=head * 0.6, d=head * 0.7), back=dict(f=head * 0.4, d=head)), **SHUT,
            **claw(-40 * arms, 12 * arms), "tail": dict(turn=18 * arms, d=-d * 0.4)}

MOVES = {
    "Attack": dict(length=50, what="pulls back with a claw reared, lunges and slashes down, steps back", poses=[
        (0, REST), (3, {"upper": dict(sy=0.96), **claw(-50, -20)}),
        (6, windup(0.9, 3, UP)), (14, windup(0.85, 5, HIGH)),
        (17, {"all": dict(f=3, d=-3), "upper": dict(sy=1.05), "head": dict(f=2), **UP, "tail": dict(turn=-10)}),
        (19, {"all": dict(f=9, d=-4), "upper": dict(sy=1.04), "head": dict(f=3), **CUT, "arm": dict(turn=-15), "tail": dict(turn=-20)}),
        (22, {"all": dict(f=13), "upper": dict(sy=0.9), "head": dict(f=3, d=2), **THROUGH, "arm": dict(turn=-30), "tail": dict(turn=-10)}),
        (28, {"all": dict(f=13), "upper": dict(sy=0.95), "head": dict(f=2, d=1), **EASE, "arm": dict(turn=-15)}),
        (34, {"all": dict(f=6, d=-3), "tail": dict(turn=8)}),
        (38, {"upper": dict(sy=0.94)}), (42, REST)]),
    "Hit": dict(length=30, what="jolted back, eyes shut, claws thrown up and spines shaken, then steadies", poses=[
        (0, REST),
        (2, {"all": dict(f=-4), "upper": dict(sy=0.94), "head": dict(f=-3, d=-1), **SHUT, **claw(-45, -30), "arm": dict(turn=-40), "spines": dict(turn=-7), "tail": dict(turn=20)}),
        (5, {"all": dict(f=-8), "upper": dict(sy=0.9), "head": dict(f=-4), **SHUT, **claw(-70, -45), "arm": dict(turn=-55), "spines": dict(turn=5), "tail": dict(turn=30)}),
        (8, {"all": dict(f=-6), "upper": dict(sy=0.96), "head": dict(f=-3), **SHUT, **claw(-50, -30), "arm": dict(turn=-40), "spines": dict(turn=-4), "tail": dict(turn=15)}),
        (11, {"all": dict(f=-7), "upper": dict(sy=0.92), "head": dict(f=-3, d=1), **SHUT, **claw(-55, -35), "arm": dict(turn=-45), "tail": dict(turn=20)}),
        (16, {"all": dict(f=-4), "upper": dict(sy=0.97), "head": dict(f=-1), **SHUT, **claw(-25, -15), "arm": dict(turn=-20), "tail": dict(turn=8)}),
        (21, {"all": dict(f=-1), **claw(-8, -5)}), (25, REST)]),
    "Faint": dict(length=60, what="sways, sags, then drops flat on its belly, legs splayed and chin on the floor, and lies still", poses=[
        (0, REST),
        (5, {"upper": dict(sy=0.97), "head": dict(f=-1, d=1), **SHUT, **claw(10, 15)}),
        (11, {"all": dict(f=1), "upper": dict(sy=0.94), "head": dict(f=2, d=2), **SHUT, **claw(20, 30), "arm": dict(turn=10)}),
        (17, {"all": dict(f=-1), "upper": dict(sy=0.96), "head": dict(f=-2, d=1), **SHUT, **claw(10, 15), "tail": dict(turn=10)}),
        (23, {"all": dict(f=1), "upper": dict(sy=0.87), "head": dict(f=2, d=3), **SHUT, **claw(25, 40), "arm": dict(turn=15), "tail": dict(turn=-10)}),
        (27, drop(5, 0.9, 30, 4, 0.5)), (30, drop(11, 0.8, 70, 9)), (33, drop(8, 0.92, 60, 6)),
        (36, drop(10, 0.84, 70, 9)), (40, drop(10, 0.86, 70, 10))]),
}
