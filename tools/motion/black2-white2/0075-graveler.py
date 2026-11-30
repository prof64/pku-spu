SPRITE = "black2-white2/0075-graveler.spu"
# Graveler: a boulder on two small feet, two raised fists and two more arms folded on its belly. It rears
# back, leaps and brings both fists down; flinches back with its hands thrown open; topples onto its side.
# the boulder turns about its middle, so a topple is a roll in place
PIVOT = dict(front=(3, -25), back=(1, -23))
GROUPS = {
    # everything above the feet: slides and squashes as one, about the hips
    "upper": dict(front=["body", "mouse", "hand-l", "hand-l2", "hand-r", "hand-r2", "hand-l3b", "hand-l3", "hand-r3b", "hand-r4"],
                  back=["body01", "r-arm01", "r-hand01", "l-arm01", "l-hand01", "parts01", "parts02"],
                  pivot=dict(front=(3, -5), back=(1, -4))),
    # the raised arm on the foe's side (screen-left from the front, screen-right from behind), and its fist
    "arm-near": dict(front=["hand-l", "hand-l2"], back=["r-arm01", "r-hand01"], pivot=dict(front=(-12, -24), back=(17, -20)), parent="upper"),
    "fist-near": dict(front=["hand-l2"], back=["r-hand01"], pivot=dict(front=(-23, -28), back=(29, -24)), parent="arm-near"),
    "arm-far": dict(front=["hand-r", "hand-r2"], back=["l-arm01", "l-hand01"], pivot=dict(front=(19, -22), back=(-14, -21)), parent="upper"),
    "fist-far": dict(front=["hand-r2"], back=["l-hand01"], pivot=dict(front=(30, -25), back=(-23, -26)), parent="arm-far"),
    # the folded lower arms: only the front view draws them whole
    "low-near": dict(front=["hand-l3b", "hand-l3"], back=["parts02"], pivot=dict(front=(-14, -28), back=(14, -14)), parent="upper"),
    "low-far": dict(front=["hand-r3b", "hand-r4"], back=["parts01"], pivot=dict(front=(21, -27), back=(-12, -16)), parent="upper"),
}
SWAPS = {"eyes": dict(front=("body-overlay", {"open": "body-eyes-open", "closed": "body-eyes-closed"})),
         "mouth": dict(front=("mouse", {"shut": "mouse", "open": "mouse-2"})),
         "hand-near": dict(front=("hand-l2", {"fist": "hand-l2", "open": "hand-l2-2"}), back=("r-hand01", {"fist": "r-hand01", "open": "r-hand01-2"})),
         "hand-far": dict(front=("hand-r2", {"fist": "hand-r2", "open": "hand-r2-2"}), back=("l-hand01", {"fist": "l-hand01", "open": "l-hand01-2"}))}
REST = {}
SHUT = {"eyes": "closed"}
OPEN = {"hand-near": "open", "hand-far": "open"}
# both raised fists come forward and down together (negative: thrown up and back). On screen the two arms
# turn opposite ways, the far one a little less.
def arms(a, k=0.75): return {"arm-near": dict(turn=a), "arm-far": dict(turn=-a * k)}
# the boulder slides level on screen (f toward the foe) and sinks by `drop`, so it stays seated on its feet
def slide(f, drop=0, sy=1.0): return dict(front=dict(f=f, d=-0.4 * f + drop, sy=sy), back=dict(f=f, d=0.4 * f + drop, sy=sy))
# lying on its side: rolled a quarter turn away from the foe, resting on the floor in each view
def down(bounce=0, sx=1.0): return dict(front=dict(turn=-90, f=-6, d=5 - bounce, sx=sx), back=dict(turn=-90, f=-6, d=-1 - bounce, sx=sx))
MOVES = {
    "Attack": dict(length=48, what="rears back with both fists high, leaps and slams them down", poses=[
        (0, REST),
        (3, {"upper": slide(-2, 1, 0.95), **arms(-10)}),
        (6, {"upper": slide(-3, 1, 0.9), **arms(-22)}),
        (14, {"upper": slide(-4, 2, 0.88), **arms(-30)}),
        (17, {"all": dict(f=3, d=-6), "upper": dict(sy=1.05), **arms(-20), "mouth": "open"}),
        (19, {"all": dict(f=9, d=-8), **arms(20), "mouth": "open"}),
        (21, {"all": dict(f=12, d=-3), **arms(50), "mouth": "open"}),
        (23, {"all": dict(f=13), "upper": dict(sy=0.88), **arms(70), "mouth": "open"}),
        (29, {"all": dict(f=13), "upper": dict(sy=0.94), **arms(60), "mouth": "open"}),
        (33, {"all": dict(f=7, d=-4), **arms(25)}),
        (37, {"all": dict(f=2), "upper": dict(sy=0.94), **arms(8)}),
        (41, REST)]),
    "Hit": dict(length=28, what="jolts back, eyes shut, hands thrown open", poses=[
        (0, REST),
        (2, {"all": dict(f=-2), "upper": slide(-2, 1, 0.94), **SHUT, **OPEN, **arms(-18), "mouth": "open"}),
        (5, {"all": dict(f=-4), "upper": slide(-3, 1, 0.91), **SHUT, **OPEN, **arms(-28), "mouth": "open"}),
        (9, {"all": dict(f=-4), "upper": slide(-1, 0, 0.95), **SHUT, **OPEN, **arms(-15), "mouth": "open"}),
        (13, {"all": dict(f=-4), "upper": slide(-2, 1), **SHUT, **OPEN, **arms(-22)}),
        (17, {"all": dict(f=-2), **SHUT, **arms(-8)}),
        (22, REST)]),
    "Faint": dict(length=58, what="sways, topples backward onto its side and lies still", poses=[
        (0, REST),
        (5, {"upper": slide(-2), **SHUT, **arms(-8)}),
        (11, {"upper": slide(2, 0, 0.96), **SHUT, **arms(10)}),
        (17, {"upper": slide(-3, 1, 0.93), **SHUT, **OPEN, **arms(-15)}),
        (23, {"all": dict(turn=-35, f=-2), **SHUT, **OPEN, **arms(-25)}),
        (26, {"all": dict(turn=-70, f=-4, d=1), **SHUT, **OPEN, "arm-near": dict(turn=-30), "arm-far": dict(turn=60)}),
        (29, {"all": down(0, 0.9), **SHUT, **OPEN, "arm-near": dict(turn=-30), "arm-far": dict(turn=90), "mouth": "open"}),
        (33, {"all": down(3), **SHUT, **OPEN, "arm-near": dict(turn=-15), "arm-far": dict(turn=90), "mouth": "open"}),
        (37, {"all": down(0, 0.95), **SHUT, **OPEN, "arm-near": dict(turn=-40), "arm-far": dict(turn=90)})]),
}
