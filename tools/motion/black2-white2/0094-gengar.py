SPRITE = "black2-white2/0094-gengar.spu"
# Gengar: a round body on two short legs, arms raised, a wide grin.
#   Attack (Shadow Punch): it raises its fists and coils back, springs at the foe and throws a straight punch,
#                          then hops back.
#   Special (Shadow Ball): it brings its hands together in front of its belly and braces, trembling as the dark
#                          power gathers between them, then thrusts its arm out at the foe and holds it, recoiling,
#                          while the ball flies. The game draws the ball.
#   Hit:     knocked back and squashed, eyes shut, arms and ears thrown back (the art's own parts).
#   Faint:   its eyes close, it sways, its arms droop and its knees give; it slumps with its mouth hanging open, then
#            falls flat on its belly, knocked out, its tongue lolling.
#   Sleep:   lying low on its belly with its chin on its arms, eyes shut, a calm smile; it breathes slowly.
# The fists, the hands together and the thrust arm, the slump, the knocked-out and the sleeping poses are whole-body
# drawings (POSES) made by tools/pose.py from the sprite itself and snapped to its pixels and colors. The fists, hands
# and thrust are edits of the sprite at rest that kept its face and body pixel for pixel, so each sits exactly where the
# art is (`at`); their versions for the eyes-closed look carry the art's own closed eyes.
# Part names here are the sprite's own (several are misnamed there): in front "ha" is the grin, "hear" the
# head spikes, "mimi1"/"mimi2" the ears, "hand-l"/"hand-r" the arms, "body" the body with the eyes.
# Its right arm leads (front: on the left, "hand-l"; back: on the right, "ude"; the other arm is hidden in the back).
GROUPS = {
    "upper": dict(front=["body", "ha", "hear", "mimi1", "mimi2", "hand-r", "hand-l", "tail"],
                  back=["body", "r-mimi", "l-mimi", "ude", "ke3", "ke2-c", "ke2-b", "ke2-a", "ke1", "shippo"],
                  pivot=dict(front=(5, -6), back=(-1, -4))),
    "arm-lead": dict(front=["hand-l"], back=["ude"], pivot=dict(front=(-9, -25), back=(14, -22)), parent="upper"),
    "arm-far": dict(front=["hand-r"], back=[], pivot=dict(front=(20, -28), back=(0, 0)), parent="upper"),
    "ear-lead": dict(front=["mimi2"], back=["r-mimi"], pivot=dict(front=(-5, -33), back=(3, -36)), parent="upper"),
    "ear-far": dict(front=["mimi1"], back=["l-mimi"], pivot=dict(front=(10, -37), back=(-10, -38)), parent="upper"),
}
# a whole-body pose squashes about the feet
PIVOT = dict(front=(6, 0), back=(0, 0))
SWAPS = {"eyes": dict(front=("body-overlay", {"open": "hand-r-eyes-open", "closed": "hand-r-eyes-closed"})),
         "grin": dict(front=("ha", {"rest": "asisaki-l-2", "wide": "asisaki-l-3"}))}

P = "poses/0094-gengar/"


def drawn(name, front_at=(0, 0), back_at=(0, 0), eyes_open=False):
    """A drawn pose, front and back; one with open eyes has its own version for the eyes-closed look."""
    p = dict(front=f"{P}{name}-front.png", back=f"{P}{name}-back.png", at=dict(front=front_at, back=back_at))
    if eyes_open:
        p["looks"] = {"eyes-closed": dict(front=f"{P}{name}-front-eyes-closed.png")}
    return p


POSES = {
    # fists up, the leading one held in front (the punch edit's first answer)
    "windup": drawn("windup", (-2, 0), (0, 0), eyes_open=True),
    # the leading fist thrust out at the foe
    "punch": drawn("punch", (-2, 0), (1, 0), eyes_open=True),
    # both hands brought together in front of its belly, cupping the power between them
    "gather": drawn("gather", (0, 0), (0, 0), eyes_open=True),
    # the leading arm thrust out at the foe, its hand open
    "thrust": drawn("thrust", (-2, 0), (1, 0), eyes_open=True),
    # fainting: sunk onto its bottom, slumped forward, eyes shut, mouth hanging open
    "slump": drawn("slump", (-1, 0), (0, 0)),
    # knocked out flat on its belly, eyes shut tight, tongue lolling
    "down": drawn("down", (-3, 0), (2, 0)),
    # asleep on its belly, chin on its arms, eyes shut, a calm smile
    "sleep": drawn("sleep", (-1, 0), (1, 0)),
}

INNER = "seams and wrinkles"
PUPILS = {15: "eye (line art)"}
SHUT_LINES = {15: INNER}
MOUTH = {5: "mouth", 14: "mouth"}
# where the eyes are in each drawing (the drawing's own pixels): the edits keep the art's eyes, moved with the picture
EYES = {"windup": [15, 19, 21, 10], "punch": [14, 19, 21, 10], "gather": [9, 19, 21, 10], "thrust": [14, 19, 21, 10]}
LIGHTING = dict(
    # the open mouth of the faint: its plum inside and pink tongue, wet but not glossy (Haunter's mouth, 0.5)
    MATERIALS=[dict(name="mouth", shades=[14, 6, 5], base=2, finish=0.5, body=0)],
    RULES=[
        # open eyes: the black slit pupils are the eye, as on the art; closed, the black lines are seams
        *[dict(view="front", drawings=[f"pose-{n}"], rect=r, colors=PUPILS) for n, r in EYES.items()],
        *[dict(view="front", drawings=[f"pose-{n}-eyes-closed"], rect=r, colors=SHUT_LINES) for n, r in EYES.items()],
        dict(view="front", drawings=["pose-slump"], rect=[7, 20, 21, 5], colors=SHUT_LINES),
        dict(view="front", drawings=["pose-down"], rect=[13, 25, 17, 3], colors=SHUT_LINES),
        dict(view="front", drawings=["pose-sleep"], rect=[6, 24, 22, 4], colors=SHUT_LINES),
        dict(view="front", drawings=["pose-slump"], rect=[11, 28, 16, 6], colors=MOUTH),
        dict(view="front", drawings=["pose-down"], rect=[11, 31, 20, 12], colors=MOUTH),
    ],
)

REST = {}
SHUT = {"eyes": "closed"}
def arms(a, b=None): return {"arm-lead": dict(turn=a), "arm-far": dict(turn=a if b is None else b)}
def ears(a): return {"ear-lead": dict(turn=a), "ear-far": dict(turn=a)}
# both arms hanging (positive drops the leading arm, negative the far one), both ears drooping outward
def droop(a): return {"arm-lead": dict(turn=a), "arm-far": dict(turn=-a)}
def sag_ears(a): return {"ear-lead": dict(turn=a), "ear-far": dict(turn=-a)}


def body(name, f=0, d=0, sx=1.0, sy=1.0, x=0, back_share=0.6):
    """A drawn whole-body pose, moved along the line to the foe (the back view travels less, to stay in its frame)
    and squashed about the feet; x shakes it sideways on screen."""
    return {"body": name, "all": dict(front=dict(f=f, d=d, sx=sx, sy=sy, x=x), back=dict(f=round(f * back_share), d=d, sx=sx, sy=sy, x=x))}


def hop(f, d=0, back_share=0.6, **more):
    """The art's own parts, the whole of it moved along the line to the foe (as body() moves a drawn pose)."""
    return {"all": dict(front=dict(f=f, d=d), back=dict(f=round(f * back_share), d=d)), **more}


MOVES = {
    "Attack": dict(length=44, what="Shadow Punch: raises its fists and coils back, springs at the foe and throws a straight punch, hops back", poses=[
        (0, REST),
        (3, body("windup", f=-1, sx=1.02, sy=0.97)),
        (7, body("windup", f=-3, sx=1.05, sy=0.92)),
        (12, body("punch", f=5, d=-3, sx=1.03, sy=0.98)),
        (15, body("punch", f=11, d=-2, sx=1.04, sy=0.96)),
        (18, body("punch", f=14, sx=1.04, sy=0.96)),
        (21, body("punch", f=14)),
        (27, body("windup", f=10, d=-2)),
        (31, hop(5, -3, **arms(-8))),
        (35, hop(1, 0, upper=dict(sy=0.95))),
        (39, REST)]),
    "Special": dict(length=52, what="Shadow Ball: brings its hands together and braces, trembling as the power gathers, then thrusts its arm at the foe and holds it, recoiling", poses=[
        (0, REST),
        (3, body("gather", f=-1, sx=1.02, sy=0.97)),
        (6, body("gather", f=-2, sx=1.04, sy=0.93)),
        (9, body("gather", f=-2, sx=1.04, sy=0.93, x=1)),
        (12, body("gather", f=-2, sx=1.04, sy=0.93)),
        (15, body("gather", f=-2, sx=1.04, sy=0.93, x=1)),
        (18, body("gather", f=-2, sx=1.04, sy=0.93)),
        (21, body("gather", f=-3, sx=1.06, sy=0.9, x=1)),
        (24, body("gather", f=-3, sx=1.06, sy=0.9)),
        (27, body("thrust", f=3, sx=0.97, sy=1.04)),
        (30, body("thrust", f=1, sx=1.04, sy=0.96)),
        (34, body("thrust", f=0)),
        (40, body("thrust", f=-1, sy=0.98)),
        (45, hop(-1, 0, upper=dict(sy=0.96))),
        (49, REST)]),
    "Hit": dict(length=28, what="knocked back and squashed, eyes shut, arms and ears thrown back", poses=[
        (0, REST), (2, {"all": dict(f=-5), "upper": dict(sy=0.93, sx=1.03), **SHUT, **arms(-25), **ears(-18)}),
        (5, {"all": dict(f=-8), "upper": dict(sy=0.88, sx=1.05), **SHUT, **arms(-40), **ears(-28)}),
        (8, {"all": dict(f=-6), "upper": dict(sy=1.03), **SHUT, **arms(-20), **ears(-12)}),
        (12, {"all": dict(f=-7), "upper": dict(sy=0.94), **SHUT, **arms(-28), **ears(-18)}),
        (16, {"all": dict(f=-4), **SHUT, **arms(-12), **ears(-8)}),
        (20, {"all": dict(f=-1)}), (24, REST)]),
    "Faint": dict(length=64, what="its eyes close, it sways, its knees give and it slumps, mouth hanging open, then falls flat on its belly, knocked out", poses=[
        (0, REST),
        (5, {"upper": dict(sy=0.96), **SHUT, **droop(18), **sag_ears(6)}),
        (11, hop(1, upper=dict(sy=0.97, sx=1.02), **SHUT, **droop(38), **sag_ears(12))),
        (17, hop(-1, upper=dict(sy=0.93, sx=1.03), **SHUT, **droop(56), **sag_ears(18))),
        (22, {"upper": dict(sy=0.88, sx=1.05), **SHUT, **droop(70), **sag_ears(24)}),
        # the drawn slump starts no taller than the sagging art, and sinks on
        (26, body("slump", sx=1.02, sy=0.97)),
        (31, body("slump", f=1, d=1, sx=1.05, sy=0.92)),
        (35, body("down", f=2, sx=1.04, sy=0.84)),
        (38, body("down", f=2, d=-1)),
        (41, body("down", f=2, sx=1.03, sy=0.95)),
        (44, body("down", f=2))]),
    "Sleep": dict(length=96, loop=True, what="asleep on its belly, chin on its arms, eyes shut, breathing slowly", poses=[
        (0, body("sleep")),
        (14, body("sleep", sy=0.99)),
        (26, body("sleep", sy=0.98)),
        (38, body("sleep", sx=1.01, sy=0.97)),
        (54, body("sleep", sy=0.98)),
        (66, body("sleep", sy=0.99)),
        (80, body("sleep"))]),
}
