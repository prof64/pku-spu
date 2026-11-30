SPRITE = "black2-white2/0005-charmeleon.spu"
# Charmeleon: a lean, bad-tempered lizard with long claws. It slashes (rears back with a claw cocked high,
# then lunges with its jaw open and rakes the claw down), is knocked back with its eyes shut when struck,
# and faints by sagging at the knees and pitching forward flat on its belly, the tail falling behind it.
PIVOT = dict(front=(5, -2), back=(2, -1))
GROUPS = {
    # everything above the legs: slides and squashes as one
    "upper": dict(front=["karada", "atama", "ago", "te01", "te02", "te03", "te04", "o", "h001"],
                  back=["body01", "head01", "jaw01", "l-arm01", "l-hand01", "r-arm01", "r-hand01", "tail01", "ef01"],
                  pivot=dict(front=(4, -4), back=(2, -3))),
    "head": dict(front=["atama", "ago"], back=["head01", "jaw01"], pivot=dict(front=(4, -37), back=(10, -37)), parent="upper"),
    "jaw": dict(front=["ago"], back=["jaw01"], pivot=dict(front=(4, -42), back=(9, -38)), parent="head"),
    # the arm on the foe's side does the slashing: upper arm from the shoulder, forearm and claws from the elbow
    "arm-near": dict(front=["te03", "te04"], back=["r-arm01", "r-hand01"], pivot=dict(front=(1, -33), back=(11, -30)), parent="upper"),
    "claw-near": dict(front=["te04"], back=["r-hand01"], pivot=dict(front=(-7, -30), back=(19, -25)), parent="arm-near"),
    "arm-far": dict(front=["te01", "te02"], back=["l-arm01", "l-hand01"], pivot=dict(front=(8, -33), back=(6, -32)), parent="upper"),
    # the legs only move in the faint: tucked along the body once it lies flat
    "leg-near": dict(front=["asi03", "asi04"], back=["r-leg01", "r-foot01"], pivot=dict(front=(0, -10), back=(9, -8))),
    "leg-far": dict(front=["asi01", "asi02"], back=["l-leg01", "l-foot01"], pivot=dict(front=(10, -11), back=(-6, -9))),
    "tail": dict(front=["o", "h001"], back=["tail01", "ef01"], pivot=dict(front=(12, -10), back=(-2, -12)), parent="upper"),
    # the flame stays upright at the tail's tip whatever the tail does
    "flame": dict(front=["h001"], back=["ef01"], pivot=dict(front=(29, -23), back=(-14, -38)), parent="tail"),
}
SWAPS = {"eyes": dict(front=("atama-overlay", {"open": "atama-eyes-open", "closed": "atama-eyes-closed"}),
                      back=("head01-overlay", {"open": "head01-eyes-open", "closed": "head01-eyes-closed"}))}

REST = {}
SHUT = {"eyes": "closed"}
GAPE = {"jaw": dict(d=2)}

def arms(near, claw=0, far=0):
    """near, claw: negative lifts, positive drops. far: positive lifts."""
    return {"arm-near": dict(turn=near), "claw-near": dict(turn=claw), "arm-far": dict(turn=far)}

def tail(a):
    """Positive lifts the tail; the flame is turned back so it stays upright."""
    return {"tail": dict(turn=a), "flame": dict(turn=-a)}

def fall(turn, front, back, tail_f, tail_b, head=0, near=(0, 0), claw=(0, 0), far=(0, 0), legs=0, flame=1.0, drop=0, out=0):
    """The whole body tipped toward the foe by `turn` degrees. front/back: (x, y) screen shift per view.
    tail_f/tail_b: the tail's own screen turn per view (so it drops to the floor behind);
    drop: its root slid down the rump, toward the floor once the body lies flat; out: and out past the feet."""
    return {"all": dict(front=dict(turn=turn, x=front[0], y=front[1]), back=dict(turn=turn, x=back[0], y=back[1])),
            "tail": dict(front=dict(rot=tail_f, x=-drop, y=out), back=dict(rot=tail_b, x=drop)),
            # undo the body's and the tail's turn: the flame stays upright
            "flame": dict(front=dict(rot=turn - tail_f, sx=flame, sy=flame), back=dict(rot=-turn - tail_b, sx=flame, sy=flame)),
            "head": dict(front=dict(x=head), back=dict(x=-head)),
            # per view (front, back): the arms folded along the body, the legs tucked
            "arm-near": dict(front=dict(turn=near[0]), back=dict(turn=near[1])),
            "claw-near": dict(front=dict(turn=claw[0]), back=dict(turn=claw[1])),
            "arm-far": dict(front=dict(rot=far[0]), back=dict(rot=far[1])),
            # `legs`: pixels each leg that sticks out is drawn in toward the body (so it does not poke through the floor)
            "leg-near": dict(front=dict(x=legs), back=dict(x=-legs)), "leg-far": dict(back=dict(x=legs)), **SHUT}

DOWN = dict(turn=90, tail_f=147, tail_b=-135, head=5, near=(65, 95), claw=(-30, 50), far=(45, -100), legs=6, drop=6, out=4)

MOVES = {
    "Attack": dict(length=52, what="rears back with a claw cocked high, lunges jaw open and slashes down, steps back", poses=[
        (0, REST),
        (3, {"upper": dict(sy=0.96, f=-1), **arms(-12, -25, 5), **tail(6)}),
        (6, {"all": dict(f=-2), "upper": dict(sy=0.93, f=-2), "head": dict(f=-2, d=-1), **arms(-28, -70, 12), **tail(8)}),
        (14, {"all": dict(f=-3), "upper": dict(sy=0.91, f=-2), "head": dict(f=-3, d=-1), **arms(-34, -85, 16), **tail(10)}),
        (17, {"all": dict(f=6, d=-3), "upper": dict(sy=1.03), "head": dict(f=1), **arms(-30, -60, 6), **tail(4), **GAPE}),
        (20, {"all": dict(f=13, d=-2), "head": dict(f=3, d=1), **arms(-15, -20, -8), **tail(-12), **GAPE}),
        (23, {"all": dict(f=14), "upper": dict(sy=0.95), "head": dict(f=3, d=1), **arms(8, 22, -12), **tail(-16), **GAPE}),
        (30, {"all": dict(f=10), "upper": dict(sy=0.97), "head": dict(f=1), **arms(6, 16, -6), **tail(-8)}),
        (35, {"all": dict(f=5, d=-2), **arms(3, 6)}),
        (40, {"upper": dict(sy=0.96), **tail(5)}),
        (45, REST)]),
    "Hit": dict(length=32, what="knocked back with its eyes shut, head thrown back and claws up, shakes, recovers", poses=[
        (0, REST),
        (2, {"all": dict(f=-5), "upper": dict(f=-2, sy=0.96), "head": dict(f=-3, d=-1), **arms(-10, -16, 14), **tail(6), **SHUT, **GAPE}),
        (5, {"all": dict(f=-8), "upper": dict(f=-2, sy=0.94), "head": dict(f=-4, d=-2), **arms(-14, -24, 20), **tail(10), **SHUT, **GAPE}),
        (8, {"all": dict(f=-6), "upper": dict(f=-1, sy=0.97), "head": dict(f=-2, d=-1), **arms(-8, -12, 10), **tail(5), **SHUT}),
        (11, {"all": dict(f=-8), "upper": dict(f=-2, sy=0.95), "head": dict(f=-3, d=-1), **arms(-12, -20, 16), **tail(8), **SHUT}),
        (16, {"all": dict(f=-5), "upper": dict(f=-1), "head": dict(f=-1), **arms(-6, -10, 8), **tail(4), **SHUT}),
        (21, {"all": dict(f=-2), "upper": dict(sy=0.98), **arms(-2, -4, 3), **tail(2)}),
        (26, REST)]),
    "Faint": dict(length=60, what="reels, sags at the knees, pitches forward flat on its belly, the tail falls behind; stays down", poses=[
        (0, REST),
        (4, {"upper": dict(f=-2, sy=0.98), "head": dict(f=-2, d=-1), **arms(-12, -15, 8), **tail(8), **SHUT}),
        (10, {"upper": dict(f=-3, sy=0.96), "head": dict(f=-3, d=-1), **arms(-18, -25, 12), **tail(12), **SHUT}),
        (16, {"upper": dict(f=1, sy=0.9), "head": dict(f=2, d=2), **arms(14, 10, -8), **tail(-8), **SHUT}),
        (22, fall(30, (3, -1), (-3, -1), 40, -35, near=(20, 30), claw=(5, 15), far=(15, -30), legs=1)),
        (25, fall(60, (10, -3), (-9, -5), 95, -85, head=2, near=(45, 65), claw=(-15, 30), far=(30, -65), legs=3)),
        (28, fall(**dict(DOWN, tail_f=132, tail_b=-118, drop=3, out=2), front=(18, -6), back=(-16, -13))),
        (32, fall(**DOWN, front=(18, -9), back=(-16, -16))),
        (36, fall(**DOWN, front=(18, -7), back=(-16, -14), flame=0.8)),
    ]),
}
