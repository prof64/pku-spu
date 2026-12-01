SPRITE = "black2-white2/0005-charmeleon.spu"
# Charmeleon: a lean, bad-tempered lizard with long claws and a flame on its tail.
#   Attack (Slash): rears back with a claw cocked high, lunges with its jaw open and rakes the claw down, steps back
#                   (the art's own parts).
#   Special (Flamethrower): it draws in a huge breath, head thrown back and chest swelling, arms up, the tail flame
#                   flaring higher and higher; then it snaps its head forward with its jaws wide open, braced, and holds
#                   it while the fire would pour out, recoiling a little; back to rest. No fire: the game draws that.
#   Hit:            its eyes squeeze shut, its jaw drops, it is knocked back with its head thrown back and claws up.
#   Faint:          its eyes shut, it sways, its knees give and it slumps, head hanging, then it falls and lies limp
#                   on its side, face to us, eyes shut, mouth open, the tail flat on the floor and its flame burning low.
#   Sleep:          lying on its belly, chin on its folded arms, eyes shut, the tail curving up behind it with its flame
#                   burning low; it breathes slowly.
# The breath, the open jaws, the slump, the knocked-out and the sleeping poses are whole-body drawings (POSES) made by
# tools/pose.py from the sprite itself, with the tail drawn without its flame, snapped to its pixels and colors; the
# breath and the open jaws are edits of the sprite at rest, so its legs stay pixel for pixel where the art's are. The
# tail flame goes on flickering on its own part through every move (the Idle's own drawings, a new one every 6 ticks),
# moved onto the drawn tail's tip in each pose (FLAME_AT), flaring as it draws breath and burning low once it is down.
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
    "tail": dict(front=["o", "h001"], back=["tail01", "ef01"], pivot=dict(front=(12, -10), back=(-2, -12)), parent="upper"),
    # the flame stays upright at the tail's tip whatever the tail does (pivot: the tail's tip at rest)
    "flame": dict(front=["h001"], back=["ef01"], pivot=dict(front=(29, -23), back=(-14, -38)), parent="tail"),
}

P = "poses/0005-charmeleon/"
POSES = {
    # Special: drawing in a huge breath, head thrown back, eyes shut, chest out, arms up (an edit of the art at rest)
    "inhale": dict(front=P + "inhale-front.png", back=P + "inhale-back.png", at=dict(front=(-7, 0), back=(0, 0)), keep=dict(front=["h001"], back=["ef01"])),
    # ...then the jaws thrown wide open at the foe, arms flung out, braced (an edit of the art at rest; its eyes are open, so
    # the eyes-closed look has its own version)
    "fire": dict(front=P + "fire-front.png", back=P + "fire-back.png", at=dict(front=(-7, 0), back=(0, 0)), keep=dict(front=["h001"], back=["ef01"]),
                 looks={"eyes-closed": dict(front=P + "fire-front-eyes-closed.png", back=P + "fire-back-eyes-closed.png")}),
    # Faint: knees buckled, slumping, head hanging, eyes shut
    "slump": dict(front=P + "slump-front.png", back=P + "slump-back.png", at=dict(front=(-10, 0), back=(-2, 2)), keep=dict(front=["h001"], back=["ef01"])),
    # ...then knocked out on its side, face to us, eyes shut, mouth open, tail flat
    "down": dict(front=P + "down-front.png", back=P + "down-back.png", at=dict(front=(-8, 0), back=(2, 0)), keep=dict(front=["h001"], back=["ef01"])),
    # Sleep: on its belly, chin on its arms, the tail curving up behind it
    "sleep": dict(front=P + "sleep-front.png", back=P + "sleep-back.png", at=dict(front=(-7, 0), back=(0, 0)), keep=dict(front=["h001"], back=["ef01"])),
}
# where the flame goes in each pose: screen pixels from where it is at rest (the drawn tail's tip)
FLAME_AT = {"inhale": dict(front=(-2, -4), back=(1, 0)), "fire": dict(front=(0, -2), back=(2, -4)),
            "slump": dict(front=(1, 13), back=(-10, 31)), "down": dict(front=(11, 8), back=(-13, 22)),
            "sleep": dict(front=(0, -9), back=(-4, 8))}


def pic(text, x, y):
    """A picture written one character per pixel: '.' empty, 1-9, and a-f for colors 10-15."""
    rows = [" ".join("." if c == "." else str(int(c, 16)) for c in line.strip()) for line in text.strip().split("\n")]
    return dict(rows=rows, x=x, y=y)


DRAWINGS = {
    # the eye squeezed shut against the blow
    "atama-eyes-squeeze": dict(front=pic("""
    55455555
    54457765
    7455aa75
    a5aa5555
    57a55555
    555aa555
    55555aa5
    55555555
    """, -8, -4)),
    "head01-eyes-squeeze": dict(back=pic("""
    55444a..
    66657a..
    667aa5a.
    6666a5a.
    666aa55a
    66a6665a
    666aa6a.
    666667..
    """, 6, -5)),
    # the back flame's flicker: the art's own three back flames (as its Alternate animation cycled them) and ef01 turned
    # over (as the Idle flips it), each with its base where ef01's is
    "ef01-m": dict(back=dict(copy=("ef01", "back"), mirror="horizontal", x=-11, y=-16)),
    "ef01-2b": dict(back=dict(copy=("ef01-2", "back"), x=-11, y=-23, pixels=[[0, -11, 15]])),     # its loose wisp joined on
    "ef01-3b": dict(back=dict(copy=("ef01-3", "back"), x=-11, y=-15)),
    # the front flame's third drawing with its loose wisp joined on (the Idle shows it turned, which joins it)
    "h001-3b": dict(front=dict(copy=("h001-3", "front"), pixels=[[-4, -12, 15]])),
    # the tail flame burning low once it is down or asleep: small, its base on the tail's tip
    "h001-low": dict(front=pic("""
    ...f...
    ...ff..
    ..fef..
    .feef..
    .fedef.
    feddef.
    fedddef
    .feddf.
    ..fff..
    """, -3, -6)),
    "h001-low-2": dict(front=pic("""
    ....f..
    ...ff..
    ..fef..
    ..feff.
    .feeef.
    .fedef.
    feddeef
    fedddf.
    .ffff..
    """, -3, -6)),
    "h001-low-3": dict(front=pic("""
    ..f....
    ..ff.f.
    ..fef..
    .feef..
    .feddf.
    feddef.
    feddef.
    .feef..
    ..ff...
    """, -3, -6)),
    "ef01-low": dict(back=pic("""
    ...f...
    ..ff...
    ..fef..
    ..feef.
    .fedef.
    .feddef
    fedddef
    .fddef.
    ..fff..
    """, -5, -4)),
    "ef01-low-2": dict(back=pic("""
    ..f....
    ..ff...
    ..fef..
    .ffef..
    .feeef.
    .fedef.
    feeddef
    .fdddef
    ..ffff.
    """, -5, -4)),
    "ef01-low-3": dict(back=pic("""
    ....f..
    .f.ff..
    ..fef..
    ..feef.
    .fddef.
    .feddef
    .feddef
    ..feef.
    ...ff..
    """, -5, -4)),
}


def each(part_f, part_b, states):
    """A swap for one part per view: {state: (front drawing, back drawing)}."""
    return dict(front=(part_f, {k: v[0] for k, v in states.items()}), back=(part_b, {k: v[1] for k, v in states.items()}))


SWAPS = {
    "eyes": each("atama-overlay", "head01-overlay", {"open": ("atama-eyes-open", "head01-eyes-open"),
                                                    "closed": ("atama-eyes-closed", "head01-eyes-closed"),
                                                    "squeeze": ("atama-eyes-squeeze", "head01-eyes-squeeze")}),
    # the tail flame: its own flicker (the Idle's drawings), and burning low
    "fire": each("h001", "ef01", {"1": ("h001", "ef01"), "2": ("h001-2", "ef01-2b"), "3": ("h001-3b", "ef01-3b"), "4": ("h001-4", "ef01-m"),
                                  "low1": ("h001-low", "ef01-low"), "low2": ("h001-low-2", "ef01-low-2"), "low3": ("h001-low-3", "ef01-low-3")}),
}

LOW = ["h001-low", "h001-low-2", "h001-low-3", "ef01-low", "ef01-low-2", "ef01-low-3"]
EYE = {3: "eye (line art)", 2: "eye (line art)", 1: "eye (line art)"}
LIGHTING = dict(
    RULES=[
        # the open jaws: the dark inside of the mouth (rects in each picture's own pixels)
        dict(view="front", drawings=["pose-fire*"], rect=[6, 16, 7, 8], colors={7: "mouth"}),
        dict(view="back", drawings=["pose-fire*"], rect=[34, 13, 8, 7], colors={7: "mouth"}),
        dict(view="front", drawings=["pose-down*"], rect=[7, 25, 8, 5], colors={7: "mouth"}),
        # the open eye of the fire pose: its white and gray are the eye, as on the art
        dict(view="front", drawings=["pose-fire"], rect=[7, 9, 8, 4], colors=EYE),
        dict(view="back", drawings=["pose-fire"], rect=[33, 6, 5, 4], colors=EYE),
    ],
    GLOW=[dict(material="tail flame", drawings=LOW, colors=[13], glow=170, intent="the flame burns low"),
          dict(material="tail flame", drawings=LOW, colors=[14], glow=140, intent="the flame burns low"),
          dict(material="tail flame", drawings=LOW, colors=[15], glow=110, intent="the flame burns low")],
)

REST = {}
SHUT = {"eyes": "closed"}
SQUEEZE = {"eyes": "squeeze"}
GAPE = {"jaw": dict(d=2)}
# the Idle's own flicker of the front flame, a drawing every 6 ticks; the back shows its own flames in step with it
IDLE_FIRE = ["1", "2", "3", "4", "3", "4", "3", "4", "2", "4", "2", "3", "2", "4", "2", "4", "2", "3", "2", "4"]
LOW_FIRE = ["low1", "low2", "low1", "low3", "low2", "low3"]       # burning low: smaller, a little slower


def arms(near, claw=0, far=0):
    """near, claw: negative lifts, positive drops. far: positive lifts."""
    return {"arm-near": dict(turn=near), "claw-near": dict(turn=claw), "arm-far": dict(turn=far)}


def tail(a, flare=1.0):
    """Positive lifts the tail; the flame is turned back so it stays upright (and flares up when `flare` > 1)."""
    return {"tail": dict(turn=a), "flame": dict(turn=-a, sx=flare, sy=flare)}


def alive(poses, length, low_from=None, low_every=8):
    """The held poses with the tail flame's flicker written in: every 6 ticks the next drawing of the Idle's flicker,
    and from `low_from` on the small low flame, every `low_every` ticks."""
    keys = [(t, IDLE_FIRE[(t // 6) % len(IDLE_FIRE)]) for t in range(0, low_from if low_from is not None else length, 6)]
    if low_from is not None:
        keys += [(t, LOW_FIRE[i % len(LOW_FIRE)]) for i, t in enumerate(range(low_from, length, low_every))]
    ticks = sorted({t for t, _ in poses} | {t for t, _ in keys})
    out = []
    for t in ticks:
        pose = [p for k, p in poses if k <= t][-1]
        fire = [f for k, f in keys if k <= t][-1]
        out.append((t, {**pose, "fire": fire}))
    return out


def body(name, f=0, d=0, sx=1.0, sy=1.0, x=0, flare=1.0, back_share=0.6):
    """A drawn whole-body pose, moved along the line to the foe (the back view travels less, to stay in its frame),
    squashed about the feet and shaken sideways by `x`; the kept tail flame sits on the drawn tail's tip (FLAME_AT),
    flaring by `flare`."""
    (fx, fy), (bx, by) = FLAME_AT[name]["front"], FLAME_AT[name]["back"]
    return {"body": name, "all": dict(front=dict(f=f, d=d, sx=sx, sy=sy, x=x), back=dict(f=round(f * back_share), d=d, sx=sx, sy=sy, x=x)),
            "flame": dict(front=dict(x=fx, y=fy, sx=flare, sy=flare), back=dict(x=bx, y=by, sx=flare, sy=flare))}


def sag(sway, sy, head, droop, tail_a):
    """Swaying on giving knees (the art's own parts, slid and squashed, never turned): the body over the planted feet
    slides `sway` pixels toward the foe (negative: away) and sinks (squashed about the hips, the face kept unsquashed),
    the head lags and droops by `head` (f, d), the arms hang `droop` degrees, the tail sags; eyes shut."""
    return {"upper": dict(f=sway, sy=sy), "head": dict(f=head[0], d=head[1], sy=round(1 / sy, 3)),
            **arms(droop, round(droop * 0.6), -droop), **tail(tail_a), **SHUT}


MOVES = {
    "Attack": dict(length=52, what="Slash: rears back with a claw cocked high, lunges jaw open and slashes down, steps back", poses=alive([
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
        (45, REST)], 52)),
    "Special": dict(length=56, what="Flamethrower: draws in a huge breath, head thrown back and the tail flame flaring, then snaps its jaws wide open at the foe and holds it, recoiling; back to rest", poses=alive([
        (0, REST),
        # it dips and lifts its arms, about to draw breath (the art's parts)...
        (3, {"upper": dict(f=-1, sy=0.97), "head": dict(f=-1, d=1), **arms(-10, -12, 8), **tail(5, 1.1)}),
        # ...draws it in, head thrown back, chest swelling, trembling, the flame flaring higher...
        (6, body("inhale", f=-1, sy=0.98, flare=1.15)),
        (9, body("inhale", f=-2, sx=0.98, sy=1.02, flare=1.25)),
        (12, body("inhale", f=-2, sx=0.98, sy=1.03, x=1, flare=1.3)),
        (15, body("inhale", f=-2, sx=0.98, sy=1.03, flare=1.3)),
        (18, body("inhale", f=-2, sx=0.97, sy=1.04, x=1, flare=1.35)),
        # ...its head comes down and forward, the jaw dropping (the art's parts)...
        (21, {"all": dict(f=1), "upper": dict(f=1), "head": dict(f=2, d=1), **GAPE, **arms(-6, -10, 4), **tail(-4, 1.2)}),
        # ...and the jaws fly open at the foe, braced, held while the fire pours out, pushed back a little
        (24, body("fire", f=3, sx=1.03, sy=0.97, flare=1.2)),
        (27, body("fire", f=2, flare=1.15)),
        (30, body("fire", f=1, sx=1.02, sy=0.98, flare=1.1)),
        (34, body("fire", f=1, flare=1.1)),
        (38, body("fire", f=0, sy=0.99)),
        # the jaw closing, it settles (the art's parts)
        (42, {"all": dict(f=1), "upper": dict(f=1), "head": dict(f=1), "jaw": dict(d=1), **arms(-3, -5, 2), **tail(-2)}),
        (46, {"upper": dict(sy=0.97), **tail(3)}),
        (50, REST)], 56)),
    "Hit": dict(length=32, what="struck: eyes squeezed shut and jaw dropped, knocked back with its head thrown back and claws up, shakes, recovers", poses=alive([
        (0, REST),
        (2, {"all": dict(f=-5), "upper": dict(f=-2, sy=0.96), "head": dict(f=-3, d=-1), **arms(-10, -16, 14), **tail(6), **SQUEEZE, **GAPE}),
        (5, {"all": dict(f=-8), "upper": dict(f=-2, sy=0.94), "head": dict(f=-4, d=-2), **arms(-14, -24, 20), **tail(10), **SQUEEZE, **GAPE}),
        (8, {"all": dict(f=-6), "upper": dict(f=-1, sy=0.97), "head": dict(f=-2, d=-1), **arms(-8, -12, 10), **tail(5), **SQUEEZE}),
        (11, {"all": dict(f=-8), "upper": dict(f=-2, sy=0.95), "head": dict(f=-3, d=-1), **arms(-12, -20, 16), **tail(8), **SQUEEZE}),
        (16, {"all": dict(f=-5), "upper": dict(f=-1), "head": dict(f=-1), **arms(-6, -10, 8), **tail(4), **SHUT}),
        (21, {"all": dict(f=-2), "upper": dict(sy=0.98), **arms(-2, -4, 3), **tail(2)}),
        (26, REST)], 32)),
    "Faint": dict(length=84, what="its eyes shut, it sways, its knees give and it slumps, then it falls and lies limp on its side, the tail flame burning low", poses=alive([
        (0, REST),
        (4, {"head": dict(d=1), **arms(6, 4, -6), **tail(-3), **SHUT}),
        (10, sag(-2, 1.0, (-1, 1), 14, -8)),
        (16, sag(2, 0.96, (1, 1), 22, -16)),
        # the tail drooping toward the floor, where the slump lays it
        (22, sag(-1, 0.92, (0, 2), 30, -26)),
        # the drawn slump starts no taller than the sagging art, and sinks on
        (27, body("slump", sx=1.02, sy=0.95)),
        (33, body("slump", f=1, d=1, sx=1.05, sy=0.9)),
        (37, body("down", f=2, sx=1.04, sy=0.84)),
        (40, body("down", f=2, d=-1)),
        (43, body("down", f=2, sx=1.03, sy=0.95)),
        (46, body("down", f=2)),
    ], 84, low_from=37)),
    # breathing: the body sinks a pixel and rises again, in held steps; the flame burns low
    "Sleep": dict(length=96, loop=True, what="asleep on its belly, chin on its folded arms, the tail flame burning low, breathing slowly", poses=alive([
        (0, body("sleep")),
        (16, body("sleep", sy=0.985)),
        (30, body("sleep", sy=0.97)),
        (54, body("sleep", sy=0.985)),
        (70, body("sleep")),
    ], 96, low_from=0)),
}
