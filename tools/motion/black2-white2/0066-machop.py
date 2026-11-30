SPRITE = "black2-white2/0066-machop.spu"
# Machop: a small fighter standing with its arms spread. It attacks with a karate chop, is knocked
# back with its arms flung up, and falls flat on its back.
GROUPS = {
    # everything above the legs: leans and squashes as one about the hips
    "upper": dict(front=["karada", "atama", "ude01", "ude02"],
                  back=["body01", "head01", "r-arm01", "l-arm01", "tail01"],
                  pivot=dict(front=(1, -12), back=(-2, -12))),
    "head": dict(front=["atama"], back=["head01"], pivot=dict(front=(3, -33), back=(0, -33)), parent="upper"),
    # its right arm: the one on the foe's side in both views
    "arm-near": dict(front=["ude01"], back=["r-arm01"], pivot=dict(front=(-3, -28), back=(4, -29)), parent="upper"),
    "arm-far": dict(front=["ude02"], back=["l-arm01"], pivot=dict(front=(5, -26), back=(-7, -28)), parent="upper"),
    # legs with their feet, about the hips: only the fall brings them together
    "leg-near": dict(front=["asi01", "r-foot01"], back=["r-leg01", "r-foot01"], pivot=dict(front=(-3, -13), back=(3, -13))),
    "leg-far": dict(front=["asi02", "l-foot01"], back=["l-leg01", "l-foot01"], pivot=dict(front=(4, -13), back=(-4, -13))),
}
# the back view shows no face
SWAPS = {"eyes": dict(front=("atama-overlay", {"open": "atama-eyes-open", "closed": "atama-eyes-closed"}))}

def arms(near, far): return {"arm-near": dict(turn=near), "arm-far": dict(turn=far)}
REST = {}
SHUT = {"eyes": "closed"}
# flat on its back: the whole body a quarter turn away from the foe, lifted so its back rests on the floor,
# slid back into the frame; legs together, arms at its sides
def legs(a): return {"leg-near": dict(turn=a), "leg-far": dict(turn=-a)}
def fall(turn, lift, slide, near, far, leg):
    return {"all": dict(front=dict(turn=turn, d=lift, x=-slide), back=dict(turn=turn, d=lift, x=slide)), **SHUT, **arms(near, far), **legs(leg)}

MOVES = {
    "Attack": dict(length=48, what="raises its right hand, steps in and chops down", poses=[
        (0, REST),
        (3, {"upper": dict(sy=0.95), **arms(-25, -8)}),
        (6, {"upper": dict(sy=0.9, turn=-6), **arms(-55, -18)}),
        (13, {"upper": dict(sy=0.88, turn=-8), "head": dict(f=-1), **arms(-65, -22)}),
        (17, {"all": dict(f=5, d=-2), "upper": dict(sy=1.03, turn=4), **arms(-35, -10)}),
        (20, {"all": dict(f=11), "upper": dict(turn=9), "head": dict(f=1), **arms(38, -32)}),
        (24, {"all": dict(f=11), "upper": dict(turn=6, sy=0.96), "head": dict(f=1), **arms(44, -36)}),
        (32, {"all": dict(f=6, d=-1), "upper": dict(turn=4), **arms(18, -14)}),
        (37, {"all": dict(f=2), "upper": dict(sy=0.96), **arms(6, -5)}),
        (42, REST)]),
    "Hit": dict(length=28, what="knocked back, arms flung up, eyes shut", poses=[
        (0, REST),
        (2, {"all": dict(f=-4), "upper": dict(turn=-10, sy=0.95), **SHUT, **arms(-25, 25)}),
        (5, {"all": dict(f=-6), "upper": dict(turn=-14, sy=0.93), "head": dict(f=-1), **SHUT, **arms(-38, 38)}),
        (9, {"all": dict(f=-5), "upper": dict(turn=-9), **SHUT, **arms(-28, 28)}),
        (13, {"all": dict(f=-5), "upper": dict(turn=-12), **SHUT, **arms(-32, 32)}),
        (17, {"all": dict(f=-2), "upper": dict(turn=-4), **arms(-12, 12)}),
        (22, REST)]),
    "Faint": dict(length=56, what="sways, its arms drop, and it falls flat on its back", poses=[
        (0, REST),
        (5, {"upper": dict(turn=-6), **SHUT, **arms(20, -20)}),
        (11, {"upper": dict(turn=5), **SHUT, **arms(40, -40)}),
        (17, {"upper": dict(turn=-9, sy=0.94), **SHUT, **arms(55, -55)}),
        (23, fall(-30, -2, 3, 60, -60, 12)),
        (27, fall(-65, -6, 8, 65, -65, 22)),
        (31, fall(-90, -13, 12, 70, -70, 25)), (35, fall(-90, -16, 12, 55, -60, 25)), (39, fall(-90, -13, 12, 62, -66, 25))]),
}
