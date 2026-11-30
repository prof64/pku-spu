SPRITE = "black2-white2/0186-politoed.spu"
# Politoed: a frog that bounces. It attacks with Bounce (a deep crouch, a leap at the foe, a squashing
# belly-first landing, a hop back), flinches with its eyes shut, and keels over onto its side.
GROUPS = {
    # body, head and arms: squash and stretch about the hips, above the legs
    "upper": dict(front=["body-a", "head-a", "tosaka-a", "hand-r-a", "hand-l-ude", "hand-l-te"],
                  back=["body2", "body1", "atama", "ago", "tuno", "ude-r", "ude-l"],
                  pivot=dict(front=(-1, -12), back=(-5, -10))),
    # the curl on its head, about where it springs from
    "curl": dict(front=["tosaka-a"], back=["tuno"], pivot=dict(front=(3, -42), back=(-4, -43)), parent="upper"),
    # the arm on the foe's side and the one away from it, about the shoulders
    "arm-near": dict(front=["hand-r-a"], back=["ude-r"], pivot=dict(front=(-11, -28), back=(3, -24)), parent="upper"),
    "arm-far": dict(front=["hand-l-ude", "hand-l-te"], back=["ude-l"], pivot=dict(front=(5, -26), back=(-10, -25)), parent="upper"),
    # the legs, about the hips: planted unless it leaps or lies down
    "leg-near": dict(front=["foot-r-a"], back=["foot1-r", "foot2-r", "foot2-r1"], pivot=dict(front=(-9, -17), back=(1, -14))),
    "leg-far": dict(front=["foot-l-a"], back=["foot1-l", "foot2-l", "foot2-l1"], pivot=dict(front=(6, -16), back=(-10, -14))),
}
# eyes open and shut; in the back view the feet also have the hanging drawings its own hop uses
SWAPS = {"eyes": dict(front=("head-a-overlay", {"open": "head-a-eyes-open", "closed": "head-a-eyes-closed"}),
                      back=("atama-overlay", {"open": "tuno-eyes-open", "closed": "tuno-eyes-closed"})),
         "foot-near": dict(back=("foot2-r", {"flat": "foot1-r", "hang": "foot2-r1-2"})),
         "toe-near": dict(back=("foot2-r1", {"flat": "foot2-r1", "hang": "foot2-r1"})),
         "foot-far": dict(back=("foot2-l", {"flat": "foot2-l1-2", "hang": "foot2-l1"})),
         "toe-far": dict(back=("foot2-l1", {"flat": "foot2-r1", "hang": "foot2-r1"}))}


def arms(near, far): return {"arm-near": dict(turn=near), "arm-far": dict(turn=far)}
def legs(near, far, sy=1.0): return {"leg-near": dict(turn=near, sy=sy), "leg-far": dict(turn=far, sy=sy)}
REST = {}
SHUT = {"eyes": "closed"}
HANG = {"foot-near": "hang", "foot-far": "hang"}


def back(px, turn=0, d=0):
    """Away from the foe by px screen pixels (right in the front view, left in the back one), turned and lifted.
    d is one number, or (front, back) when the views need their own lift."""
    df, db = d if isinstance(d, tuple) else (d, d)
    back_x = -px if px < 12 else -18                       # the back view needs more room: its curl reaches further
    return dict(front=dict(x=px, turn=turn, d=df), back=dict(x=back_x, turn=turn, d=db))

MOVES = {
    "Attack": dict(length=52, what="crouches deep, leaps at the foe and lands on it belly first, hops back", poses=[
        (0, REST),
        (3, {"upper": dict(sy=0.92, sx=1.03), **arms(-8, 8)}),
        (6, {"all": dict(f=-2), "upper": dict(sy=0.84, sx=1.07), "curl": dict(turn=10), **arms(-14, 14)}),
        (12, {"all": dict(f=-3), "upper": dict(sy=0.8, sx=1.1), "curl": dict(turn=12), **arms(-16, 16)}),
        (15, {"all": dict(f=5, d=-10), "upper": dict(sy=1.12, sx=0.94), "curl": dict(turn=-15), **arms(-20, 20), **legs(0, 0, 1.2), **HANG}),
        (18, {"all": dict(f=10, d=-14), "upper": dict(sy=1.06, sx=0.97), "curl": dict(turn=-20), **arms(-10, 15), **legs(-8, 8, 1.1), **HANG}),
        (21, {"all": dict(f=13, d=-5), "upper": dict(sy=1.0), "curl": dict(turn=-10), **arms(20, -10), **HANG}),
        (23, {"all": dict(f=14), "upper": dict(sy=0.8, sx=1.15), "curl": dict(turn=20), **arms(35, -20)}),
        (28, {"all": dict(f=14), "upper": dict(sy=0.88, sx=1.08), "curl": dict(turn=8), **arms(28, -15)}),
        (32, {"all": dict(f=8, d=-6), "upper": dict(sy=1.05, sx=0.97), "curl": dict(turn=-8), **arms(8, 0), **legs(0, 0, 1.1)}),
        (36, {"all": dict(f=2), "upper": dict(sy=0.9, sx=1.05), "curl": dict(turn=6)}),
        (40, {"upper": dict(sy=0.96, sx=1.02)}),
        (44, REST)]),
    "Hit": dict(length=30, what="jolts back with its eyes shut, arms flung up", poses=[
        (0, REST),
        (2, {"all": dict(f=-6), "upper": dict(sy=0.9, sx=1.06), "curl": dict(turn=25), **SHUT, **arms(-18, 18)}),
        (5, {"all": dict(f=-8, d=-2), "upper": dict(sy=1.06, sx=0.96), "curl": dict(turn=15), **SHUT, **arms(-22, 22)}),
        (9, {"all": dict(f=-6), "upper": dict(sy=0.94, sx=1.03), "curl": dict(turn=-10), **SHUT, **arms(-12, 12)}),
        (13, {"all": dict(f=-7), "upper": dict(sy=0.97), "curl": dict(turn=8), **SHUT, **arms(-16, 16)}),
        (17, {"all": dict(f=-4), "curl": dict(turn=-4), **arms(-6, 6)}),
        (21, {"all": dict(f=-2), **arms(-2, 2)}),
        (25, REST)]),
    "Faint": dict(length=60, what="its legs give way, it staggers back, then keels over onto its side and lies still", poses=[
        (0, REST),
        (4, {"upper": dict(sy=0.92, sx=1.04), **SHUT, "curl": dict(turn=-15), **arms(12, -12)}),
        (9, {"all": back(4), "upper": dict(sy=0.88, sx=1.06), **SHUT, "curl": dict(turn=-25), **arms(18, -18), **legs(8, -8)}),
        (14, {"all": back(8, turn=-5), "upper": dict(sy=0.86, sx=1.06), **SHUT, "curl": dict(turn=-30), **arms(22, -22), **legs(8, -8)}),
        (18, {"all": back(10, turn=5), "upper": dict(sy=0.86, sx=1.06), **SHUT, "curl": dict(turn=-30), **arms(22, -22), **legs(8, -8)}),
        (21, {"all": back(11, turn=25, d=-2), "upper": dict(sy=0.9), **SHUT, "curl": dict(turn=-20), **arms(30, -40), **legs(15, -5)}),
        (24, {"all": back(12, turn=50, d=(-8, -6)), "upper": dict(sy=0.92), **SHUT, "curl": dict(turn=-10), **arms(50, -80), **legs(25, 0)}),
        (27, {"all": back(12, turn=75, d=(-14, -9)), "upper": dict(sy=0.92), **SHUT, **arms(75, -100), **legs(35, 0)}),
        (30, {"all": back(12, turn=90, d=(-18, -10)), **SHUT, "curl": dict(turn=15), **arms(90, -110), **legs(35, 0)}),
        (33, {"all": back(12, turn=90, d=(-20, -12)), **SHUT, "curl": dict(turn=5), **arms(90, -110), **legs(35, 0)}),
        (36, {"all": back(12, turn=90, d=(-18, -10)), **SHUT, "curl": dict(turn=-10), **arms(90, -110), **legs(35, 0)})]),
}
