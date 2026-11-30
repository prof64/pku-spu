SPRITE = "black2-white2/0068-machamp.spu"
# Machamp: four arms, the upper pair raised in fists, the lower pair on its hips. It attacks by stepping in
# and driving both right fists at the foe, is jolted back when struck, and sinks to its knees, then
# slumps to the floor with its head hanging.
GROUPS = {
    # everything above the legs: slides and squashes as one about the hips
    "upper": dict(front=["karada", "atama", "te01", "ude01", "te02", "ude02", "te03", "te04"],
                  back=["body", "head", "arm-r", "hand-r", "arm-l", "hand-l", "hand-r2", "hand-l2", "hand-l2-b"],
                  pivot=dict(front=(2, -24), back=(-1, -24))),
    "head": dict(front=["atama"], back=["head"], pivot=dict(front=(1, -50), back=(3, -52)), parent="upper"),
    # its right upper arm (on the foe's side in both views): shoulder, then the forearm about the elbow
    "arm-near": dict(front=["te01", "ude01"], back=["arm-r", "hand-r"], pivot=dict(front=(-2, -55), back=(11, -52)), parent="upper"),
    "fore-near": dict(front=["ude01"], back=["hand-r"], pivot=dict(front=(-15, -47), back=(25, -44)), parent="arm-near"),
    "arm-far": dict(front=["te02", "ude02"], back=["arm-l", "hand-l"], pivot=dict(front=(8, -50), back=(-7, -51)), parent="upper"),
    "fore-far": dict(front=["ude02"], back=["hand-l"], pivot=dict(front=(26, -45), back=(-21, -47)), parent="arm-far"),
    # the lower pair, about their shoulders
    "low-near": dict(front=["te03"], back=["hand-r2"], pivot=dict(front=(-8, -45), back=(15, -40)), parent="upper"),
    "low-far": dict(front=["te04"], back=["hand-l2", "hand-l2-b"], pivot=dict(front=(12, -47), back=(-18, -40)), parent="upper"),
    # the legs above the feet: they fold when it sinks to its knees
    "legs": dict(front=["asi01", "asi02"], back=["leg-r", "leg-l"], pivot=dict(front=(0, 0), back=(0, 0))),
}
# the back view shows no face. The head has a mouth-open and a mouth-shut drawing, each with its own eyes.
SWAPS = {
    "mouth": dict(front=("atama", {"open": "atama", "shut": "atama-2"})),
    "eyes": dict(front=("atama-overlay", {"open": "atama-eyes-open", "closed": "atama-eyes-closed",
                                          "open-shut": "atama-2-eyes-open", "closed-shut": "atama-2-eyes-closed"})),
}

REST = {}
GRIT = {"mouth": "shut", "eyes": "open-shut"}
OUT = {"mouth": "shut", "eyes": "closed-shut"}
def near(fore, low, arm=0): return {"arm-near": dict(turn=arm), "fore-near": dict(turn=fore), "low-near": dict(turn=low)}
def far(fore, low, arm=0): return {"arm-far": dict(turn=arm), "fore-far": dict(turn=fore), "low-far": dict(turn=low)}
def step(front, back=None, d=0): return {"all": dict(front=dict(f=front, d=d), back=dict(f=front if back is None else back, d=d))}
# fists dropping: the forearms swing out and down from raised (0) to hanging (1), the upper arms sagging after
def limp(k): return {"fore-near": dict(turn=125 * k), "fore-far": dict(turn=-125 * k),
                     "arm-near": dict(turn=14 * k), "arm-far": dict(turn=-14 * k)}
# legs folding under it: 0 standing, 1 on its knees, 1.9 sat on the floor
def sink(k, **upper): return {"legs": dict(sy=1 - 0.3 * k), "upper": dict(d=9.5 * k, **upper)}

MOVES = {
    "Attack": dict(length=50, what="rears back, steps in and drives both right fists at the foe", poses=[
        (0, REST),
        (3, {"upper": dict(sy=0.97), **GRIT, **near(-8, 5)}),
        (6, {"upper": dict(sy=0.94, f=-1), **GRIT, **near(-16, 10), **far(-5, 0)}),
        (14, {"upper": dict(sy=0.92, f=-2), "head": dict(f=-1), **GRIT, **near(-25, 16), **far(-8, 0)}),
        (18, {**step(4, d=-2), "upper": dict(sy=1.03), **near(25, -15)}),
        (21, {**step(8), "upper": dict(f=2), "head": dict(f=1), **near(72, -45, arm=6), **far(-12, 6)}),
        (24, {**step(8), "upper": dict(f=3, sy=0.97), "head": dict(f=1), **near(80, -52, arm=8), **far(-14, 8)}),
        (31, {**step(5, d=-1), "upper": dict(f=1), **near(50, -30, arm=4), **far(-7, 4)}),
        (36, {**step(2), "upper": dict(sy=0.97), **near(20, -12)}),
        (41, {"upper": dict(sy=0.98), **near(6, -4)}),
        (45, REST)]),
    "Hit": dict(length=30, what="jolted back, fists knocked aside, eyes shut and teeth clenched", poses=[
        (0, REST),
        (2, {**step(-5), "upper": dict(f=-2, sy=0.95), "head": dict(f=-1), **OUT, **near(-16, 8), **far(-8, 8)}),
        (5, {**step(-9), "upper": dict(f=-3, sy=0.92), "head": dict(f=-2, d=1), **OUT, **near(-28, 14), **far(-14, 14)}),
        (9, {**step(-7), "upper": dict(f=-3, sy=0.96), "head": dict(f=-1), **OUT, **near(-16, 8), **far(-8, 8)}),
        (14, {**step(-8), "upper": dict(f=-3, sy=0.94), "head": dict(f=-2, d=1), **OUT, **near(-22, 11), **far(-11, 11)}),
        (19, {**step(-3), "upper": dict(f=-1), **GRIT, **near(-6, 3), **far(-3, 3)}),
        (24, REST)]),
    "Faint": dict(length=62, what="its fists drop, it sinks to its knees, then slumps to the floor with its head down", poses=[
        (0, REST),
        (5, {"upper": dict(f=-1), **OUT, **limp(0.2)}),
        (10, {"upper": dict(sy=0.97), **OUT, **limp(0.5)}),
        (15, {**OUT, **limp(0.8), **sink(0.3)}),
        (20, {**OUT, **limp(1), **sink(0.6), "head": dict(d=2)}),
        (24, {**OUT, **limp(1), **sink(1, f=-1), "head": dict(d=2)}),
        (31, {**OUT, **limp(1), **sink(1, f=2), "head": dict(d=4, f=1)}),
        (35, {**OUT, **limp(1), **sink(1.6, f=3, sy=0.93), "head": dict(d=6, f=2)}),
        (38, {**OUT, **limp(1), **sink(2.0, f=3, sy=0.83), "head": dict(d=9, f=3)}),
        (42, {**OUT, **limp(1), **sink(1.9, f=3, sy=0.88), "head": dict(d=8, f=3)})]),
}
