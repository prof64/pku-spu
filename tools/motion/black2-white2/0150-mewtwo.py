SPRITE = "black2-white2/0150-mewtwo.spu"
# Mewtwo: stands upright, one hand held out at the foe, long tail curled up behind. It draws that hand back and
# drives the palm at the foe on a glide, is knocked back with its eyes shut, and when it faints its knees give,
# it pitches forward onto its front and lies still, arms limp and tail flopped down behind it.
GROUPS = {
    # everything above the hips
    "upper": dict(front=["body02", "body01", "neck01", "head01", "r-arm01", "r-yubi01", "r-yubi02", "l-arm01", "l-yubi01", "l-yubi02", "l-yubi03"],
                  back=["body02", "body01", "head01", "r-arm01", "r-yubi01", "r-yubi02", "r-yubi03", "l-arm01", "l-yubi01"],
                  pivot=dict(front=(2, -28), back=(4, -27))),
    "head": dict(front=["head01", "neck01"], back=["head01"], pivot=dict(front=(4, -46), back=(4, -47)), parent="upper"),
    # the arm held out at the foe, from the shoulder, and its hand from the wrist
    "arm-near": dict(front=["r-arm01", "r-yubi01", "r-yubi02"], back=["r-arm01", "r-yubi01", "r-yubi02", "r-yubi03"],
                     pivot=dict(front=(-1, -42), back=(9, -40)), parent="upper"),
    "hand-near": dict(front=["r-yubi01", "r-yubi02"], back=["r-yubi01", "r-yubi02", "r-yubi03"],
                      pivot=dict(front=(-20, -33), back=(24, -34)), parent="arm-near"),
    "arm-far": dict(front=["l-arm01", "l-yubi01", "l-yubi02", "l-yubi03"], back=["l-arm01", "l-yubi01"],
                    pivot=dict(front=(3, -42), back=(-3, -40)), parent="upper"),
    "hand-far": dict(front=["l-yubi01", "l-yubi02", "l-yubi03"], back=["l-yubi01"],
                     pivot=dict(front=(18, -33), back=(-18, -37)), parent="arm-far"),
    "leg-near": dict(front=["r-leg01", "r-foot01"], back=["r-leg01"], pivot=dict(front=(-3, -28), back=(10, -28))),
    "leg-far": dict(front=["l-leg01", "l-foot01"], back=["l-leg01"], pivot=dict(front=(8, -28), back=(-3, -28))),
    # the tail from its root, then each stretch of it from the bend before
    "tail": dict(front=["o02", "o03", "o04", "o05"], back=["o02", "o03", "o04", "o05"], pivot=dict(front=(9, -22), back=(4, -22))),
    "tail-mid": dict(front=["o03", "o04", "o05"], back=["o03", "o04", "o05"], pivot=dict(front=(25, -39), back=(-15, -40)), parent="tail"),
    "tail-top": dict(front=["o04", "o05"], back=["o04", "o05"], pivot=dict(front=(20, -55), back=(-15, -57)), parent="tail-mid"),
    "tail-end": dict(front=["o05"], back=["o05"], pivot=dict(front=(36, -56), back=(-30, -59)), parent="tail-top"),
}
SWAPS = {"eyes": dict(front=("head01-overlay", {"open": "head01-eyes-open", "closed": "head01-eyes-closed"}),
                      back=("head01-overlay", {"open": "head01-eyes-open", "closed": "head01-eyes-closed"}))}

REST = {}
SHUT = {"eyes": "closed"}
# the tail: positive swings it up and over toward the foe, negative lets it trail behind
def tail(a, b=0, c=0, e=0): return {"tail": dict(turn=a), "tail-mid": dict(turn=b), "tail-top": dict(turn=c), "tail-end": dict(turn=e)}

def pv(front, back): return dict(front=front, back=back)

# falling forward onto its front, head toward the foe: the whole body turned toward the foe by `a` degrees about the feet,
# slid back `x` pixels on screen (the legs fold back under it) and lifted `lift` (negative: up) so nothing sinks into the
# floor. The limbs hang limp: the near arm swings in under the chest, the far arm drops over its side, the legs lie back
# straight, and the tail flops down behind it onto the floor (each view by its own numbers: the tail leaves the body on
# its side in the front view and from the middle of its back in the back view).
def fall(a, x, lift, near, far, legs, tail_f, tail_b):
    return {"all": pv(dict(turn=a, x=x[0], d=lift[0]), dict(turn=a, x=x[1], d=lift[1])), **SHUT,
            "arm-near": pv(dict(turn=near[0]), dict(turn=near[1])), "arm-far": pv(dict(turn=far[0]), dict(turn=far[1])),
            "hand-near": dict(turn=15),
            "leg-near": pv(dict(turn=legs[0]), dict(turn=legs[1])), "leg-far": pv(dict(turn=legs[2]), dict(turn=legs[3])),
            **{g: pv(dict(turn=f), dict(turn=b)) for g, f, b in zip(("tail", "tail-mid", "tail-top", "tail-end"), tail_f, tail_b)}}

WIND = {"all": dict(f=-4, sy=0.96), "upper": dict(f=-1), "head": dict(f=-1), "arm-near": dict(turn=-55, f=-2), "hand-near": dict(turn=-20),
        "arm-far": dict(turn=-14), **tail(-8, -6)}
THRUST = {"all": dict(f=11, d=-2), "upper": dict(f=2, d=1), "head": dict(f=1), "arm-near": dict(turn=-6, f=3), "hand-near": dict(turn=-25),
          "arm-far": dict(turn=16), **tail(12, 10, 6)}

# fainting: it sags, its knees give, then it falls
SAG = {**SHUT, "all": dict(sy=0.96), "upper": dict(f=1, d=1), "head": dict(f=1, d=1), "arm-near": dict(turn=22), "hand-near": dict(turn=15),
       "arm-far": dict(turn=-15), **tail(-4, -4, 4)}
KNEES = {**SHUT, "all": dict(sy=0.92, f=1), "upper": dict(f=2, d=2), "head": dict(f=1, d=2), "arm-near": dict(turn=35), "hand-near": dict(turn=20),
         "arm-far": dict(turn=-25), **tail(-10, -8, 8, 6)}
LIE_SETTLE = fall(90, (26, -24), (-9, -15), (66, 72), (-80, -76), (24, 15, -28, -25), (-168, -8, 85, 45), (-88, -82, 38, 42))
LIE = fall(90, (26, -24), (-9, -15), (66, 72), (-85, -80), (24, 15, -28, -25), (-175, -5, 95, 50), (-93, -88, 43, 48))

MOVES = {
    "Attack": dict(length=52, what="draws its hand back, then glides at the foe and drives the palm out", poses=[
        (0, REST), (3, {"all": dict(f=-2), "arm-near": dict(turn=-25), **tail(-4)}),
        (6, WIND), (13, {**WIND, "all": dict(f=-5, sy=0.94), "arm-near": dict(turn=-65, f=-2)}),
        (17, {"all": dict(f=4, d=-1), "arm-near": dict(turn=-25), **tail(4, 4)}),
        (20, THRUST), (23, {**THRUST, "all": dict(f=12, d=-2), "arm-near": dict(turn=-6, f=4)}), (30, {**THRUST, **tail(6, 4, 2)}),
        (36, {"all": dict(f=6, d=-1), "arm-near": dict(turn=-4), "arm-far": dict(turn=-12), **tail(-4)}),
        (41, {"all": dict(f=2), **tail(-2)}), (46, REST)]),
    "Hit": dict(length=30, what="is knocked back, eyes shut, arms and tail thrown up, then steadies", poses=[
        (0, REST),
        (2, {"all": dict(f=-4), "upper": dict(f=-2), "head": dict(f=-1, d=-1), **SHUT, "arm-near": dict(turn=-18), "arm-far": dict(turn=14), **tail(-8, -6)}),
        (5, {"all": dict(f=-8), "upper": dict(f=-3), "head": dict(f=-2, d=-1), **SHUT, "arm-near": dict(turn=-32), "hand-near": dict(turn=-15),
             "arm-far": dict(turn=24), **tail(-14, -10, -6)}),
        (9, {"all": dict(f=-6), "upper": dict(f=-2), "head": dict(f=-1), **SHUT, "arm-near": dict(turn=-20), "arm-far": dict(turn=14), **tail(-8, -4)}),
        (13, {"all": dict(f=-7), "upper": dict(f=-2), "head": dict(f=-2, d=-1), **SHUT, "arm-near": dict(turn=-26), "arm-far": dict(turn=18), **tail(-10, -8)}),
        (18, {"all": dict(f=-4), "upper": dict(f=-1), **SHUT, "arm-near": dict(turn=-10), "arm-far": dict(turn=6), **tail(4)}),
        (22, {"all": dict(f=-1), **tail(-3)}), (25, REST)]),
    "Faint": dict(length=60, what="staggers, its knees give, it pitches forward onto its front and lies still, its tail limp behind", poses=[
        (0, REST),
        (3, {"all": dict(f=-3), "upper": dict(f=-1), "head": dict(f=-1, d=-1), **SHUT, "arm-near": dict(turn=-12), "arm-far": dict(turn=10), **tail(-8, -6)}),
        (8, SAG), (13, KNEES),
        (20, fall(25, (6, -6), (-2, -2), (45, 45), (-40, -40), (5, 5, -8, -8), (-45, -10, 20, 10), (-25, -30, 15, 10))),
        (23, fall(55, (14, -14), (-6, -8), (55, 60), (-60, -60), (12, 10, -16, -16), (-110, -10, 50, 30), (-55, -60, 30, 30))),
        (26, fall(90, (26, -24), (-8, -14), (62, 66), (-70, -70), (20, 15, -25, -25), (-160, -10, 70, 40), (-80, -80, 30, 40))),
        (29, fall(90, (26, -24), (-10, -16), (66, 72), (-60, -62), (20, 15, -25, -25), (-150, -20, 80, 30), (-70, -90, 40, 50))),
        (32, LIE_SETTLE), (38, LIE)]),
}
