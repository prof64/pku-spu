SPRITE = "black2-white2/0008-wartortle.spu"
# Wartortle: a turtle on two legs with feathery ears and a big furled tail.
#   Attack (Skull Bash): it pulls its head down into its shell and crouches, then bursts off its back foot and charges
#                        head-first into the foe, low and stretched out (a drawn pose), and hops back.
#   Special (Water Gun): it draws back and fills its cheeks, eyes squeezed shut, trembling, then thrusts its head at
#                        the foe with its jaw dropped wide open and holds it while the recoil pushes it back. The game
#                        draws the water.
#   Hit:     knocked back with its eyes squeezed shut and its mouth open in a yelp, ears and tail flung forward.
#   Faint:   its eyes shut, it sways, its knees give and it slumps with its head hanging and its tail drooping (drawn),
#            then it falls forward flat on its belly, knocked out, mouth open, ears and tail lying limp (drawn).
#   Sleep:   lying on its belly with its chin on its folded arms, eyes shut, its tail curled up behind; it breathes.
# The charge, the slump, the knocked-out and the sleeping poses are whole-body drawings (POSES) made by tools/pose.py
# from the sprite itself and snapped to its pixels and colors. The faces of the Special and the Hit (puffed cheeks,
# the dropped jaw, the yelp, eyes squeezed shut) are edits of the sprite at rest, moved onto its own head drawing and
# eye strip (DRAWINGS), so its arms, ears and tail keep moving on their own parts.
GROUPS = {
    "upper": dict(front=["te1", "mimi2", "atama", "mimi", "karada", "te2", "o2", "o"],
                  back=["tail02", "tail01", "body01", "l-arm01", "r-arm01", "r-ear01", "head01", "l-ear01", "body02"],
                  pivot=dict(front=(5, -8), back=(0, -8))),
    "head": dict(front=["atama", "mimi", "mimi2"], back=["head01", "r-ear01", "l-ear01"],
                 pivot=dict(front=(1, -30), back=(4, -33)), parent="upper"),
    "ear-a": dict(front=["mimi"], back=["r-ear01"], pivot=dict(front=(-8, -40), back=(13, -43)), parent="head"),
    "ear-b": dict(front=["mimi2"], back=["l-ear01"], pivot=dict(front=(9, -40), back=(-3, -43)), parent="head"),
    # the arm held out at the foe, and the other one
    "claw": dict(front=["te2"], back=["r-arm01"], pivot=dict(front=(-6, -25), back=(11, -28)), parent="upper"),
    "arm": dict(front=["te1"], back=["l-arm01"], pivot=dict(front=(10, -28), back=(-2, -27)), parent="upper"),
    "tail": dict(front=["o", "o2"], back=["tail01", "tail02"], pivot=dict(front=(8, -10), back=(-4, -8)), parent="upper"),
}

P = "poses/0008-wartortle/"
POSES = {
    # Skull Bash: charging head-first, body stretched out low, the crown of its head leading
    "ram": dict(front=P + "ram-front.png", back=P + "ram-back.png", at=dict(front=(4, 0), back=(-6, 0)),
                looks={"eyes-closed": dict(front=P + "ram-front-eyes-closed.png", back=P + "ram-back-eyes-closed.png")}),
    # fainting: sunk on its bent legs, head hanging, eyes shut, mouth hanging open, arms and tail drooping
    "slump": dict(front=P + "slump-front.png", back=P + "slump-back.png"),
    # knocked out flat on its belly: eyes shut tight, mouth open, ears and tail lying limp on the ground
    "down": dict(front=P + "down-front.png", back=P + "down-back.png", at=dict(front=(-4, 0), back=(4, 0))),
    # asleep on its belly, chin on its folded arms, eyes shut, tail curled up behind
    "sleep": dict(front=P + "sleep-front.png", back=P + "sleep-back.png"),
}

DRAWINGS = {
    # faces edited from the sprite at rest by tools/pose.py, the changed pixels moved onto the head's own drawing
    # (in the head's coordinates); the eye strips go on the head's eye overlay
    "atama-blast": dict(front=dict(image=P + "face-blast-front.png", x=-13, y=-18)),
    "atama-puff": dict(front=dict(image=P + "face-puff-front.png", x=-14, y=-18)),
    "atama-ouch": dict(front=dict(image=P + "face-ouch-front.png", x=-12, y=-18)),
    "atama-eyes-strain": dict(front=dict(image=P + "eyes-strain-front.png", x=-12, y=-10)),
    "atama-eyes-squeeze": dict(front=dict(image=P + "eyes-squeeze-front.png", x=-12, y=-10)),
    # from behind, the one eye at the edge of its head squeezed shut (a small hand edit of the closed eye)
    "head01-eyes-squeeze": dict(back=dict(copy=("head01-eyes-closed", "back"),
                                          pixels=[[9, 3, 15], [10, 4, 15], [9, 5, 15], [11, 4, 14]])),
}

SWAPS = {
    "eyes": dict(front=("atama-overlay", {"open": "atama-eyes-open", "closed": "atama-eyes-closed",
                                          "squeeze": "atama-eyes-squeeze", "strain": "atama-eyes-strain"}),
                 back=("head01-overlay", {"open": "head01-eyes-open", "closed": "head01-eyes-closed",
                                          "squeeze": "head01-eyes-squeeze", "strain": "head01-eyes-squeeze"})),
    "face": dict(front=("atama", {"rest": "atama", "blast": "atama-blast", "puff": "atama-puff", "ouch": "atama-ouch"})),
}

def to(name, colors): return {c: name for c in colors}
INNER = "seams and wrinkles"
FANG = to("claws and teeth", [3, 1])
EYE = to("eye (line art)", [1, 3, 6, 7])
MOUTH = to("mouth", [6, 7])
FURLINES = to("outline", [11, 12, 13, 14])
# the shell's pale rim in a drawn pose: the touching run of its two colors from one pixel of it (part coordinates)
def rim(drawing, view, *seeds):
    return [dict(material="shell rim", colors=[3, 1], drawings=[drawing], views=[view], **{"from": list(s)}) for s in seeds]
LIGHTING = dict(
    # the open mouth's inside and tongue: wet but not glossy (0.5: at 0.8 big open mouths broke into specks)
    MATERIALS=[dict(name="mouth", shades=[7, 6], base=1, finish=0.5, body=0)],
    RULES=[
        # the edited faces: the fangs as on the art's head, the open mouths' insides
        dict(view="front", drawings=["atama-blast", "atama-puff", "atama-ouch"], colors=FANG),
        dict(view="front", drawings=["atama-blast"], rect=[8, 18, 9, 5], colors=MOUTH),
        dict(view="front", drawings=["atama-ouch"], rect=[4, 17, 12, 3], colors=MOUTH),
        # the drawn poses (rects in the PNG's own pixels), as the art: black seams inside the shell and the belly plate
        # are seams, not creases; the plate's brown seams are the plate
        dict(drawings=["pose-*"], interior={15: ([7, 6, 5], INNER)}),
        dict(drawings=["pose-*"], interior={7: ([10, 9, 8], "belly plate"), 15: ([7, 10, 9, 8], INNER)}),
        # the charge's open eyes
        dict(view="front", drawings=["pose-ram"], rect=[2, 21, 4, 5], colors=EYE),
        dict(view="front", drawings=["pose-ram"], rect=[12, 21, 7, 5], colors=EYE),
        dict(view="back", drawings=["pose-ram"], rect=[68, 15, 4, 5], colors=EYE),
        # the open mouths of the slump and the knocked-out pose, and the teeth at its corner
        dict(view="front", drawings=["pose-slump"], rect=[15, 19, 8, 3], colors=MOUTH),
        dict(view="front", drawings=["pose-down"], rect=[18, 29, 10, 3], colors=MOUTH),
        dict(view="front", drawings=["pose-down"], rect=[25, 31, 2, 1], colors={1: "claws and teeth"}),
        # the blue lines between the tail's tufts are drawn line, as on the art's tail
        dict(view="front", drawings=["pose-ram*"], rect=[53, 0, 21, 30], colors=FURLINES),
        dict(view="back", drawings=["pose-ram*"], rect=[0, 0, 32, 33], colors=FURLINES),
        dict(view="front", drawings=["pose-slump"], rect=[39, 17, 16, 22], colors=FURLINES),
        dict(view="back", drawings=["pose-slump"], rect=[0, 24, 28, 29], colors=FURLINES),
        dict(view="front", drawings=["pose-down"], rect=[56, 16, 21, 7], colors=FURLINES),
        dict(view="front", drawings=["pose-down"], rect=[61, 23, 16, 4], colors=FURLINES),
        dict(view="back", drawings=["pose-down"], rect=[0, 18, 29, 17], colors=FURLINES),
        dict(view="front", drawings=["pose-sleep"], rect=[41, 5, 15, 30], colors=FURLINES),
        dict(view="back", drawings=["pose-sleep"], rect=[0, 0, 16, 37], colors=FURLINES),
    ],
    AREAS=[*rim("pose-ram", "front", (11, -18)), *rim("pose-ram-eyes-closed", "front", (11, -18)),
           *rim("pose-ram", "back", (-3, -11), (14, -24)), *rim("pose-ram-eyes-closed", "back", (-3, -11), (14, -24)),
           *rim("pose-slump", "back", (12, -33), (1, -8)),
           *rim("pose-down", "front", (-17, -27)), *rim("pose-down", "back", (-2, -13), (18, -13)),
           *rim("pose-sleep", "front", (8, -13)), *rim("pose-sleep", "back", (-9, -8))],
)

REST = {}
SHUT = {"eyes": "closed"}
OUCH = {"eyes": "squeeze", "face": "ouch"}
PUFF = {"eyes": "strain", "face": "puff"}
BLAST = {"eyes": "open", "face": "blast"}
def ears(a, b=None): return {"ear-a": dict(turn=a), "ear-b": dict(turn=a if b is None else b)}


def body(name, f=0, d=0, sx=1.0, sy=1.0, turn=0, back_share=0.6):
    """A drawn whole-body pose, moved along the line to the foe (the back view travels less, to stay in its frame)
    and squashed about the feet."""
    return {"body": name, "all": dict(front=dict(f=f, d=d, sx=sx, sy=sy, turn=turn),
                                      back=dict(f=round(f * back_share), d=d, sx=sx, sy=sy, turn=turn))}


def sag(sway, sy, head, ear, claw, arm, tail):
    """Swaying on giving knees (the art's own parts, slid and squashed, never turned): the body over the planted feet
    slides `sway` pixels toward the foe (negative: away) and sinks, the head lags and droops by `head` (f, d), the
    ears and arms droop, the tail sags; eyes shut."""
    return {"upper": dict(f=sway, sy=sy), "head": dict(f=head[0], d=head[1], sy=round(1 / sy, 3)), **ears(ear, -ear),
            "claw": dict(turn=claw), "arm": dict(turn=arm), "tail": dict(turn=tail), **SHUT}


def draw_back(f, sy, head, ear, claw, arm, tail, x=0, **more):
    """The Special's gathering, on the art's own parts: drawn back, crouched, head pulled in, arms and tail cocked."""
    return {"all": dict(f=f, x=x), "upper": dict(sy=sy, sx=round(2 - sy, 3)), "head": dict(f=head[0], d=head[1]),
            **ears(ear, round(ear / 2)), "claw": dict(turn=claw), "arm": dict(turn=arm), "tail": dict(turn=tail), **more}


MOVES = {
    "Attack": dict(length=46, what="Skull Bash: pulls its head down into its shell and crouches, then charges head-first into the foe, and hops back", poses=[
        (0, REST),
        (3, {"all": dict(f=-1), "upper": dict(sy=0.95), "head": dict(d=2), **ears(-12, -6), "claw": dict(turn=20), "arm": dict(turn=-10), "tail": dict(turn=6)}),
        (7, {"all": dict(f=-3), "upper": dict(sy=0.9, sx=1.03), "head": dict(f=-1, d=4), **ears(-26, -12), "claw": dict(turn=35), "arm": dict(turn=-20), "tail": dict(turn=12)}),
        (12, body("ram", f=0, sx=1.04, sy=0.94)),
        (14, body("ram", f=6, d=-1)),
        (16, body("ram", f=11, d=-1)),
        (18, body("ram", f=14, sx=1.05, sy=0.95)),
        (21, body("ram", f=13)),
        (25, body("ram", f=13)),
        (28, body("ram", f=8, d=-2)),
        (31, {"all": dict(f=5, d=-3), "upper": dict(sy=1.02), **ears(10), "claw": dict(turn=-10), "tail": dict(turn=-6)}),
        (35, {"all": dict(f=1), "upper": dict(sy=0.94), "head": dict(d=1), **ears(4), "claw": dict(turn=10)}),
        (39, {"upper": dict(sy=0.98)}),
        (42, REST)]),
    "Special": dict(length=56, what="Water Gun: draws back and fills its cheeks, eyes squeezed shut, trembling, then thrusts its head at the foe with its jaw dropped wide open and holds it against the recoil", poses=[
        (0, REST),
        (3, draw_back(-1, 0.97, (-1, 0), -8, -15, 10, 6, **PUFF)),
        (6, draw_back(-2, 0.94, (-2, 1), -16, -30, 18, 12, **PUFF)),
        (9, draw_back(-2, 0.93, (-2, 1), -18, -32, 20, 14, x=1, **PUFF)),
        (11, draw_back(-2, 0.93, (-2, 1), -18, -32, 20, 14, **PUFF)),
        (13, draw_back(-2, 0.92, (-2, 1), -20, -34, 22, 15, x=1, **PUFF)),
        (15, draw_back(-2, 0.92, (-2, 1), -20, -34, 22, 15, **PUFF)),
        (17, draw_back(-3, 0.91, (-2, 1), -22, -36, 24, 16, x=1, **PUFF)),
        (19, draw_back(-3, 0.91, (-2, 1), -22, -36, 24, 16, **PUFF)),
        # the release: head thrust out, jaw dropped, the arm aimed; ears and tail blown back by the recoil
        (21, {"all": dict(f=2), "upper": dict(sy=1.02), "head": dict(f=3), **ears(-30, -12), "claw": dict(turn=-5), "arm": dict(turn=-12), "tail": dict(turn=10), **BLAST}),
        (23, {"all": dict(f=1), "head": dict(f=3), **ears(-34, -14), "claw": dict(turn=-5), "arm": dict(turn=-12), "tail": dict(turn=12), **BLAST}),
        (25, {"all": dict(f=0), "head": dict(f=2), **ears(-30, -12), "claw": dict(turn=-5), "arm": dict(turn=-12), "tail": dict(turn=12), **BLAST}),
        (27, {"all": dict(f=-1), "head": dict(f=2), **ears(-34, -14), "claw": dict(turn=-5), "arm": dict(turn=-12), "tail": dict(turn=14), **BLAST}),
        (29, {"all": dict(f=-1), "head": dict(f=2), **ears(-30, -12), "claw": dict(turn=-5), "arm": dict(turn=-12), "tail": dict(turn=12), **BLAST}),
        (31, {"all": dict(f=-2), "head": dict(f=2), **ears(-34, -14), "claw": dict(turn=-5), "arm": dict(turn=-12), "tail": dict(turn=14), **BLAST}),
        (33, {"all": dict(f=-2), "head": dict(f=2), **ears(-30, -12), "claw": dict(turn=-5), "arm": dict(turn=-12), "tail": dict(turn=12), **BLAST}),
        (35, {"all": dict(f=-2), "head": dict(f=1), **ears(-26, -10), "claw": dict(turn=-3), "arm": dict(turn=-10), "tail": dict(turn=10), **BLAST}),
        (38, {"all": dict(f=-2), "upper": dict(sy=0.97), "head": dict(f=1, d=1), **ears(-14, -6), "arm": dict(turn=-5), "tail": dict(turn=6)}),
        (42, {"all": dict(f=-1), "upper": dict(sy=0.95), "head": dict(d=1), **ears(-6), "tail": dict(turn=3)}),
        (46, {"upper": dict(sy=0.98)}),
        (50, REST)]),
    "Hit": dict(length=30, what="knocked back with its eyes squeezed shut and its mouth open in a yelp, ears and tail flung forward", poses=[
        (0, REST),
        (2, {"all": dict(f=-5, d=-2), "upper": dict(sy=0.95), "head": dict(f=-2), **OUCH, **ears(20), "claw": dict(turn=-30), "arm": dict(turn=20), "tail": dict(turn=10)}),
        (5, {"all": dict(f=-9, d=-1), "upper": dict(sy=0.9), "head": dict(f=-3, d=1), **OUCH, **ears(32), "claw": dict(turn=-50), "arm": dict(turn=30), "tail": dict(turn=16)}),
        (9, {"all": dict(f=-7), "upper": dict(sy=0.95), "head": dict(f=-2), **OUCH, **ears(18), "claw": dict(turn=-35), "arm": dict(turn=20), "tail": dict(turn=8)}),
        (13, {"all": dict(f=-8), "upper": dict(sy=0.93), "head": dict(f=-3), **OUCH, **ears(24), "claw": dict(turn=-42), "arm": dict(turn=24), "tail": dict(turn=12)}),
        (17, {"all": dict(f=-5), "upper": dict(sy=0.97), "head": dict(f=-2), **SHUT, **ears(14), "claw": dict(turn=-25), "arm": dict(turn=12), "tail": dict(turn=6)}),
        (21, {"all": dict(f=-2), "head": dict(f=-1), **ears(6), "claw": dict(turn=-10)}),
        (25, REST)]),
    "Faint": dict(length=66, what="its eyes shut, it sways, its knees give and it slumps with its head hanging, then it falls forward flat on its belly, knocked out", poses=[
        (0, REST),
        (4, {"head": dict(d=1), **SHUT, **ears(6, -6), "claw": dict(turn=12), "tail": dict(turn=-3)}),
        (10, sag(-2, 0.98, (-1, 1), 12, 24, -12, -6)),
        (16, sag(2, 0.95, (1, 2), 18, 36, -20, -10)),
        (22, sag(-1, 0.91, (0, 3), 24, 48, -26, -16)),
        # the drawn slump starts no taller than the sagging art, and sinks on
        (27, body("slump", sx=1.02, sy=0.96)),
        (33, body("slump", f=1, d=1, sx=1.04, sy=0.92)),
        # it pitches forward (the slump tipped toward the foe in one piece, for a moment), and lands flat
        (37, body("slump", f=4, d=1, sx=1.04, sy=0.9, turn=20)),
        (39, body("down", f=2, sx=1.05, sy=0.84)),
        (42, body("down", f=2, d=-1)),
        (45, body("down", f=2, sx=1.03, sy=0.95)),
        (48, body("down", f=2))]),
    # breathing: the whole curled body sinks a pixel and rises again, in held steps
    "Sleep": dict(length=96, loop=True, what="asleep on its belly, chin on its folded arms, eyes shut, breathing slowly", poses=[
        (0, body("sleep")),
        (18, body("sleep", sy=0.985)),
        (32, body("sleep", sy=0.97)),
        (56, body("sleep", sy=0.985)),
        (72, body("sleep"))]),
}
