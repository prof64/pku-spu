SPRITE = "black2-white2/0009-blastoise.spu"
# Blastoise: a huge, heavy tortoise with two cannons on its shell.
#   Attack (Skull Bash): it pulls its head in and crouches, then charges the foe head first, its whole body leaning
#                        into the blow, and steps back.
#   Special (Hydro Pump): it plants its feet and braces, its cannons swinging round to aim at the foe and pushing out
#                         of the shell; it roars as they fire, straining and shaking against the recoil, then settles.
#                         The game draws the water.
#   Hit:     rocks back on its heels, its head thrown back, eye squeezed shut, mouth open in pain.
#   Faint:   its eyes shut, it sways, its knees give and it slumps, head hanging, then topples forward and crashes onto
#            its belly, knocked out: sprawled under its shell, mouth hanging open, tongue lolling.
#   Sleep:   lying low on its belly the way a tortoise sleeps, its head drawn back into its shell and its chin on its
#            folded arms, eyes shut, breathing slowly.
# The charge, the slump, the knocked-out and the sleeping poses are whole-body drawings (POSES) made by tools/pose.py
# from the sprite itself and snapped to its pixels and colors. The aimed cannon and the squeezed eye are edits of the
# sprite at rest (pose.py edit), cut down to those parts' own drawings (DRAWINGS), so the Special and the Hit keep the
# art's own parts, its own roar (the Idle's open jaw) and its likeness pixel for pixel.
GROUPS = {
    "upper": dict(front=["taihou1", "atama", "ago", "ude1", "karada", "o", "taihou2", "ude2"],
                  back=["r-parts01", "body01", "tail01", "l-parts01", "r-arm", "head01", "jaw01", "head02", "body02"],
                  pivot=dict(front=(8, -14), back=(0, -8))),
    "legs": dict(front=["asi1", "asi2"], back=["r-leg01", "l-leg01"], pivot=dict(front=(8, -6), back=(0, -3))),
    "head": dict(front=["atama", "ago"], back=["head01", "jaw01", "head02"], pivot=dict(front=(0, -42), back=(8, -42)), parent="upper"),
    # the jaw hinges where the Idle's own roar turns it
    "jaw": dict(front=["ago"], back=["jaw01"], pivot=dict(front=(-5, -52), back=(7, -45)), parent="head"),
    # its left cannon (near in front, far behind) and its right one
    "cannon-l": dict(front=["taihou1"], back=["l-parts01"], pivot=dict(front=(28, -44), back=(-16, -44)), parent="upper"),
    "cannon-r": dict(front=["taihou2"], back=["r-parts01"], pivot=dict(front=(-13, -52), back=(15, -34)), parent="upper"),
    # the arm held out at the foe, and the near one (hidden in the back view)
    "arm": dict(front=["ude2"], back=["r-arm"], pivot=dict(front=(-7, -42), back=(17, -33)), parent="upper"),
    "arm-near": dict(front=["ude1"], back=[], pivot=dict(front=(15, -40), back=(0, 0)), parent="upper"),
    "tail": dict(front=["o"], back=["tail01"], pivot=dict(front=(22, -20), back=(-5, -9)), parent="upper"),
}

P = "poses/0009-blastoise/"
POSES = {
    # Skull Bash: leaning steeply into the charge, head lowered and leading, a long stride
    "ram": dict(front=P + "ram-front.png", back=P + "ram-back.png",
                looks={"eyes-closed": dict(front=P + "ram-front-eyes-closed.png", back=P + "ram-back-eyes-closed.png")}),
    # fainting: sagging on giving knees, head hanging, arms dangling, eyes shut
    "slump": dict(front=P + "slump-front.png", back=P + "slump-back.png"),
    # knocked out flat on its belly under its shell, eyes shut tight, mouth open, tongue lolling, limbs splayed
    "down": dict(front=P + "down-front.png", back=P + "down-back.png", at=dict(front=(-4, 0), back=(4, 0))),
    # asleep on its belly, head drawn into its shell, chin on its folded arms
    "sleep": dict(front=P + "sleep-front.png", back=P + "sleep-back.png"),
}

DRAWINGS = {
    # the cannon behind its head swung down to point level at the foe: poses/0009-blastoise/aim-front-edit.png (pose.py
    # edit of the sprite at rest, which changed nothing else) cut down to the cannon, the pixels the head hides at rest
    # filled with its barrel
    "taihou2-aim": dict(front=dict(x=-17, y=-10, rows=[
        ". . . . . . . . . . . . . . .",
        ". . . . . . . . . . . . . . .",
        ". . . 5 5 5 5 . . . . . . . .",
        ". . 5 3 3 4 3 5 5 5 . . . . .",
        ". 5 4 1 5 3 3 3 3 4 5 5 1 . .",
        "5 4 5 1 1 3 3 3 3 4 3 4 1 . .",
        "5 4 1 1 1 3 3 3 3 3 3 4 4 4 .",
        "1 4 1 1 1 3 4 3 3 3 3 4 4 4 .",
        "1 4 5 1 3 4 4 4 3 3 4 4 4 4 .",
        ". 1 4 4 4 4 4 4 4 4 4 4 1 . .",
        ". . 1 1 5 4 4 4 4 4 4 5 1 . .",
        ". . . . . 1 1 5 4 4 5 1 . . .",
        ". . . . . . . . 1 1 . . . . .",
    ])),
    # its eye squeezed shut in pain, the brow pulled down into creases: the pixels poses/0009-blastoise/ouch-front-edit.png
    # (pose.py edit of the sprite at rest) changed around the eye
    "atama-eyes-squeezed": dict(front=dict(copy=("atama-eyes-open", "front"), pixels=[
        [-3, -8, 7], [-2, -8, 7], [-17, -7, 8], [-16, -7, 6], [-10, -7, 8], [-4, -7, 8], [-2, -7, 8], [-17, -6, 8],
        [-16, -6, 6], [-15, -6, 6], [-14, -6, 8], [-11, -6, 9], [-10, -6, 7], [-4, -6, 1], [-3, -6, 8], [-2, -6, 7],
        [-16, -5, 9], [-15, -5, 7], [-14, -5, 9], [-11, -5, 9], [-10, -5, 7], [-7, -5, 8], [-6, -5, 1], [-5, -5, 9],
        [-4, -5, 7], [-3, -5, 7], [-2, -5, 7], [-1, -5, 7], [-16, -4, 1], [-14, -4, 9], [-11, -4, 7], [-8, -4, 9],
        [-7, -4, 1], [-5, -4, 1], [-4, -4, 1], [-3, -4, 9], [-2, -4, 8], [-16, -3, 9], [-8, -3, 1], [-7, -3, 9],
        [-6, -3, 8], [-5, -3, 7], [-4, -3, 7], [-3, -3, 7], [-16, -2, 8], [-15, -2, 7], [-14, -2, 7], [-13, -2, 7],
        [-9, -2, 8], [-8, -2, 8], [-7, -2, 8], [-6, -2, 8], [-5, -2, 8]])),
}

SWAPS = {"eyes": dict(front=("atama-overlay", {"open": "atama-eyes-open", "closed": "atama-eyes-closed", "squeezed": "atama-eyes-squeezed"}),
                      back=("head01-overlay", {"open": "head01-eyes-open", "closed": "head01-eyes-closed", "squeezed": "head01-eyes-closed"})),
         "aim": dict(front=("taihou2", {"rest": "taihou2", "aimed": "taihou2-aim"}))}

def to(name, colors): return {c: name for c in colors}
GRAY = [5, 4, 3, 2]
INNER = "seams and wrinkles"
SHELL, CANNON, CLAW = to("shell", [15, 14, 13]), to("cannons", GRAY), to("claws and teeth", GRAY)
EYE = to("eye (line art)", [3, 2, 14, 15])
SEAMS = {1: ([15, 14, 13], INNER)}
# Where each drawn pose has its shell, its cannons, its claws and an open eye (rects in the PNG's own pixels, from
# pose.py numbers). The shell's brown is the shell there, its black seams lines on the one dome (as the lighting file
# has them); everything else keeps the lighting file's colors: blue hide, the cream belly plate with its brown lines,
# the gray rim, the red mouth.
REGIONS = {
    ("ram", "front"): dict(shell=[[15, 4, 40, 17], [40, 21, 15, 5], [45, 31, 10, 8]], cannons=[[0, 0, 17, 11], [40, 3, 16, 18]],
                           claws=[[49, 25, 8, 6], [44, 53, 18, 9], [8, 49, 19, 8], [0, 29, 8, 9]], eye=[[13, 18, 7, 6]]),
    ("ram", "back"): dict(shell=[[8, 7, 38, 27], [8, 34, 34, 12]], cannons=[[22, 0, 11, 9], [35, 15, 18, 12]],
                          claws=[[56, 32, 6, 9], [14, 53, 40, 8]], eye=[[51, 12, 7, 6]]),
    ("slump", "front"): dict(shell=[[30, 3, 28, 13], [47, 22, 11, 17]], cannons=[[0, 0, 11, 12], [46, 10, 17, 15]],
                             claws=[[0, 35, 9, 8], [23, 33, 13, 10], [8, 48, 23, 8], [39, 53, 19, 9]]),
    ("slump", "back"): dict(shell=[[1, 3, 41, 33], [1, 36, 40, 12]], cannons=[[4, 1, 11, 9], [37, 12, 21, 12]],
                            claws=[[54, 40, 6, 7], [30, 51, 22, 6]]),
    ("down", "front"): dict(shell=[[15, 0, 50, 31]], cannons=[[0, 0, 18, 14], [38, 9, 14, 15]],
                            claws=[[0, 31, 10, 10], [33, 40, 11, 9], [57, 32, 11, 11]]),
    ("down", "back"): dict(shell=[[9, 3, 40, 36]], cannons=[[8, 0, 11, 10], [40, 12, 18, 10]],
                           claws=[[0, 32, 10, 11], [28, 38, 10, 12], [56, 39, 8, 7]]),
    ("sleep", "front"): dict(shell=[[12, 0, 50, 31]], cannons=[[0, 2, 18, 13], [39, 6, 18, 14]],
                             claws=[[10, 39, 14, 7], [57, 36, 9, 8]]),
    ("sleep", "back"): dict(shell=[[2, 4, 49, 35], [2, 39, 39, 9]], cannons=[[13, 0, 11, 8], [40, 6, 20, 16]],
                            claws=[[48, 48, 10, 6]]),
}
def region_rules():
    out = []
    for (pose, view), r in REGIONS.items():
        d = [f"pose-{pose}*"]
        out += [dict(view=view, drawings=d, rect=b, colors=SHELL, interior=SEAMS) for b in r.get("shell", [])]
        out += [dict(view=view, drawings=d, rect=b, colors=CANNON) for b in r.get("cannons", [])]
        out += [dict(view=view, drawings=d, rect=b, colors=CLAW) for b in r.get("claws", [])]
        out += [dict(view=view, drawings=d, rect=b, colors=EYE) for b in r.get("eye", [])]
    return out
LIGHTING = dict(RULES=[
    *region_rules(),
    dict(drawings=["taihou2-aim"], colors=CANNON),
])

REST = {}
SHUT = {"eyes": "closed"}
OUCH = {"eyes": "squeezed"}
def guns(f): return {"cannon-l": dict(f=f), "cannon-r": dict(f=f)}
def roar(a):
    """The jaw dropped open as in the Idle's own roar (a = how far, 1 is the Idle's widest)."""
    return {"jaw": dict(front=dict(rot=round(-22 * a, 1)), back=dict(rot=round(15 * a, 1)))}
def body(name, f=0, d=0, sx=1.0, sy=1.0, x=0, back_share=0.6):
    """A drawn whole-body pose, moved along the line to the foe (the back view travels less, to stay in its frame)
    and squashed about the feet; x shakes it sideways on screen."""
    return {"body": name, "all": dict(front=dict(f=f, d=d, sx=sx, sy=sy, x=x), back=dict(f=round(f * back_share), d=d, sx=sx, sy=sy, x=x))}
# head drawn back toward the shell, body sunk on bent legs
TUCK = {"all": dict(f=-3), "upper": dict(d=3, sy=0.95), "legs": dict(sy=0.85), "head": dict(f=-4, d=2), "arm": dict(turn=-25), "arm-near": dict(turn=-12), "cannon-l": dict(f=-1), "cannon-r": dict(f=-3)}
TUCK2 = {"all": dict(f=-4), "upper": dict(d=4, sy=0.93), "legs": dict(sy=0.8), "head": dict(f=-5, d=3), "arm": dict(turn=-30), "arm-near": dict(turn=-15), "cannon-l": dict(f=-1), "cannon-r": dict(f=-3)}
# Special, from the art's own parts: feet planted, the body sunk `sink` pixels on bent legs and shoved `back` pixels
# away from the foe; the cannons swung `aim` of the way round to the foe (front: the far one turned toward it, then
# swapped for its drawing pointing straight at it, the near one dipped; back: the near one raised toward the foe and
# pushed out at it, the far one turned forward), kicking back `kick` pixels as they fire; the jaw open `jaw` of the
# Idle's widest roar; `shake` one pixel sideways.
def hydro(sink, back=0, aim=1.0, shake=0, jaw=0, kick=0, arm=14):
    p = {"all": dict(front=dict(f=-back, x=shake), back=dict(f=-round(back * 0.6), x=shake)),
         # (the back view sinks no further than its shell's rim reaching the ground)
         "upper": dict(front=dict(d=sink, sy=round(1 - sink / 100, 3)), back=dict(d=min(sink, 4), sy=round(1 - min(sink, 4) / 100, 3))),
         "legs": dict(front=dict(sy=round(1 - sink * 0.045, 3)), back=dict(sy=round(1 - min(sink, 4) * 0.045, 3))),
         "arm": dict(turn=arm), "arm-near": dict(turn=round(arm * 0.6)),
         "cannon-l": dict(front=dict(rot=round(12 * aim), f=-kick), back=dict(rot=round(25 * aim), f=-kick)),
         # the cannon aimed straight at the foe also pushes out of the shell toward it
         "cannon-r": dict(front=dict(rot=0 if aim >= 1 else round(-20 * aim), f=round(2 * aim) - kick),
                          back=dict(rot=-round(8 * aim), f=round(2 * aim) - kick))}
    if aim >= 1: p["aim"] = "aimed"
    if jaw: p.update(roar(jaw))
    return p

MOVES = {
    "Attack": dict(length=50, what="Skull Bash: pulls its head in and crouches, charges the foe head first, steps back", poses=[
        (0, REST),
        (3, {"all": dict(f=-1), "upper": dict(d=1), "legs": dict(sy=0.94), "head": dict(f=-2, d=1), "arm": dict(turn=-10)}),
        (7, TUCK),
        (11, TUCK2),
        (14, body("ram", f=3, sx=1.03, sy=0.97)),
        (17, body("ram", f=10)),
        (20, body("ram", f=16, sx=1.04, sy=0.96)),
        (23, body("ram", f=17)),
        (27, body("ram", f=14)),
        (31, body("ram", f=9, d=-1)),
        (35, body("ram", f=4)),
        (38, {"all": dict(f=2), "upper": dict(d=2, sy=0.97), "legs": dict(sy=0.9), "head": dict(f=-1, d=1), "arm": dict(turn=-8)}),
        (42, {"upper": dict(d=1), "legs": dict(sy=0.96), "arm": dict(turn=-3)}),
        (46, REST)]),
    "Special": dict(length=50, what="Hydro Pump: braces, the cannons swing round to aim at the foe, it roars as they fire, straining against the recoil, then settles", poses=[
        (0, REST),
        (3, hydro(2, aim=0.5, arm=7)),
        (6, hydro(4, back=1)),
        (9, hydro(5, back=1, shake=1)),
        (12, hydro(5, back=1)),
        (15, hydro(5, back=2, jaw=0.7, kick=1)),
        (17, hydro(6, back=3, jaw=1, shake=1)),
        (19, hydro(6, back=3, jaw=1, kick=1)),
        (21, hydro(6, back=3, jaw=1, shake=1)),
        (23, hydro(6, back=3, jaw=1, kick=1)),
        (25, hydro(6, back=3, jaw=1, shake=1)),
        (27, hydro(6, back=3, jaw=1, kick=1)),
        (29, hydro(6, back=3, jaw=0.8, shake=1)),
        (31, hydro(5, back=3, jaw=0.4)),
        (34, hydro(4, back=2)),
        (38, hydro(3, back=1, aim=0.5, arm=7)),
        (42, {"upper": dict(d=1), "legs": dict(sy=0.96)}),
        (46, REST)]),
    "Hit": dict(length=32, what="rocks back on its heels, head thrown back, eye squeezed shut, mouth open in pain", poses=[
        (0, REST),
        (2, {"all": dict(f=-4, d=-1), "head": dict(f=-3, d=-1), **OUCH, **roar(0.6), "arm": dict(turn=-30), "arm-near": dict(turn=-15), "cannon-r": dict(f=-2), "tail": dict(turn=12)}),
        (5, {"all": dict(f=-7), "upper": dict(d=2, sy=0.95), "legs": dict(sy=0.88), "head": dict(f=-5), **OUCH, **roar(0.9), "arm": dict(turn=-50), "arm-near": dict(turn=-25), "cannon-r": dict(f=-3), "tail": dict(turn=20)}),
        (10, {"all": dict(f=-6), "upper": dict(d=1, sy=0.97), "legs": dict(sy=0.93), "head": dict(f=-3), **OUCH, **roar(0.5), "arm": dict(turn=-35), "arm-near": dict(turn=-15), "cannon-r": dict(f=-2), "tail": dict(turn=10)}),
        (14, {"all": dict(f=-7), "upper": dict(d=2, sy=0.96), "legs": dict(sy=0.9), "head": dict(f=-4), **OUCH, **roar(0.7), "arm": dict(turn=-42), "arm-near": dict(turn=-20), "cannon-r": dict(f=-3), "tail": dict(turn=14)}),
        (20, {"all": dict(f=-3), "head": dict(f=-1), **SHUT, "arm": dict(turn=-15)}),
        (26, REST)]),
    "Faint": dict(length=64, what="its eyes shut, it sways, its knees give and it slumps, then it crashes forward onto its belly, knocked out", poses=[
        (0, REST),
        (5, {"upper": dict(d=1), "legs": dict(sy=0.97), "head": dict(f=-1, d=1), **SHUT, "arm": dict(turn=12), "tail": dict(turn=-4)}),
        (10, {"all": dict(f=-2), "upper": dict(d=2, sy=0.98), "legs": dict(sy=0.92), "head": dict(f=-2, d=1), **SHUT, "arm": dict(turn=26), "arm-near": dict(turn=8), "tail": dict(turn=6)}),
        (15, {"all": dict(f=1), "upper": dict(d=3, sy=0.96), "legs": dict(sy=0.86), "head": dict(d=2), **SHUT, "arm": dict(turn=38), "arm-near": dict(turn=14), **guns(1), "tail": dict(turn=-6)}),
        (20, {"all": dict(f=2), "upper": dict(d=4, sy=0.95), "legs": dict(sy=0.8), "head": dict(d=3), **SHUT, "arm": dict(turn=50), "arm-near": dict(turn=20), **guns(2), "tail": dict(turn=-10)}),
        # the drawn slump starts no taller than the sagging art, and sinks on
        (25, body("slump", f=2, sx=1.02, sy=0.9)),
        (31, body("slump", f=3, d=1, sx=1.04, sy=0.85)),
        # it topples forward over its front foot (the slump tipped over in one piece, lifted so that foot stays on the
        # ground), and lands
        (34, {"body": "slump", "all": dict(front=dict(f=4, turn=18, sx=1.04, sy=0.85), back=dict(f=2, turn=18, d=-7, sx=1.04, sy=0.85))}),
        (36, body("down", f=4, sx=1.04, sy=0.84)),
        (39, body("down", f=4, d=-1)),
        (42, body("down", f=4, sx=1.02, sy=0.95)),
        (45, body("down", f=4))]),
    # breathing: the shell sinks a pixel and rises again, in held steps
    "Sleep": dict(length=96, loop=True, what="asleep on its belly, head drawn into its shell, chin on its folded arms, breathing slowly", poses=[
        (0, body("sleep")),
        (18, body("sleep", sy=0.99)),
        (32, body("sleep", sx=1.01, sy=0.98)),
        (50, body("sleep", sx=1.01, sy=0.97)),
        (64, body("sleep", sx=1.01, sy=0.98)),
        (78, body("sleep", sy=0.99))]),
}


def grounded(pose):
    """In the back view the tail lies on the ground: when the body sinks on bending legs, the tail stays where it is
    (its sinking undone) instead of going through the floor."""
    up = pose.get("upper")
    if not up: return pose
    d = up.get("back", up).get("d", 0) if isinstance(up, dict) else 0
    if not d: return pose
    tail = dict(pose.get("tail", {}))
    if "front" in tail or "back" in tail:
        front, back = dict(tail.get("front", {})), dict(tail.get("back", {}))
    else:
        front, back = dict(tail), dict(tail)
    back["d"] = back.get("d", 0) - d
    return {**pose, "tail": dict(front=front, back=back)}


for _move in MOVES.values():
    _move["poses"] = [(t, grounded(p)) for t, p in _move["poses"]]
