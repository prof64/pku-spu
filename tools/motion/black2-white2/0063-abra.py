SPRITE = "black2-white2/0063-abra.spu"
# Abra: sits asleep with its legs splayed. It springs forward head first, is knocked back, and slumps forward into a heap.
GROUPS = {
    # everything above the seat: slides as one
    "upper": dict(front=["atama", "karada", "te01", "te02"], back=["head01", "body01", "body02", "l-arm01", "r-arm01"],
                  pivot=dict(front=(2, -9), back=(5, -9))),
    "torso": dict(front=["karada"], back=["body01", "body02"], pivot=dict(front=(2, -9), back=(5, -6)), parent="upper"),
    "head": dict(front=["atama"], back=["head01"], pivot=dict(front=(5, -25), back=(2, -25)), parent="upper"),
    # the arm nearer the foe, and the other one
    "arm-near": dict(front=["te01"], back=["r-arm01"], pivot=dict(front=(-2, -21), back=(10, -19)), parent="upper"),
    "arm-far": dict(front=["te02"], back=["l-arm01"], pivot=dict(front=(10, -21), back=(-4, -19)), parent="upper"),
    "tail": dict(front=["o", "o2"], back=["tail01", "tail02"], pivot=dict(front=(8, -11), back=(3, -6))),
    "tail-tip": dict(front=["o2"], back=["tail02"], pivot=dict(front=(18, -17), back=(-13, -9)), parent="tail"),
}
SWAPS = {}   # its eyes are always shut

# positive: both raised. From behind its arms are props resting on the floor, so only the front moves them
def arms(a): return {"arm-near": dict(front=dict(turn=-a), back={}), "arm-far": dict(front=dict(turn=a), back={})}
# toward the foe is already up the screen from behind, so the back view hops half as high
def hop(f, up=0, turn=0): return {"all": dict(front=dict(f=f, d=-up, turn=turn), back=dict(f=f, d=-up * 0.5, turn=turn))}
# the head pushed out along the foe's line; from behind it sits right on the shoulders, so it travels less
def head(f, d=0): return {"head": dict(front=dict(f=f, d=d), back=dict(f=f * 0.5, d=d + (1 if f > 0 else 0)))}
REST = {}
CURL = {"all": dict(f=-4), "torso": dict(sy=0.88), "head": dict(d=3, f=-1), **arms(-6), "tail-tip": dict(turn=-15)}
# the whole body leans (when struck, when it springs) about its seat
PIVOT = dict(front=(8, -2), back=(4, -2))

# slumped forward: the torso sunk onto the seat, the head dropped to the floor in front of it, the tail fallen flat
def heap(k):
    return {"torso": dict(sy=1 - 0.4 * k), "head": dict(front=dict(d=15 * k, f=4 * k), back=dict(d=13 * k, f=2 * k)),
            **arms(-10 * k), "tail-tip": dict(turn=-75 * min(k, 1))}

MOVES = {
    "Attack": dict(length=48, what="curls back, springs forward head first, settles back", poses=[
        (0, REST), (3, {"all": dict(f=-2), "torso": dict(sy=0.94), "head": dict(d=1), "tail-tip": dict(turn=-8)}),
        (6, CURL), (13, {**CURL, "all": dict(f=-5), "torso": dict(sy=0.84), "head": dict(d=4, f=-1)}),
        (17, {**hop(4, 3, 6), **head(2, -1), **arms(8), "tail-tip": dict(turn=10)}),
        (20, {**hop(11, 4, 12), **head(4, -1), **arms(14), "tail-tip": dict(turn=16)}),
        (23, {**hop(12, 2, 8), **head(5), **arms(14), "tail-tip": dict(turn=12)}),
        (28, {**hop(11), "torso": dict(sy=0.92), **head(3, 2), **arms(6), "tail-tip": dict(turn=4)}),
        (33, {**hop(5, 2), "tail-tip": dict(turn=-8)}),
        (38, {"all": dict(f=1), "torso": dict(sy=0.95), "head": dict(d=1)}), (42, REST)]),
    "Hit": dict(length=28, what="is knocked back, head snapping away, and rights itself", poses=[
        (0, REST), (2, {"all": dict(f=-5, turn=-10), "torso": dict(sy=0.94), **head(-2, 1), **arms(10), "tail-tip": dict(turn=14)}),
        (5, {"all": dict(f=-9, turn=-16), "torso": dict(sy=0.9), **head(-4, 2), **arms(14), "tail-tip": dict(turn=22)}),
        (9, {"all": dict(f=-7, turn=-8), "torso": dict(sy=0.95), **head(-2, 1), **arms(8), "tail-tip": dict(turn=8)}),
        (13, {"all": dict(f=-7), "torso": dict(sy=0.92), **head(-3, 2), **arms(10), "tail-tip": dict(turn=12)}),
        (18, {"all": dict(f=-3), **head(-1), **arms(4)}), (23, REST)]),
    "Faint": dict(length=58, what="nods, sags, then slumps forward into a heap, head on the floor and tail fallen flat", poses=[
        (0, REST), (5, {**head(3, 3), "torso": dict(sy=0.95)}),
        (11, {**head(-3, 0), "tail-tip": dict(turn=-10)}),
        (17, {**head(3, 4), "torso": dict(sy=0.9), "tail-tip": dict(turn=-18)}),
        (22, heap(0.3)), (25, heap(0.7)), (28, heap(1.1)), (32, heap(0.95)), (37, heap(1))]),
}
