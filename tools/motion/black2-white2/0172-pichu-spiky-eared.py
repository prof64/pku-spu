SPRITE = "black2-white2/0172-pichu-spiky-eared.spu"
# Pichu: a tiny mouse with a big head and bigger ears. It attacks with a crouch and a flying headbutt,
# is knocked back on its heels when struck, and faints by wobbling and flopping forward on its face.
GROUPS = {
    # everything above the feet squashes about the feet; the head slides on the body; ears hang off the head
    "upper": dict(front=["body-a", "head-a", "ear-l-a", "ear-r-a", "hand-l-a", "hand-r-a", "tail-a"],
                  back=["body", "atama", "mimi-l", "mimi-r", "hand-l", "hand-r", "o"],
                  pivot=dict(front=(2, 0), back=(0, 0))),
    "head": dict(front=["head-a", "ear-l-a", "ear-r-a"], back=["atama", "mimi-l", "mimi-r"],
                 pivot=dict(front=(1, -12), back=(1, -11)), parent="upper"),
    "ear-l": dict(front=["ear-l-a"], back=["mimi-l"], pivot=dict(front=(6, -21), back=(-3, -20)), parent="head"),
    "ear-r": dict(front=["ear-r-a"], back=["mimi-r"], pivot=dict(front=(-3, -24), back=(5, -23)), parent="head"),
    "arm-l": dict(front=["hand-l-a"], back=["hand-l"], pivot=dict(front=(5, -10), back=(-2, -9)), parent="upper"),
    "arm-r": dict(front=["hand-r-a"], back=["hand-r"], pivot=dict(front=(-1, -11), back=(3, -9)), parent="upper"),
    "tail": dict(front=["tail-a"], back=["o"], pivot=dict(front=(5, -5), back=(0, -5)), parent="upper"),
}
# the back view has no face, so only the front swaps its eyes
SWAPS = {"eyes": dict(front=("head-a-overlay", {"open": "head-a-eyes-open", "closed": "head-a-eyes-closed"}))}

def ears(a, b=None): return {"ear-l": dict(turn=a), "ear-r": dict(turn=a if b is None else b)}   # both swept one way
def droop(a): return {"ear-l": dict(turn=-a), "ear-r": dict(turn=a)}                              # splayed outward
def arms(a): return {"arm-l": dict(turn=a), "arm-r": dict(turn=a)}
REST = {}
SHUT = {"eyes": "closed"}

MOVES = {
    "Attack": dict(length=50, what="crouches low, springs at the foe head first, hops back", poses=[
        (0, REST),
        (3, {"upper": dict(sy=0.93), **ears(-10)}),
        (6, {"all": dict(f=-2), "upper": dict(sy=0.86), "head": dict(d=1), **SHUT, **ears(-24), "tail": dict(turn=12)}),
        (12, {"all": dict(f=-3), "upper": dict(sy=0.8), "head": dict(d=1), **SHUT, **ears(-34), "tail": dict(turn=20), **arms(-20)}),
        (17, {"all": dict(f=4, d=-6), "upper": dict(sy=1.1), "head": dict(f=1), **ears(-30), "tail": dict(turn=-15), **arms(-35)}),
        (19, {"all": dict(f=10, d=-8), "upper": dict(sy=1.06), "head": dict(f=2), **ears(-40), "tail": dict(turn=-25), **arms(-35)}),
        (21, {"all": dict(f=14, d=-4), "head": dict(f=3, d=1), **SHUT, **ears(-20), "tail": dict(turn=-10), **arms(20)}),
        (24, {"all": dict(f=14), "upper": dict(sy=0.88), "head": dict(f=3, d=1), **SHUT, **ears(22), "tail": dict(turn=15), **arms(25)}),
        (29, {"all": dict(f=13), "upper": dict(sy=0.95), "head": dict(f=1), **ears(8), "tail": dict(turn=5)}),
        (33, {"all": dict(f=7, d=-5), "upper": dict(sy=1.04), **ears(14), "tail": dict(turn=-8)}),
        (37, {"all": dict(f=1), "upper": dict(sy=0.9), **ears(-12), "tail": dict(turn=8)}),
        (41, {"upper": dict(sy=0.97), **ears(-4)}),
        (44, REST)]),
    "Hit": dict(length=30, what="knocked back on its heels, eyes shut, ears thrown forward, then shakes it off", poses=[
        (0, REST),
        (2, {"all": dict(f=-5), "upper": dict(sy=0.94), "head": dict(f=-2, d=-1), **SHUT, **ears(28), "tail": dict(turn=20), **arms(30)}),
        (5, {"all": dict(f=-8), "upper": dict(sy=0.9), "head": dict(f=-3, d=-1), **SHUT, **ears(36), "tail": dict(turn=28), **arms(40)}),
        (9, {"all": dict(f=-7), "upper": dict(sy=0.94), "head": dict(f=-2), **SHUT, **ears(-18), "tail": dict(turn=10), **arms(20)}),
        (13, {"all": dict(f=-7), "upper": dict(sy=0.92), "head": dict(f=-2, d=1), **SHUT, **droop(14), **arms(10)}),
        (18, {"all": dict(f=-4), "head": dict(f=-1), **SHUT, **droop(8)}),
        (22, {"all": dict(f=-2), "upper": dict(sy=1.03), **ears(6)}),
        (25, REST)]),
    "Faint": dict(length=60, what="eyes shut, wobbles with drooping ears, flops forward on its face and lies still", poses=[
        (0, REST),
        (4, {"head": dict(d=1), **SHUT, **droop(10)}),
        (9, {"upper": dict(f=-2, sy=0.96), "head": dict(f=-1, d=1), **SHUT, **droop(18), **arms(-15)}),
        (15, {"upper": dict(f=2, sy=0.94), "head": dict(f=1, d=2), **SHUT, **droop(26), **arms(-25)}),
        (21, {"upper": dict(f=-1, sy=0.92), "head": dict(f=-1, d=2), **SHUT, **droop(32), **arms(-30), "tail": dict(turn=-15)}),
        (26, {"all": dict(turn=30, d=-1), **SHUT, **ears(-30), **arms(-30), "tail": dict(turn=-20)}),
        (29, {"all": dict(turn=62, front=dict(turn=62, d=-3, f=-2), back=dict(turn=62, d=-6, f=-2)), **SHUT, **ears(-38), **arms(-30), "tail": dict(turn=-25)}),
        (32, {"all": dict(front=dict(turn=90, d=-5, f=-4), back=dict(turn=90, d=-12, f=-4)), **SHUT, **ears(-25, -34), "tail": dict(turn=-30)}),
        (35, {"all": dict(front=dict(turn=90, d=-8, f=-5), back=dict(turn=90, d=-15, f=-5)), **SHUT, **ears(16, 4), "tail": dict(turn=10)}),
        (39, {"all": dict(front=dict(turn=90, d=-5, f=-5), back=dict(turn=90, d=-12, f=-5)), **SHUT, **ears(-4, -12), "tail": dict(turn=-20)}),
        (44, {"all": dict(front=dict(turn=90, d=-5, f=-5), back=dict(turn=90, d=-12, f=-5)), **SHUT, **ears(-10, -20), "tail": dict(turn=-30)})]),
}
