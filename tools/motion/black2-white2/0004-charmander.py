SPRITE = "black2-white2/0004-charmander.spu"
# Charmander: a small upright lizard with a flame on its tail.
#   Attack (Ember): rears back drawing a breath, the tail flame flaring, then throws its head forward with its jaws
#                   drawn wide open and breathes a burst of flame at the foe; the burst breaks into embers.
#   Hit:            its eyes squeeze shut (drawn), the body is knocked back with the arms thrown up.
#   Faint:          its eyes shut, it sways, its knees give and it slumps, head hanging, then it falls forward and
#                   lies limp on the ground, its face to us with the eyes shut, the tail flat along the floor and its
#                   flame burning low.
# The slumping and lying poses are whole-body drawings (POSES), drawn by tools/pose.py from the sprite itself with the
# tail drawn without its flame, and snapped to its pixels and colors. The flame goes on flickering on its own part,
# moved to the drawn tail's tip in each pose. The moves into the slump use the art's own parts.
PIVOT = dict(front=(4, -2), back=(1, -1))
GROUPS = {
    # everything above the feet (the thighs too, so a lean does not slide the body over them): slides and squashes
    # as one, about the feet
    "upper": dict(front=["karada", "atama", "te1", "te2", "o", "hi", "asi1", "asi3"],
                  back=["body01", "head01", "r-arm01", "l-arm01", "tail01", "ef01", "r-leg01", "l-leg01"],
                  pivot=dict(front=(5, -3), back=(2, -2))),
    "head": dict(front=["atama"], back=["head01"], pivot=dict(front=(3, -25), back=(7, -25)), parent="upper"),
    # the burst of flame leaves the mouth: it moves with the head
    "breath": dict(front=["fx-fire"], back=["fx-fire"], pivot=dict(front=(-5, -24), back=(17, -25)), parent="head"),
    # the arm on the foe's side, and the other one
    "arm-near": dict(front=["te2"], back=["r-arm01"], pivot=dict(front=(1, -23), back=(8, -21)), parent="upper"),
    "arm-far": dict(front=["te1"], back=["l-arm01"], pivot=dict(front=(8, -24), back=(9, -21)), parent="upper"),
    "tail": dict(front=["o", "hi"], back=["tail01", "ef01"], pivot=dict(front=(13, -8), back=(-2, -8)), parent="upper"),
    # the flame stays upright at the tail's tip whatever the tail does
    "flame": dict(front=["hi"], back=["ef01"], pivot=dict(front=(24, -18), back=(-18, -22)), parent="tail"),
}
PARTS = {
    "fx-fire": dict(name="Ember", z=dict(front=1, back=1), at=dict(front=(-5, -24), back=(17, -25))),
}
# the drawn whole-body poses; the tail flame (its own part, kept) is moved to the drawn tail's tip: FLAME_AT
POSES = {
    "slump": dict(front="poses/0004-charmander/slump-front.png", back="poses/0004-charmander/slump-back.png",
                  keep=dict(front=["hi"], back=["ef01"])),
    "down": dict(front="poses/0004-charmander/down-front.png", back="poses/0004-charmander/down-back.png",
                 at=dict(front=(-6, 0), back=(4, 0)), keep=dict(front=["hi"], back=["ef01"])),
}
# where the flame's base goes in each pose: screen pixels from where it is at rest
FLAME_AT = {"slump": dict(front=(1, 8), back=(-1, 14)), "down": dict(front=(6, 8), back=(-6, 13))}


def pic(text, x, y):
    """A picture written one character per pixel: '.' empty, 1-9, and a-f for colors 10-15."""
    rows = [" ".join("." if c == "." else str(int(c, 16)) for c in line.strip()) for line in text.strip().split("\n")]
    return dict(rows=rows, x=x, y=y)


DRAWINGS = {
    "atama-ember": dict(front=pic("""
    ......88999.....
    ....887777799...
    ...86777777771..
    ..866677777771..
    ..8666777777771.
    .87767777787771.
    .877777778777781
    .787777778777881
    .787777777777881
    .777777777777881
    .777777777778881
    9777777777778881
    9666777777788881
    9667787777889881
    .97777777899881.
    .11777799138881.
    .13999999188881.
    .1999999188881..
    .19ff9991888881.
    .1ffff91788881..
    ..13111778881...
    ...177778881....
    ....1111181.....
    """, -11, -15)),
    "head01-ember": dict(back=pic("""
    ......88888........
    ....987777788......
    ...98777777778.....
    ..9877777777778....
    ..9877777777778....
    .988877777788879...
    .988888888888819...
    .988888888888939...
    98888888888889a9...
    18888888888889c79..
    18888888888888179..
    188888888888888779.
    188888888888888871.
    .98888888888988889.
    .188888888881131119
    .18888888888899ff1.
    .188888888888f9ff1.
    ....8888888883ff1..
    ......88889888111..
    ...........9111....
    """, -6, -15)),
    "atama-eyes-squeeze": dict(front=pic("""
    .87777777877778
    .78777777877918
    .18777777779188
    .71777777711888
    .17777777779188
    977777777777918
    966677777778888
    966778777788988
    """, -11, -9)),
    "head01-eyes-squeeze": dict(back=pic("""
    88878
    88878
    88819
    88189
    88811
    88887
    88888
    """, 5, -10)),
    "fx-ember-1": dict(front=pic("""
    ..ff.
    .feef
    fedde
    .feef
    ..ff.
    """, -5, -2), back=pic("""
    .ff..
    feef.
    eddef
    feef.
    .ff..
    """, 1, -2)),
    "fx-ember-2": dict(front=pic("""
    ...f..........
    .f.ff..f......
    .ffeffeff.....
    feeeeeeefff...
    feddddeeeeff..
    fedddddddeeeff
    feddddddeeff..
    .feeddeeef....
    ..ffeefff.....
    ...ff.........
    """, -13, -5), back=pic("""
    ..........f...
    ......f..ff.f.
    .....ffeffeff.
    ...fffeeeeeeef
    ..ffeeeeddddef
    ffeeedddddddef
    ..ffeeddddddef
    ....feeeddeef.
    .....fffeeff..
    .........ff...
    """, 0, -5)),
    "fx-ember-3": dict(front=pic("""
    ..f...........
    ..ff.f..f.....
    .ffefeffef....
    .feeeeeeeff...
    feeddddeeeff..
    fedddddddeeeff
    feddddddeef...
    feeedddeff....
    .ffeeeff......
    ..f..ff.......
    """, -13, -5), back=pic("""
    ...........f..
    .....f..f.ff..
    ....feffefeff.
    ...ffeeeeeeef.
    ..ffeeeddddeef
    ffeeedddddddef
    ...feeddddddef
    ....ffedddeeef
    ......ffeeeff.
    .......ff..f..
    """, 0, -5)),
    "fx-ember-4": dict(front=pic("""
    ..f..........
    .fef....f....
    fedef..fef...
    fddef...f..f.
    .fef......fef
    ..f...f....f.
    .....fef.....
    ......f......
    """, -14, -4), back=pic("""
    ..........f..
    ....f....fef.
    ...fef..fedef
    .f..f...feddf
    fef......fef.
    .f....f...f..
    .....fef.....
    ......f......
    """, 2, -4)),
    # the tail flame burning low once it has fainted: small, its base where the flame's base is at rest (the flame
    # group moves it to the drawn tail's tip)
    "hi-low": dict(front=pic("""
    ..f..
    ..ff.
    .fdf.
    ffdef
    fedef
    .fef.
    """, -1, 5)),
    "ef01-low": dict(back=pic("""
    ..f..
    .ff..
    .fdf.
    fedff
    fedef
    .fef.
    """, -4, 9)),
    "hi-low-2": dict(front=pic("""
    .f...
    .ff..
    .fdf.
    fedff
    fedef
    .fef.
    """, -1, 5)),
    "ef01-low-2": dict(back=pic("""
    ...f.
    ..ff.
    .fdf.
    ffdef
    fedef
    .fef.
    """, -4, 9)),
    "hi-low-3": dict(front=pic("""
    ..f..
    .fef.
    fedef
    feddf
    .fef.
    """, -1, 6)),
    "ef01-low-3": dict(back=pic("""
    ..f..
    .fef.
    fedef
    fddef
    .fef.
    """, -4, 10)),
}

def each(part_f, part_b, states):
    """A swap for one part per view: {state: (front drawing, back drawing)}."""
    return dict(front=(part_f, {k: v[0] for k, v in states.items()}), back=(part_b, {k: v[1] for k, v in states.items()}))

SWAPS = {
    "eyes": each("atama-overlay", "head01-overlay", {"open": ("atama-eyes-open", "head01-eyes-open"),
                                                    "closed": ("atama-eyes-closed", "head01-eyes-closed"),
                                                    "squeeze": ("atama-eyes-squeeze", "head01-eyes-squeeze")}),
    "jaw": each("atama", "head01", {"shut": ("atama", "head01"), "open": ("atama-ember", "head01-ember")}),
    "ember": each("fx-fire", "fx-fire", {"off": (None, None), **{str(i): (f"fx-ember-{i}", f"fx-ember-{i}") for i in range(1, 5)}}),
    # the tail flame: its own flicker (the Idle's drawings, a new one every 6 ticks), and burning low once fainted
    "fire": each("hi", "ef01", {"1": ("hi", "ef01"), "2": ("hi-2", "ef01-2"), "3": ("hi-3", "ef01-3"), "4": ("hi-4", "ef01-4"),
                                "low1": ("hi-low", "ef01-low"), "low2": ("hi-low-2", "ef01-low-2"), "low3": ("hi-low-3", "ef01-low-3")}),
}

LOW = ["hi-low", "hi-low-2", "hi-low-3", "ef01-low", "ef01-low-2", "ef01-low-3"]
LIGHTING = dict(
    MATERIALS=[dict(name="ember", shades=[], finish=0, body=0)],
    # the open mouth: its tongue, and the dark inside of the jaws (a rect in the picture's own pixels)
    RULES=[dict(drawings=["atama-ember"], colors={15: "mouth"}),
           dict(drawings=["atama-ember"], rect=[2, 16, 7, 4], colors={9: "mouth"}),
           dict(drawings=["head01-ember"], colors={15: "mouth"}),
           dict(drawings=["head01-ember"], rect=[13, 15, 2, 2], colors={9: "mouth"}),
           dict(drawings=["fx-ember-*"], colors={13: "ember", 14: "ember", 15: "ember"})],
    GLOW=[dict(material="ember", colors=[13], glow=245, intent="the burst of flame: its yellow core is the brightest"),
          dict(material="ember", colors=[14], glow=215, intent="the burst's orange body"),
          dict(material="ember", colors=[15], glow=180, intent="the burst's red tongues"),
          dict(material="tail flame", drawings=LOW, colors=[13], glow=170, intent="the fainted flame burns low"),
          dict(material="tail flame", drawings=LOW, colors=[14], glow=140, intent="the fainted flame burns low"),
          dict(material="tail flame", drawings=LOW, colors=[15], glow=110, intent="the fainted flame burns low")],
)

REST = {}
SQUEEZE = {"eyes": "squeeze"}
SHUT = {"eyes": "closed"}
IDLE_FIRE = ["1", "2", "3", "4", "1", "2", "3", "4", "3"]       # the Idle's own flicker, one drawing every 6 ticks
LOW_FIRE = ["low1", "low2", "low1", "low3", "low2", "low3"]       # burning low: smaller, a little slower


def arms(near, far=None):
    """Negative lifts an arm, positive drops it. The far arm points the other way in the front view."""
    far = near if far is None else far
    return {"arm-near": dict(turn=near), "arm-far": dict(front=dict(turn=-far), back=dict(turn=far))}


def tail(a, flare=1.0):
    """Positive lifts the tail; the flame is turned back so it stays upright (and flares up when `flare` > 1)."""
    return {"tail": dict(turn=a), "flame": dict(turn=-a, sx=flare, sy=flare)}


def alive(poses, length, low_from=None):
    """The held poses with the tail flame's flicker written in: every 6 ticks the next drawing of the Idle's
    flicker, and from `low_from` on the small low flame, every 8 ticks."""
    keys = [(t, IDLE_FIRE[(t // 6) % len(IDLE_FIRE)]) for t in range(0, low_from or length, 6)]
    if low_from is not None:
        keys += [(t, LOW_FIRE[i % len(LOW_FIRE)]) for i, t in enumerate(range(low_from, length, 8))]
    ticks = sorted({t for t, _ in poses} | {t for t, _ in keys})
    out = []
    for t in ticks:
        pose = [p for k, p in poses if k <= t][-1]
        fire = [f for k, f in keys if k <= t][-1]
        out.append((t, {**pose, "fire": fire}))
    return out


def body(name, f=0, d=0, sx=1.0, sy=1.0, back_share=0.6):
    """A drawn whole-body pose, moved along the line to the foe (the back view travels less, to stay in its frame)
    and squashed about the feet; the kept tail flame sits on the drawn tail's tip (FLAME_AT)."""
    (fx, fy), (bx, by) = FLAME_AT[name]["front"], FLAME_AT[name]["back"]
    return {"body": name, "all": dict(front=dict(f=f, d=d, sx=sx, sy=sy), back=dict(f=round(f * back_share), d=d, sx=sx, sy=sy)),
            "flame": dict(front=dict(x=fx, y=fy), back=dict(x=bx, y=by))}


def sag(sway, sy, head, droop, tail_a):
    """Swaying on giving knees (the art's own parts, slid and squashed, never turned): the body over the planted feet
    slides `sway` pixels toward the foe (negative: away) and sinks (squashed about the feet, the face kept unsquashed),
    the head lags and droops by `head` (f, d), the arms hang `droop` degrees, the tail sags; eyes shut."""
    return {"upper": dict(f=sway, sy=sy), "head": dict(f=head[0], d=head[1], sy=round(1 / sy, 3)), **arms(droop), **tail(tail_a), **SHUT}


MOVES = {
    "Attack": dict(length=54, what="Ember: rears back drawing a breath, throws its head forward jaws wide and breathes a burst of flame", poses=alive([
        (0, REST),
        (4, {"upper": dict(f=-1, sy=0.97), "head": dict(f=-1, d=-1), **arms(-18), **tail(6, 1.1)}),
        (9, {"all": dict(f=-1), "upper": dict(f=-2, sy=0.94), "head": dict(f=-2, d=-2), **arms(-34, -28), **tail(14, 1.2)}),
        (17, {"all": dict(f=2), "upper": dict(f=2), "head": dict(f=3, d=1), "jaw": "open", "ember": "1", **arms(26, 14), **tail(-8, 1.1)}),
        (20, {"all": dict(f=2), "upper": dict(f=2), "head": dict(f=3, d=1), "jaw": "open", "ember": "2", **arms(30, 18), **tail(-10)}),
        (25, {"all": dict(f=2), "upper": dict(f=2), "head": dict(f=2, d=1), "jaw": "open", "ember": "3", **arms(30, 18), **tail(-10)}),
        (29, {"all": dict(f=2), "upper": dict(f=1, sy=1.0), "head": dict(f=2, d=1), "jaw": "open", "ember": "4", **arms(22, 12), **tail(-8)}),
        (33, {"all": dict(f=1), "upper": dict(f=1), "head": dict(f=1), **arms(10, 5), **tail(-3)}),
        (39, {"upper": dict(sy=0.97), **tail(3)}),
        (45, REST)], 54)),
    "Hit": dict(length=32, what="struck: eyes squeezed shut, knocked back with the arms thrown up", poses=alive([
        (0, REST),
        (2, {"all": dict(f=-4), "upper": dict(f=-2, sy=0.95), "head": dict(f=-2, d=-1), **arms(-35), **tail(18), **SQUEEZE}),
        (4, {"all": dict(f=-6), "upper": dict(f=-2, sy=0.94), "head": dict(f=-3, d=-1), **arms(-40), **tail(24), **SQUEEZE}),
        (6, {"all": dict(f=-7), "upper": dict(f=-2, sy=0.93), "head": dict(f=-3, d=-1), **arms(-42), **tail(26), **SQUEEZE}),
        (10, {"all": dict(f=-5), "upper": dict(f=-1, sy=0.96), "head": dict(f=-1), **arms(-25), **tail(14), **SQUEEZE}),
        (14, {"all": dict(f=-6), "upper": dict(f=-2, sy=0.94), "head": dict(f=-2, d=-1), **arms(-32), **tail(18), **SQUEEZE}),
        (19, {"all": dict(f=-3), "upper": dict(f=-1), "head": dict(f=-1), **arms(-15), **tail(8), **SHUT}),
        (24, {"all": dict(f=-1), "upper": dict(sy=0.97), **arms(-5), **tail(3)}),
        (28, REST)], 32)),
    "Faint": dict(length=84, what="its eyes shut, it sways, its knees give and it slumps, then it falls forward and lies limp, the tail flame burning low", poses=alive([
        (0, REST),
        (4, {"head": dict(d=1), **arms(8), **tail(-3), **SHUT}),
        (10, sag(-2, 1.0, (-1, 1), 16, -6)),
        (16, sag(2, 0.96, (1, 1), 24, -10)),
        (22, sag(-1, 0.92, (0, 1), 30, -14)),
        # the drawn slump starts no taller than the sagging art, and sinks on
        (27, body("slump", sx=1.02, sy=0.95)),
        (33, body("slump", f=1, d=1, sx=1.05, sy=0.9)),
        (37, body("down", f=2, sx=1.04, sy=0.84)),
        (40, body("down", f=2, d=-1)),
        (43, body("down", f=2, sx=1.03, sy=0.95)),
        (46, body("down", f=2)),
    ], 84, low_from=37)),
}
