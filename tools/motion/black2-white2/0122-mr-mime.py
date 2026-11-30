SPRITE = "black2-white2/0122-mr-mime.spu"
# Mr. Mime: a mime on two legs with big gloved hands. It attacks with a slap (hand raised high, then a
# lunge and the hand whipped down), throws its arms up when struck, and falls flat on its back.
GROUPS = {
    # everything above the hips; the legs and feet stay planted
    "upper": dict(front=["body", "haed", "mouse", "kata-l", "ude", "hand1", "kata-r", "ude-r", "hand2"],
                  back=["body", "head", "sholder-l", "arm-l", "hand-l", "sholder-r", "arm-r", "hand-r"],
                  pivot=dict(front=(-1, -17), back=(0, -17))),
    "head": dict(front=["haed", "mouse"], back=["head"], pivot=dict(front=(-1, -35), back=(1, -32)), parent="upper"),
    # the arm on the foe's side (its right) and the other one, each about its shoulder
    "arm-near": dict(front=["kata-l", "ude", "hand1"], back=["sholder-r", "arm-r", "hand-r"],
                     pivot=dict(front=(-7, -33), back=(8, -29)), parent="upper"),
    "arm-far": dict(front=["kata-r", "ude-r", "hand2"], back=["sholder-l", "arm-l", "hand-l"],
                    pivot=dict(front=(6, -32), back=(-7, -29)), parent="upper"),
}
SWAPS = {"eyes": dict(front=("haed-overlay", {"open": "haed-eyes-open", "closed": "haed-eyes-closed"})),
         "mouth": dict(front=("mouse", {"shut": "mouse", "open": "mouse-2"}))}

REST = {}
SHUT = {"eyes": "closed"}
def arms(near, far): return {"arm-near": dict(turn=near), "arm-far": dict(turn=far)}
# lying down, each view's arms need their own angle to come to rest along the body
def limp(k): return {"arm-near": dict(front=dict(turn=30 * k), back=dict(turn=90 * k)), "arm-far": dict(front=dict(turn=0), back=dict(turn=90 * k))}
# flat on its back, head away from the foe, feet slid toward it; the arms drop along its sides
def fall(turn, lift, slide): return dict(front=dict(turn=turn, d=lift, x=-slide), back=dict(turn=turn, d=lift, x=slide))
def down(lift, k=1): return {"all": fall(-90, lift, 10), **SHUT, "mouth": "open", **limp(k)}

MOVES = {
    "Attack": dict(length=48, what="raises its hand high, lunges and slaps it down", poses=[
        (0, REST),
        (3, {"all": dict(f=-2), **arms(-30, 0)}),
        (6, {"all": dict(f=-4, sy=0.96), "head": dict(f=-1), **arms(-60, -8)}),
        (10, {"all": dict(f=-5, sy=0.94), "head": dict(f=-1), **arms(-90, -12)}),
        (17, {"all": dict(f=3, d=-2), "head": dict(f=1), **arms(-45, 0), "mouth": "open"}),
        (19, {"all": dict(f=10, d=-1), "head": dict(f=2), **arms(15, 20), "mouth": "open"}),
        (22, {"all": dict(f=12, sy=0.96), "head": dict(f=2), **arms(30, 28), "mouth": "open"}),
        (29, {"all": dict(f=10, sy=0.97), "head": dict(f=1), **arms(22, 20), "mouth": "open"}),
        (33, {"all": dict(f=5, d=-1), **arms(10, 8)}),
        (37, {"all": dict(f=1), **arms(0, 0)}),
        (41, REST)]),
    "Hit": dict(length=28, what="knocked back with its eyes shut and its arms thrown up", poses=[
        (0, REST),
        (2, {"all": dict(f=-4), "head": dict(f=-2), **SHUT, "mouth": "open", **arms(-25, 25)}),
        (5, {"all": dict(f=-7, sy=0.95), "head": dict(f=-3), **SHUT, "mouth": "open", **arms(-40, 35)}),
        (9, {"all": dict(f=-5), "head": dict(f=-1), **SHUT, "mouth": "open", **arms(-25, 20)}),
        (13, {"all": dict(f=-6, sy=0.97), "head": dict(f=-2), **SHUT, **arms(-30, 25)}),
        (17, {"all": dict(f=-3), "head": dict(f=-1), **arms(-12, 10)}),
        (21, {"all": dict(f=-1), **arms(-4, 4)}),
        (24, REST)]),
    "Faint": dict(length=58, what="sways, topples backward and lies flat on its back", poses=[
        (0, REST),
        (5, {"all": dict(f=-1), "head": dict(f=-2), **SHUT, **arms(10, -10)}),
        (11, {"all": dict(f=1, sy=0.97), "head": dict(f=2), **SHUT, **arms(20, -20)}),
        (18, {"all": dict(f=-2, sy=0.95), "head": dict(f=-3), **SHUT, "mouth": "open", **arms(-20, 15)}),
        (24, {"all": fall(-30, -3, 3), **SHUT, "mouth": "open", **arms(-35, 30)}),
        (27, {"all": fall(-60, -8, 7), **SHUT, "mouth": "open", **arms(-20, 10)}),
        (30, down(-19, 0.5)),
        (33, down(-17)),
        (36, down(-15))]),
}
