SPRITE = "black2-white2/0178-xatu.spu"
# Xatu: a tall, still bird cloaked in its folded wings. It spreads its wings, then lunges in and pecks; is
# knocked back with its eyes shut; and keels over backward to lie on its back.
GROUPS = {
    # everything above the feet: slides and squashes about the hips, the feet stay planted
    "upper": dict(front=["body-a", "arm-l-a", "arm-r-a", "head-a", "syokkaku-a"], back=["body", "atama", "tuno-l", "tuno-r"],
                  pivot=dict(front=(-3, -8), back=(3, -7))),
    "head": dict(front=["head-a"], back=["atama"], pivot=dict(front=(-3, -37), back=(5, -36)), parent="upper"),
    # the folded wings that cloak its front (the back view shows only their edge)
    "wing-near": dict(front=["arm-l-a"], pivot=dict(front=(1, -34)), parent="upper"),
    "wing-far": dict(front=["arm-r-a"], pivot=dict(front=(-9, -32)), parent="upper"),
    # the long red wing tips trailing behind the head
    "plume": dict(front=["syokkaku-a"], back=["tuno-l"], pivot=dict(front=(3, -43), back=(-4, -43)), parent="head"),
    "plume2": dict(back=["tuno-r"], pivot=dict(back=(-2, -43)), parent="head"),
    "feet": dict(front=["foot-l-a", "foot-r-a"], back=["foot-r1", "foot-r2", "foot-l1", "foot-l2"],
                 pivot=dict(front=(-3, -8), back=(2, -7))),
}
SWAPS = {"eyes": dict(front=("head-a-overlay", {"open": "head-a-eyes-open", "closed": "head-a-eyes-closed"}),
                      back=("atama-overlay", {"open": "atama-eyes-open", "closed": "atama-eyes-closed"}))}
# a lunge stays on the ground: toward the foe is mostly sideways
FOE = dict(front=(-1, 0.25), back=(1, -0.15))
# it falls about the middle of its body, so it lands inside the frame
PIVOT = dict(front=(-3, -26), back=(3, -26))

REST = {}
SHUT = {"eyes": "closed"}
def per(front, back): return dict(front=front, back=back)
def wings(o, p=0, p2=None):
    """o: how far the cloak of folded wings opens; p: the red wing tips raised (p2 the second one, behind)"""
    return {"wing-near": dict(turn=o), "wing-far": dict(turn=-0.8 * o), "plume": dict(turn=p),
            "plume2": dict(turn=p if p2 is None else p2)}

# on its back: turned a quarter away from the foe about its middle and dropped to the floor. The head
# (moved in the body's turned frame) rests on the floor too, and the long wing tips flop over onto the
# floor beyond the head.
def down(drop=0, p=0, feet=-25):
    return {"all": dict(turn=-90, f=2, d=13 + drop), **SHUT, **wings(0),
            "plume": per(dict(turn=157 + p, x=1), dict(turn=137 + p, x=1)), "plume2": dict(back=dict(turn=149 + p, x=1)),
            "head": per(dict(x=3), dict(x=-4)), "feet": dict(turn=feet)}

MOVES = {
    "Attack": dict(length=48, what="spreads its wings, then lunges in and pecks", poses=[
        (0, REST),
        (3, {"upper": dict(sy=1.02), "head": dict(f=-1, d=1), **wings(8, 6, 4)}),
        (6, {"upper": dict(f=-2, sy=1.03), "head": dict(f=-3, d=1), **wings(16, 12, 8)}),
        (10, {"upper": dict(f=-3, sy=1.04), "head": dict(f=-4, d=1), **wings(22, 16, 10)}),
        (14, {"upper": dict(f=-3, sy=1.04), "head": dict(f=-5, d=1), **wings(25, 18, 12)}),
        (17, {"upper": dict(f=2, sy=0.99), "head": dict(f=4, d=1), **wings(10, 20, 14)}),
        (20, {"upper": dict(f=4, sy=0.96, sx=1.02), "head": dict(f=9, d=1), **wings(0, 14, 10)}),
        (23, {"upper": dict(f=4, sy=0.96, sx=1.02), "head": dict(f=10, d=2), **wings(0, 6, 4)}),
        (28, {"upper": dict(f=3, sy=0.97), "head": dict(f=7, d=1), **wings(0, -4, -3)}),
        (33, {"upper": dict(f=1), "head": dict(f=3), **wings(0, 4, 3)}),
        (38, {"head": dict(f=1), **wings(0, -2)}),
        (42, REST)]),
    "Hit": dict(length=30, what="knocked back with its eyes shut, its wing tips flung up", poses=[
        (0, REST),
        (2, {"all": dict(f=-3), "upper": dict(f=-2, sx=0.95), "head": dict(f=-3, d=1), **SHUT, **wings(-6, 18, 12)}),
        (4, {"all": dict(f=-5), "upper": dict(f=-3), "head": dict(f=-4, d=1), **SHUT, **wings(-10, 26, 18)}),
        (7, {"all": dict(f=-5), "upper": dict(f=-1, sy=0.97), "head": dict(f=-2, d=1), **SHUT, **wings(-4, 10, 6)}),
        (11, {"all": dict(f=-5), "upper": dict(f=-2), "head": dict(f=-3, d=1), **SHUT, **wings(-6, 16, 10)}),
        (15, {"all": dict(f=-3), "upper": dict(f=-1), "head": dict(f=-1), **SHUT, **wings(0, 6, 4)}),
        (19, {"all": dict(f=-1), **wings(0, 3)}),
        (23, REST)]),
    "Faint": dict(length=62, what="sways with its eyes shut, sinks, and keels over backward onto its back", poses=[
        (0, REST),
        (4, {"head": dict(d=1), **SHUT, **wings(0, -5)}),
        (9, {"upper": dict(sy=0.97, f=-1), "head": dict(f=-1, d=2), **SHUT, **wings(4, 5)}),
        (14, {"upper": dict(sy=0.95, f=1), "head": dict(f=1, d=3), **SHUT, **wings(2, -8)}),
        (19, {"upper": dict(sy=0.92), "head": dict(d=3), **SHUT, **wings(6, 10)}),
        (23, {"all": dict(turn=-30, d=1), **SHUT, **wings(4, 45, 40), "feet": dict(turn=-10)}),
        (26, {"all": dict(turn=-60, d=5), **SHUT, **wings(2, 95, 88), "feet": dict(turn=-20)}),
        (29, down(drop=-3, p=12, feet=-40)),
        (32, down(drop=0, p=-4, feet=-10)),
        (35, down(drop=-1, p=4, feet=-30)),
        (38, down()),
    ]),
}
