SPRITE = "black2-white2/0067-machoke.spu"
# Machoke: a muscleman flexing both arms. It attacks by stepping in and hammering its right fist down,
# is rocked back on its heels when struck, and keels over forward with its arms gone limp.
GROUPS = {
    # everything above the belt: leans and squashes as one about the waist (belt and legs stay)
    "upper": dict(front=["karada", "atama", "ude01", "ude02", "ude03", "ude04"],
                  back=["senaka1", "senaka2", "mune", "atama", "kata-r", "arm-r", "hand-r", "kata-l", "arm-l", "hand-l"],
                  pivot=dict(front=(-1, -22), back=(-6, -22))),
    "head": dict(front=["atama"], back=["atama"], pivot=dict(front=(0, -40), back=(-1, -40)), parent="upper"),
    # its right arm (on the foe's side in both views): shoulder, then the forearm about the elbow
    "arm-near": dict(front=["ude01", "ude02"], back=["kata-r", "arm-r", "hand-r"], pivot=dict(front=(-11, -42), back=(3, -42)), parent="upper"),
    "fore-near": dict(front=["ude02"], back=["hand-r"], pivot=dict(front=(-24, -41), back=(22, -37)), parent="arm-near"),
    # its left arm, the fist raised over its head
    "arm-far": dict(front=["ude03", "ude04"], back=["kata-l", "arm-l", "hand-l"], pivot=dict(front=(9, -40), back=(-11, -43)), parent="upper"),
    "fore-far": dict(front=["ude04"], back=["hand-l"], pivot=dict(front=(19, -51), back=(-21, -51)), parent="arm-far"),
}
# the back view shows no face
SWAPS = {"eyes": dict(front=("atama-overlay", {"open": "atama-eyes-open", "closed": "atama-eyes-closed"}))}

REST = {}
LUNGE = dict(front=dict(f=11), back=dict(f=8))     # the back view has less room at the frame's edge
SHUT = {"eyes": "closed"}
def near(arm, fore): return {"arm-near": dict(turn=arm), "fore-near": dict(turn=fore)}
def far(arm, fore): return {"arm-far": dict(turn=arm), "fore-far": dict(turn=fore)}
# arms going limp: 0 flexed, 1 hanging at its sides
def limp(k): return {**near(80 * k, 100 * k), **far(-138 * k, -85 * k)}
# keeled over toward the foe: a quarter turn, lifted so its flank rests on the floor, slid back into the frame
def fall(turn, lift, slide, k=1.0):
    return {"all": dict(front=dict(turn=turn, d=lift * 1.2, x=slide), back=dict(turn=turn, d=lift, x=-slide)), **SHUT, **limp(k)}

MOVES = {
    "Attack": dict(length=50, what="cocks its right fist, steps in and hammers it down", poses=[
        (0, REST),
        (3, {"upper": dict(sy=0.96), **near(-4, -10)}),
        (6, {"upper": dict(sy=0.93, turn=-3, f=-1), **near(-8, -20), **far(0, -6)}),
        (14, {"upper": dict(sy=0.91, turn=-4, f=-2), "head": dict(f=-1), **near(-10, -28), **far(0, -10)}),
        (18, {"all": dict(f=5, d=-2), "upper": dict(sy=1.03), **near(0, 25)}),
        (21, {"all": LUNGE, "upper": dict(turn=5, f=2), "head": dict(f=1), **near(12, 78), **far(-8, -14)}),
        (24, {"all": LUNGE, "upper": dict(turn=3, f=3, sy=0.96), "head": dict(f=1), **near(14, 90), **far(-10, -16)}),
        (31, {"all": dict(f=7, d=-1), "upper": dict(f=1), **near(8, 55), **far(-5, -8)}),
        (36, {"all": dict(f=3), "upper": dict(sy=0.97), **near(3, 20)}),
        (41, {"upper": dict(sy=0.98), **near(0, 6)}),
        (45, REST)]),
    "Hit": dict(length=30, what="rocked back on its heels, eyes shut", poses=[
        (0, REST),
        (2, {"all": dict(f=-4), "upper": dict(turn=-5, f=-2, sy=0.96), "head": dict(f=-1), **SHUT, **near(-6, -14), **far(-4, -8)}),
        (5, {"all": dict(f=-7), "upper": dict(turn=-7, f=-3, sy=0.94), "head": dict(f=-2), **SHUT, **near(-10, -22), **far(-6, -12)}),
        (9, {"all": dict(f=-6), "upper": dict(f=-3, sy=0.97), "head": dict(f=-1), **SHUT, **near(-6, -14), **far(-4, -8)}),
        (14, {"all": dict(f=-6), "upper": dict(f=-3, sy=0.95), "head": dict(f=-2), **SHUT, **near(-8, -18), **far(-5, -10)}),
        (19, {"all": dict(f=-3), "upper": dict(f=-1), **near(-3, -6), **far(-2, -3)}),
        (24, REST)]),
    "Faint": dict(length=60, what="its arms go limp, it sways and keels over forward", poses=[
        (0, REST),
        (5, {"upper": dict(f=-2), **SHUT, **limp(0.25)}),
        (10, {"upper": dict(f=-1, sy=0.97), **SHUT, **limp(0.55)}),
        (15, {"upper": dict(f=1, sy=0.95), "head": dict(d=1), **SHUT, **limp(0.85)}),
        (21, {"upper": dict(f=3, sy=0.93), "head": dict(d=2, f=1), **SHUT, **limp(1)}),
        (27, fall(30, -2, 3)),
        (30, fall(62, -8, 7)),
        (33, fall(90, -20, 10)), (37, fall(90, -23, 10)), (41, fall(90, -20, 10))]),
}
