SPRITE = "black2-white2/0007-squirtle.spu"
# Squirtle: a small turtle on two feet, a brown shell on its back.
#   Attack (Tackle): crouches with its head tucked and its arms drawn back, then charges head-first at the foe in a
#                    running lunge, rams it, and hops back.
#   Special (Water Gun): puffs its cheeks full of water with its eyes squeezed shut and its arms tucked in, trembling,
#                    then flings its arms out and lets it go with its mouth wide open, pushed back a little while the
#                    jet plays. No water: the game draws the jet.
#   Hit:             knocked back with its arms thrown up and a pained face: eyes squeezed shut, teeth gritted (the
#                    filed Hit's motion, kept; its face was the art's grin with closed eyes, which read as a laugh).
#   Faint:           wincing, it sways, its arms hang and its knees give; dazed, its head droops; it sinks down,
#                    slumped, then falls forward onto its belly and lies knocked out, limbs limp, tongue lolling.
#   Sleep:           lying on its belly with its chin on its folded arms, its tail curled at its side, eyes shut, a calm
#                    smile; it breathes slowly.
# The charge, the cheeks puffed full, the spray, the dazed, slumping, knocked-out and sleeping poses are whole-body
# drawings (POSES) made by tools/pose.py from the sprite itself and snapped to its pixels and colors; the puffed
# cheeks, the spray and the charge seen from behind are edits of the sprite at rest (the first two keep its face and
# body pixel for pixel, so they sit exactly where the art is: `at`). The pained face is the art's head with only its
# eyes and mouth changed, from the same kind of edit (poses/0007-squirtle/hurt-face-front.png); from behind, its eye
# squeezed by hand. After snapping, every shell, plate and mouth pixel was put back in the colors the art paints that
# surface with (the snap had painted shell shadows in the plate's dark brown, and the like); each pose's .prompt.txt
# says how many. Moves into and out of the drawn poses use the art's own parts. Impact effects and the water jet are
# the game engine's to draw, not the sprite's.
GROUPS = {
    "upper": dict(front=["te01", "atama", "karada", "te02", "o"],
                  back=["tail01", "body01", "l-arm01", "r-arm01", "head01", "body02"],
                  pivot=dict(front=(4, -5), back=(0, -5))),
    "head": dict(front=["atama"], back=["head01"], pivot=dict(front=(2, -22), back=(5, -24)), parent="upper"),
    "arm-a": dict(front=["te01"], back=["l-arm01"], pivot=dict(front=(6, -18), back=(2, -21)), parent="upper"),
    "arm-b": dict(front=["te02"], back=["r-arm01"], pivot=dict(front=(-2, -18), back=(7, -19)), parent="upper"),
    "tail": dict(front=["o"], back=["tail01"], pivot=dict(front=(9, -9), back=(-3, -7)), parent="upper"),
}
# a whole-body pose squashes about the feet
PIVOT = dict(front=(3, 0), back=(0, 0))

P = "poses/0007-squirtle/"


def drawn(name, front_at=(0, 0), back_at=(0, 0), eyes_open=False):
    """A drawn pose, front and back; one with open eyes has its own version of each view for the eyes-closed look."""
    p = dict(front=f"{P}{name}-front.png", back=f"{P}{name}-back.png", at=dict(front=front_at, back=back_at))
    if eyes_open:
        p["looks"] = {"eyes-closed": dict(front=f"{P}{name}-front-eyes-closed.png", back=f"{P}{name}-back-eyes-closed.png")}
    return p


POSES = {
    # Attack: the running lunge, head first, its arms swept back
    "charge": drawn("charge", (0, 0), (0, 0), eyes_open=True),
    # Special: cheeks puffed full of water, eyes squeezed shut, arms tucked in (an edit of the art at rest)...
    "gather": drawn("gather", (1, 0), (0, 0)),
    # ...then the release: mouth wide open, eyes squeezed shut, arms out as at rest (an edit of the art at rest)
    "spray": drawn("spray", (0, 0), (0, 0)),
    # Faint: dazed, eyes shut, mouth slack, the head drooping, the knees starting to bend...
    "sag": drawn("sag", (0, 0), (0, 0)),
    # ...sunk halfway down, slumped, head hanging...
    "slump": drawn("slump", (0, 0), (0, 0)),
    # ...knocked out flat on its belly, limbs limp, eyes shut tight, tongue lolling
    "down": drawn("down", (0, 0), (0, 0)),
    # Sleep: on its belly, chin on its folded arms, tail curled at its side, eyes shut, a calm smile
    "sleep": drawn("sleep", (0, 0), (0, 0)),
}


def pic(text, x, y):
    """A picture written one character per pixel: '.' empty, 1-9, and a-f for colors 10-15."""
    rows = [" ".join("." if c == "." else str(int(c, 16)) for c in line.strip()) for line in text.strip().split("\n")]
    return dict(rows=rows, x=x, y=y)


DRAWINGS = {
    # the head in pain: the art's own head with its eyes squeezed shut and its grin turned into a grimace with gritted
    # teeth (from poses/0007-squirtle/hurt-face-front.png, an edit of the sprite at rest); the eye overlay is hidden
    # meanwhile
    "atama-hurt": dict(front=pic("""
    .........ddddee.........
    .......ddbbbbccee.......
    ......dbbbbcccccce......
    .....ebbbbcccccccce.....
    ....ecbbbcccccccccce....
    ....ecccccccccccccce....
    ...eccccccccdccccccde...
    ...eccdccccdccccccddf...
    ...efcdcccdccdffcdddf...
    ...ecfcccccdffcccdddf...
    ...effcccccffffdcdddf...
    ..ebbccccccccccfddddf...
    ..fbcdcdccccccddddddf...
    ...fecccdeffffeddddf....
    ....ffddf21212feddde....
    ....fdfffffff12fddf.....
    .....fddddddeffdef......
    ......feddddddff........
    ........ffffff..........
    """, -16, -13)),
    # from behind: its eye squeezed shut, a dark arrowhead pointing to its snout, where its open eye is
    "head01-eyes-squeezed": dict(back=dict(copy=("head01-eyes-closed", "back"),
                                           pixels=[[7, -5, 15], [8, -4, 15], [9, -4, 15], [7, -3, 15], [8, -2, 13], [9, -2, 13]])),
}
SWAPS = {
    "eyes": dict(front=("atama-overlay", {"open": "atama-eyes-open", "closed": "atama-eyes-closed", "hurt": None}),
                 back=("head01-overlay", {"open": "head01-eyes-open", "closed": "head01-eyes-closed", "hurt": "head01-eyes-squeezed"})),
    "face": dict(front=("atama", {"rest": "atama", "hurt": "atama-hurt"})),
}

def to(name, colors): return {c: name for c in colors}


EYE = to("eye (line art)", [1, 2, 9, 10])
# an open mouth as the art's: its dark and its rim are drawn line, the tongue is the mouth
MOUTH = {10: "outline", 9: "mouth"}
# The drawn poses are lit like the art they stand for (tools/lighting/black2-white2/0007-squirtle.py, which decides
# by color: their shell, plate and mouth pixels were put back in the colors the art paints each with); the open eyes
# and the open mouths are given here (rects in each PNG's own pixels).
LIGHTING = dict(
    # the gritted teeth of the pained face (hard and smooth: the standard claw and tooth)
    MATERIALS=[dict(name="claws and teeth", shades=[2, 1], base=1, finish=0.7, body=0.05)],
    RULES=[
        dict(drawings=["atama-hurt"], rect=[8, 13, 9, 4], colors={1: "claws and teeth", 2: "claws and teeth"}),
        dict(view="front", drawings=["pose-charge*"], rect=[1, 8, 12, 5], colors=EYE),
        dict(view="back", drawings=["pose-charge*"], rect=[35, 8, 4, 4], colors=EYE),
        dict(view="front", drawings=["pose-spray*"], rect=[5, 12, 11, 5], colors=MOUTH),
        dict(view="back", drawings=["pose-spray*"], rect=[28, 11, 6, 4], colors=MOUTH),
        dict(view="front", drawings=["pose-sag*"], rect=[6, 15, 7, 2], colors=MOUTH),
        dict(view="front", drawings=["pose-slump*"], rect=[5, 14, 7, 2], colors=MOUTH),
        dict(view="front", drawings=["pose-down*"], rect=[9, 19, 6, 3], colors=MOUTH),
    ],
)

REST = {}
HURT = {"eyes": "hurt", "face": "hurt"}


def arms(a, b=None): return {"arm-a": dict(turn=a), "arm-b": dict(turn=a if b is None else b)}


def droop(a):
    """Both arms hanging: from raised, the near arm (front: at image-right) swings down clockwise, the far one
    (front: at image-left) counterclockwise; from behind both point at the foe and swing down."""
    return {"arm-a": dict(front=dict(turn=-a), back=dict(turn=a)), "arm-b": dict(front=dict(turn=a), back=dict(turn=a))}


def body(name, f=0, d=0, sx=1.0, sy=1.0, x=0, back_share=0.6):
    """A drawn whole-body pose, moved along the line to the foe (the back view travels less, to stay in its frame)
    and squashed about the feet; x shakes it sideways on screen."""
    return {"body": name, "all": dict(front=dict(f=f, d=d, sx=sx, sy=sy, x=x), back=dict(f=round(f * back_share), d=d, sx=sx, sy=sy, x=x))}


def hop(f, d=0, back_share=0.6, **more):
    """The art's own parts, the whole of it moved along the line to the foe (as body() moves a drawn pose)."""
    return {"all": dict(front=dict(f=f, d=d), back=dict(f=round(f * back_share), d=d)), **more}


def sag(sway, sy, head, hang, tail_a):
    """Swaying on giving knees (the art's own parts, slid and squashed, never turned): the body slides `sway` pixels
    toward the foe (negative: away) and sinks, the head lags and droops by `head` (f, d) unsquashed, the arms hang
    `hang` degrees, the tail sags; wincing, its eyes squeezed shut (the art's grin with its eyes shut would read as a
    laugh)."""
    return {"upper": dict(f=sway, sy=sy), "head": dict(f=head[0], d=head[1], sy=round(1 / sy, 3)), **droop(hang),
            "tail": dict(turn=tail_a), **HURT}


MOVES = {
    "Attack": dict(length=48, what="Tackle: crouches with its head tucked and arms drawn back, charges head-first at the foe, rams it and hops back", poses=[
        (0, REST),
        (3, {"upper": dict(sy=0.94), "head": dict(d=1), **arms(-12), "tail": dict(turn=-6)}),
        (6, {"all": dict(f=-2), "upper": dict(sy=0.88), "head": dict(f=-1, d=1), **arms(-30), "tail": dict(turn=-12)}),
        (10, {"all": dict(f=-3), "upper": dict(sy=0.85), "head": dict(f=-1, d=2), **arms(-36), "tail": dict(turn=-14)}),
        (13, body("charge", f=2, sx=1.04, sy=0.95)),
        (16, body("charge", f=9, d=-1)),
        (19, body("charge", f=16, d=-1)),
        (22, body("charge", f=20, sx=1.05, sy=0.95)),
        (26, body("charge", f=19)),
        (30, body("charge", f=13, d=-2)),
        (34, body("charge", f=6, d=-1)),
        (37, hop(2, 0, upper=dict(sy=0.9), **arms(-10))),
        (41, {"upper": dict(sy=0.96)}),
        (44, REST)]),
    "Special": dict(length=52, what="Water Gun: puffs its cheeks full of water, eyes squeezed shut, trembling, then lets it go with its mouth wide open, pushed back a little", poses=[
        (0, REST),
        (3, body("gather", f=-1, sx=1.02, sy=0.97)),
        (6, body("gather", f=-2, sx=1.04, sy=0.94)),
        # trembling as it holds the water in
        (9, body("gather", f=-2, sx=1.04, sy=0.94, x=1)),
        (11, body("gather", f=-2, sx=1.04, sy=0.94)),
        (13, body("gather", f=-3, sx=1.05, sy=0.93, x=1)),
        (15, body("gather", f=-3, sx=1.05, sy=0.93)),
        (17, body("gather", f=-3, sx=1.05, sy=0.92, x=1)),
        (19, body("gather", f=-3, sx=1.05, sy=0.92)),
        # the release: it lurches forward, then the jet pushes it back, shaking, for 20 ticks
        (21, body("spray", f=3, sx=0.97, sy=1.04)),
        (23, body("spray", f=2)),
        (25, body("spray", f=0, sx=1.03, sy=0.97)),
        (28, body("spray", f=-1, sx=1.02, sy=0.98, x=1)),
        (31, body("spray", f=-2, sx=1.02, sy=0.98)),
        (34, body("spray", f=-2, sx=1.02, sy=0.98, x=1)),
        (37, body("spray", f=-2, sx=1.02, sy=0.98)),
        (39, body("spray", f=-1)),
        (42, hop(-1, 0, upper=dict(sy=0.96))),
        (46, REST)]),
    "Hit": dict(length=28, what="knocked back with its arms thrown up, eyes squeezed shut and teeth gritted in pain", poses=[
        (0, REST), (2, {"all": dict(f=-5, d=-2), "upper": dict(sy=0.94), "head": dict(f=-2), **HURT, **arms(-25), "tail": dict(turn=15)}),
        (5, {"all": dict(f=-9, d=-1), "upper": dict(sy=0.88), "head": dict(f=-3, d=1), **HURT, **arms(-40), "tail": dict(turn=25)}),
        (9, {"all": dict(f=-7), "upper": dict(sy=0.95), "head": dict(f=-2), **HURT, **arms(-28), "tail": dict(turn=12)}),
        (13, {"all": dict(f=-8), "upper": dict(sy=0.92), "head": dict(f=-2), **HURT, **arms(-34), "tail": dict(turn=18)}),
        (18, {"all": dict(f=-3), "head": dict(f=-1), **arms(-12)}), (23, REST)]),
    "Faint": dict(length=72, what="wincing, it sways, its arms hang and its knees give; dazed, its head droops; it sinks down slumped, then falls forward onto its belly and lies knocked out", poses=[
        (0, REST),
        (4, {"head": dict(d=1), **droop(10), "tail": dict(turn=-3), **HURT}),
        (10, sag(-2, 1.0, (-1, 1), 22, -6)),
        (16, sag(2, 0.96, (1, 2), 34, -10)),
        (21, sag(-1, 0.93, (0, 2), 44, -14)),
        # the drawn poses start no taller than the sagging art, and sink on
        (26, body("sag", sx=1.02, sy=0.95)),
        (31, body("slump", sx=1.02, sy=0.98)),
        (35, body("slump", f=1, d=1, sx=1.05, sy=0.92)),
        (38, body("down", f=2, sx=1.04, sy=0.84)),
        (41, body("down", f=2, d=-1)),
        (44, body("down", f=2, sx=1.03, sy=0.95)),
        (47, body("down", f=2))]),
    # breathing: the body on the ground sinks a pixel and rises again, in held steps
    "Sleep": dict(length=96, loop=True, what="asleep on its belly, chin on its folded arms, eyes shut, breathing slowly", poses=[
        (0, body("sleep")),
        (16, body("sleep", sy=0.985)),
        (30, body("sleep", sx=1.01, sy=0.97)),
        (56, body("sleep", sy=0.985)),
        (72, body("sleep"))]),
}
