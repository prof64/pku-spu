SPRITE = "black2-white2/0056-mankey.spu"
# Mankey: a round pig monkey on two thin legs, one fist up, one fist out toward the foe, a long curled tail.
# It attacks with a leaping jab of the fist it holds toward the foe, is knocked back with its arms flung up,
# and faints by buckling and tipping over onto its side.
GROUPS = {
    # the ball of a body with its arms and tail: slides and squashes over the legs, which stay planted
    "upper": dict(front=["kao", "ude1", "ude2", "ude3", "ude4", "o"],
                  back=["head", "body", "arm-l", "hand-l", "arm-r", "hand-r", "tail"],
                  pivot=dict(front=(5, -13), back=(1, -11))),
    # the arm held out toward the foe (the one that punches)
    "jab": dict(front=["ude3", "ude4"], back=["arm-r", "hand-r"], pivot=dict(front=(-4, -29), back=(11, -26)), parent="upper"),
    # the arm held up, on the far side
    "guard": dict(front=["ude1", "ude2"], back=["arm-l", "hand-l"], pivot=dict(front=(14, -30), back=(-9, -26)), parent="upper"),
    "tail": dict(front=["o"], back=["tail"], pivot=dict(front=(14, -19), back=(-3, -16)), parent="upper"),
    # the leg that ends up on top when it lies on its side: it sinks onto the other one
    "leg-top": dict(front=["momo2", "asi2"], back=["leg-l", "foot-l"], pivot=dict(front=(12, -19), back=(-5, -14))),
}
# the Idle flares its nostrils by swapping the face: the moves hold one face (and flare it on the strike)
SWAPS = {
    "eyes": dict(front=("kao-overlay", {"open": "kao-eyes-open", "closed": "kao-eyes-closed", "flare": "kao-2-eyes-open"})),
    "face": dict(front=("kao", {"calm": "kao", "flare": "kao-2"}), back=("head", {"calm": "head", "flare": "head-2"})),
}
REST = {}
SHUT = {"eyes": "closed"}
FLARE = {"eyes": "flare", "face": "flare"}

def arms(jab=0, guard=0, tail=0):
    return {"jab": dict(turn=jab), "guard": dict(turn=guard), "tail": dict(turn=tail)}

# The punch. Toward the foe is down the screen from the front and up the screen from the back, so the fist
# is cocked up in the front view and down in the back view, and thrown the other way.
def punch(cock, reach=0, stretch=1.0):
    return {"jab": dict(front=dict(turn=-cock, f=reach, sx=stretch), back=dict(turn=cock * 0.8, f=reach, sx=stretch))}

# lying on its side toward the foe: the whole body a quarter turn, lifted until its flank rests on the floor;
# the arm underneath stretched out past the head, the upper arm and the tail hanging limp
def down(lift=0, guard=60, tail=-140, leg=-40):
    return {"all": dict(front=dict(turn=90, d=-12 + lift, f=-6), back=dict(turn=90, d=-19 + lift, f=-6)), **SHUT, **arms(-80, guard, tail),
            "leg-top": dict(turn=leg)}

MOVES = {
    "Attack": dict(length=48, what="crouches, leaps at the foe and jabs with its leading fist, hops back", poses=[
        (0, REST),
        (3, {"upper": dict(d=1, sy=0.96), **arms(0, -8, -6), **punch(10, -1)}),
        (6, {"all": dict(f=-3), "upper": dict(d=3, sy=0.91), **arms(0, -18, -15), **punch(28, -2)}),
        (13, {"all": dict(f=-4), "upper": dict(d=4, sy=0.88), **arms(0, -24, -20), **punch(38, -3), **FLARE}),
        (16, {"all": dict(f=5, d=-6), "upper": dict(sy=1.05), **arms(0, -30, 8), **punch(5, 1, 1.1), **FLARE}),
        (19, {"all": dict(f=10, d=-5), "upper": dict(sy=1.03), **arms(0, -42, 14), **punch(-18, 2, 1.25), **FLARE}),
        (22, {"all": dict(f=10), "upper": dict(d=2, sy=0.92), **arms(0, -36, 10), **punch(-20, 2, 1.12), **FLARE}),
        (27, {"all": dict(f=10), "upper": dict(d=1, sy=0.96), **arms(0, -20, 4), **punch(-10, 1)}),
        (31, {"all": dict(f=5, d=-4), **arms(0, -10, -8)}),
        (35, {"upper": dict(d=2, sy=0.93), **arms(0, -6, -6), **punch(6)}),
        (39, REST)]),
    "Hit": dict(length=28, what="knocked back with its eyes shut and its arms flung up, then shakes it off", poses=[
        (0, REST),
        (2, {"all": dict(f=-5, d=-2), "upper": dict(sy=1.04), **SHUT, **arms(-30, 15, 20)}),
        (5, {"all": dict(f=-8), "upper": dict(d=3, sy=0.9), **SHUT, **arms(-40, 22, 26)}),
        (9, {"all": dict(f=-6), "upper": dict(d=1, sy=0.96), **SHUT, **arms(-25, 12, 12)}),
        (13, {"all": dict(f=-7), "upper": dict(d=2, sy=0.93), **SHUT, **arms(-32, 16, 18)}),
        (17, {"all": dict(f=-3), "upper": dict(d=1, sy=0.97), **arms(-12, 6, 6)}),
        (22, REST)]),
    "Faint": dict(length=58, what="sways with its arms dropping, buckles, then tips over onto its side and lies still", poses=[
        (0, REST),
        (5, {"upper": dict(f=-2), **SHUT, **arms(10, -20, -10)}),
        (11, {"upper": dict(f=2, d=1), **SHUT, **arms(20, -40, -25)}),
        (17, {"upper": dict(f=-1, d=3, sy=0.92), **SHUT, **arms(25, -55, -40)}),
        (23, {"all": dict(front=dict(turn=30, d=-3), back=dict(turn=30, d=-8)), **SHUT, **arms(0, -20, -70)}),
        (26, {"all": dict(front=dict(turn=60, d=-9, f=-3), back=dict(turn=60, d=-16, f=-3)), **SHUT, **arms(-40, 20, -110), "leg-top": dict(turn=-15)}),
        (29, down(leg=-25)),
        (32, down(-3, guard=45, tail=-125, leg=-30)),
        (36, down())]),
}
