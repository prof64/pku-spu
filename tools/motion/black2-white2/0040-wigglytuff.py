SPRITE = "black2-white2/0040-wigglytuff.spu"
# Wigglytuff: a tall soft body on small feet, long ears, short arms. It winds its near arm back and lunges
# in with a slap, is knocked back with its ears trailing, and falls over backward onto its back.
PIVOT = dict(front=(5, 0), back=(-2, 0))
GROUPS = {
    # everything above the feet: slides, squashes and leans as one
    "upper": dict(front=["mimi-r-b", "hear-b", "mouse-b", "hand-r-b", "body-b", "hand-l-b", "mimi-l-b"],
                  back=["l-ude-b", "l-mimi-b", "karada-b", "kami-b", "r-mimi-b", "r-ude-b"],
                  pivot=dict(front=(5, -6), back=(-2, -4))),
    "ear-foe": dict(front=["mimi-l-b"], back=["l-mimi-b"], pivot=dict(front=(-1, -36), back=(5, -36)), parent="upper"),
    "ear-far": dict(front=["mimi-r-b"], back=["r-mimi-b"], pivot=dict(front=(11, -37), back=(-11, -36)), parent="upper"),
    "arm-foe": dict(front=["hand-l-b"], back=["l-ude-b"], pivot=dict(front=(-6, -23), back=(12, -22)), parent="upper"),
    "arm-far": dict(front=["hand-r-b"], back=["r-ude-b"], pivot=dict(front=(15, -23), back=(-15, -22)), parent="upper"),
}
# the back view has no face
SWAPS = {"eyes": dict(front=("body-b-overlay", {"open": "body-b-eyes-open", "closed": "body-b-eyes-closed"})),
         "mouth": dict(front=("mouse-b", {"open": "mouse-b", "shut": "mouse-b-2"}))}

def ears(a, b=None): return {"ear-foe": dict(turn=a), "ear-far": dict(turn=a if b is None else b)}
def arms(a, b): return {"arm-foe": dict(turn=a), "arm-far": dict(turn=b)}
REST = {}
SHUT = {"eyes": "closed"}
GRIT = {"mouth": "shut"}
OUT = {"eyes": "closed", "mouth": "shut"}
# falling backward: the feet slip toward the foe (f) as the body turns away from it; `lift` keeps the
# lowest point on the floor. Toward the foe is down the screen in front and up it in back, so each view
# takes that out of its own lift (`back`: the back view's flank is 2 pixels narrower).
def fall(turn, f, lift, ear_foe, ear_far, arm=(-40, 40), back=0, **more):
    return {"all": dict(front=dict(turn=turn, f=f, d=lift - 0.4 * f), back=dict(turn=turn, f=f, d=lift + 0.4 * f + back)),
            **ears(ear_foe, ear_far), **arms(*arm), **more}

MOVES = {
    "Attack": dict(length=52, what="winds its near arm back, lunges in and slaps, steps back", poses=[
        (0, REST),
        (3, {"upper": dict(sy=0.96), **ears(-8), **arms(-20, 10)}),
        (7, {"all": dict(f=-3), "upper": dict(sy=0.93, sx=1.03), **GRIT, **ears(-20), **arms(-50, 20)}),
        (14, {"all": dict(f=-4), "upper": dict(sy=0.9, sx=1.04), **GRIT, **ears(-28), **arms(-70, 30)}),
        (18, {"all": dict(f=3, d=-3), "upper": dict(sy=1.04), **GRIT, **ears(10), **arms(-30, 0)}),
        (21, {"all": dict(f=10, d=-4), "upper": dict(sy=1.05), **ears(22), **arms(40, -20)}),
        (24, {"all": dict(f=12), "upper": dict(sy=0.93, sx=1.03), **ears(12), **arms(70, -30)}),
        (30, {"all": dict(f=11), "upper": dict(sy=0.97), **ears(0), **arms(55, -20)}),
        (35, {"all": dict(f=5, d=-3), **ears(-12), **arms(20, 0)}),
        (40, {"upper": dict(sy=0.95), **ears(-6)}),
        (45, REST)]),
    "Hit": dict(length=30, what="knocked back, eyes shut, ears and arms flung behind, then steadies", poses=[
        (0, REST),
        (2, {"all": dict(f=-4), "upper": dict(turn=-9, sy=0.95), **SHUT, **ears(-28, -18), **arms(-50, 50)}),
        (5, {"all": dict(f=-6, d=-2), "upper": dict(turn=-12, sy=0.93), **SHUT, **ears(-38, -22), **arms(-60, 60)}),
        (8, {"all": dict(f=-6), "upper": dict(sy=0.9, sx=1.05), **SHUT, **ears(-30), **arms(-40, 40)}),
        (12, {"all": dict(f=-5), "upper": dict(sy=1.02), **SHUT, **ears(-20), **arms(-20, 20)}),
        (17, {"all": dict(f=-3), "upper": dict(sy=0.97), **SHUT, **ears(-10)}),
        (22, {"all": dict(f=-1), **ears(-4)}),
        (26, REST)]),
    "Faint": dict(length=62, what="sways, its feet slip out and it falls on its back, ears flopping down", poses=[
        (0, REST),
        (5, {"upper": dict(turn=-5), **SHUT, **ears(-12)}),
        (11, {"upper": dict(turn=4), **SHUT, **ears(-22)}),
        (17, {"upper": dict(turn=-8, sy=0.96), **SHUT, **ears(-32), **arms(-30, 30)}),
        (23, fall(-30, 9, -3, -20, -20, **SHUT)),
        (27, fall(-65, 19, -10, 0, 0, **SHUT)),
        (31, fall(-90, 26, -18, 10, 10, back=2, **OUT)),
        (35, fall(-90, 26, -21, -10, 20, back=2, **OUT)),
        (39, fall(-90, 26, -18, -25, 30, back=2, **OUT)),
        (46, fall(-90, 26, -18, -40, 35, arm=(-20, 60), back=2, **OUT))]),
}
