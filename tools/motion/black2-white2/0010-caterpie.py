SPRITE = "black2-white2/0010-caterpie.spu"
# Caterpie: a caterpillar reared up on its lower body, a big head with one large eye (a pale ring round a black
# pupil), a red forked antenna on top, a cream underside and a tail with a cream tip.
#   Attack (Tackle): leans back, tips forward and lunges at the foe head first, stretched out long and low, snaps its
#                    mouth at it, hops back and rears up to rest.
#   Special (String Shot): leans back and draws its head in, trembling, then thrusts its head at the foe with its
#                    mouth wide open and its eye narrowed, held while the silk would fly, pushed back a little by it,
#                    and settles. No string: the game draws that.
#   Hit:     the art's own flinch (kept), with its eye squeezed shut and its mouth open in a yelp.
#   Faint:   its eye shuts, it sways and sags, its head drops, it slumps with its head hanging low and its mouth
#            open, and flops flat on the ground, knocked out: eye squeezed shut, mouth open, tail limp.
#   Sleep:   curled up into a ball on the ground, its chin down, its eye peacefully shut, breathing slowly.
#   Fall Asleep: its eye droops, it nods off and jerks awake, nods again, sinks with its eye shut and settles into
#            the sleeping curl (ends on Sleep's first frame).
#   Wake Up: stirs, lifts its head, pushes up into its rest pose with its eye still shut and its mouth open in a
#            yawn, blinks awake (from Sleep's first frame to rest).
# The antenna keeps the art's own size and shape in every frame (the owner sent back a version whose drawn poses
# changed it and lost a prong): it is never turned or squashed, and in every drawn pose it is the art's own antenna,
# pixel for pixel, where it sits on the art's head at rest: in front the whole of it, from behind what shows above
# the head at rest. Where a drawn pose lands or breathes, the squash is drawn as its own pose (down-land,
# sleep-low) with the antenna put back unsquashed, instead of squashing the pose with the antenna in it.
# The lunge, the bite, the slump, the knocked-out, the sleeping and the half-asleep poses are whole-body drawings
# (POSES) by tools/pose.py from the sprite itself, snapped to its pixels and colors (poses/0010-caterpie/, each with
# the chain of prompts that made it). The slump is an edit of the art's own sagging parts; the bite an edit of the
# lunge; the knocked-out pose an edit of a lying pose; the half-asleep pose an edit of the sleeping one. A few pixels
# were set by hand after snapping: outline the model drew in the antenna's dark red is the art's outline colors.
# The String Shot's open mouth and narrowed eye are an edit of the sprite at rest (spit-front.png, spit-back.png)
# that changed only those pixels: they are taken onto the art's own head drawings, so the art's parts can thrust the
# head forward with its mouth open (the Hit's yelp and the Wake Up's yawn use them too). The squeezed and shut eyes
# are small hand edits of the eye: the sprite's own eyes-closed drawing is the open eye again, so the eyes-closed
# look shows open eyes, at rest and in the drawn poses alike.
GROUPS = {
    # everything above the lower body: slides as one ("body" names a drawn whole-body pose in MOVES)
    "upper": dict(front=[], back=[], pivot=dict(front=(8, -4), back=(-3, -4))),
    "chest": dict(front=["mune"], back=["body-a"], pivot=dict(front=(6, -3), back=(-2, -3)), parent="upper"),
    "head": dict(front=["atama"], back=["head"], pivot=dict(front=(2, -14), back=(0, -14)), parent="upper"),
    "horn": dict(front=["tuno"], back=["tsuno"], pivot=dict(front=(-1, -28), back=(4, -29)), parent="head"),
    "tail": dict(front=["o"], back=["tail"], pivot=dict(front=(19, -7), back=(-15, -8))),
}
P = "poses/0010-caterpie/"


def drawn(name, front_at=(0, 0), back_at=(0, 0)):
    return dict(front=f"{P}{name}-front.png", back=f"{P}{name}-back.png", at=dict(front=front_at, back=back_at))


POSES = {
    # lunging at the foe head first, stretched out long and low (set back 2 pixels, so its antenna stays in the
    # frame at the end of the lunge)
    "lunge": drawn("lunge", (2, 0)),
    # the same, its mouth open, biting
    "bite": drawn("bite", (2, 0)),
    # fainting: sagged low, its head hanging, its eye shut, its mouth open, its tail limp on the ground (an edit of
    # the art's own parts at the deepest sag, so it sits where they were: `at`)
    "slump": drawn("slump", (1, 0), (-1, 0)),
    # knocked out flat on its belly: eye squeezed shut, mouth open, tail limp
    "down": drawn("down", (-4, 0), (4, 0)),
    # the same, squashed as it lands (1.04 x 0.86), the antenna unsquashed
    "down-land": drawn("down-land", (-4, 0), (4, 0)),
    # asleep, curled up into a ball on the ground, chin down, eye peacefully shut
    "sleep": drawn("sleep"),
    # the same, breathing out (0.97 high), the antenna unsquashed
    "sleep-low": drawn("sleep-low"),
    # half asleep: the same curl with its head lifted a little off the ground, eye shut (Fall Asleep, Wake Up)
    "lift": drawn("lift"),
}


def pic(text, x, y):
    """A picture written one character per pixel: '.' empty, 1-9, and a-f for colors 10-15."""
    rows = [" ".join("." if c == "." else str(int(c, 16)) for c in line.strip()) for line in text.strip().split("\n")]
    return dict(rows=rows, x=x, y=y)


DRAWINGS = {
    # the eye squeezed shut against the blow: the pale ring squeezed round a dark chevron pointing at the snout
    "atama-eyes-squeeze": dict(front=pic("""
    55444454
    54aaaa43
    4aaaffa3
    4affaaa3
    4aaaff93
    49999993
    53999933
    43333333
    """, -5, -14)),
    "head-eyes-squeeze": dict(back=pic("""
    .3333...
    339a9...
    3faaa3..
    3aaff9..
    3ffaa9..
    3a9999..
    399993..
    .3993...
    """, 4, -8)),
    # the eye shut: the pale ring with a dark line across it
    "atama-eyes-shut": dict(front=pic("""
    55444454
    54aaaa43
    4aaaaaa3
    4aaaaaa3
    4affff93
    49999993
    53999933
    43333333
    """, -5, -14)),
    "head-eyes-shut": dict(back=pic("""
    .3333...
    339a9...
    39aaa3..
    3aaaa9..
    3ffff9..
    3a9999..
    399993..
    .3993...
    """, 4, -8)),
    # String Shot: the eye narrowed in effort (a green lid over its top) ...
    "atama-eyes-narrow": dict(front=pic("""
    55444454
    54555413
    45553193
    4531f9a3
    41ffff93
    498ff893
    53999933
    43333333
    """, -5, -14)),
    "head-eyes-narrow": dict(back=pic("""
    .2223...
    33332...
    233323..
    a21113..
    aaff83..
    aaff91..
    999913..
    .3323...
    """, 4, -8)),
    # ... and the head with its mouth wide open, a red tongue inside (its jaw reaches down over the chest)
    "atama-spit": dict(front=pic("""
    ........................
    ........................
    ........................
    ........................
    .........111111.........
    .......1155555511.......
    .....11555555555511.....
    ....1555555555555532....
    ....15555555555555552...
    ...1555555555554444542..
    ...165555555554aaaa431..
    ..156655566654a97f9a33f.
    ..145666665554a77ffa33f.
    ..143333455554affff933f.
    ...2666532555498ff8933f.
    ..25666555255539999331..
    ..253fff5432543333333f..
    ..23fffff33323333333f...
    ..13ffffff331333333f....
    ..f3fffccf33f2333f1.....
    ...f3ffff23ffffff.......
    ....f33333f.............
    .....fffff..............
    ........................
    """, -18, -23)),
    "head-spit": dict(back=pic("""
    ........................
    ........................
    ........................
    ........................
    ........2222222.........
    ......22444444322.......
    .....24555555443322.....
    ....2555555555433331....
    ...f45555555553233331...
    ...f34555555542339a91...
    ..f33344444433239a7a31..
    ..f33333333333a3a8f79f..
    ..f33333333333a3aff79f..
    ..f3333333333393aff8921.
    ...f33333333333399893431
    ...f33333333333339933331
    ....f333333333333323ff31
    ......3333333333332fbbf1
    ........33333333323fccf.
    ..........3333333f12ff..
    ............333ff1fff...
    ........................
    ........................
    ........................
    """, -11, -16)),
}
SWAPS = {
    "eyes": dict(front=("atama-overlay", {"open": "atama-eyes-open", "shut": "atama-eyes-shut", "squeeze": "atama-eyes-squeeze",
                                          "narrow": "atama-eyes-narrow"}),
                 back=("head-overlay", {"open": "head-eyes-open", "shut": "head-eyes-shut", "squeeze": "head-eyes-squeeze",
                                        "narrow": "head-eyes-narrow"})),
    "mouth": dict(front=("atama", {"shut": "atama", "open": "atama-spit"}), back=("head", {"shut": "head", "open": "head-spit"})),
}


def to(name, colors): return {c: name for c in colors}
EYE = to("eye (line art)", [7, 8, 9, 10])
PALE = to("larval skin, pale parts", [7, 8, 9, 10])
LIGHTING = dict(
    # the inside of the open mouth: its red tongue, wet (the rest of the mouth is drawn black: line)
    MATERIALS=[dict(name="mouth", shades=[11, 12], base=1, finish=0.8, body=0)],
    RULES=[
        # a shut or squeezed eye is the pale skin of its lids, not the glossy eye
        dict(drawings=["atama-eyes-shut", "atama-eyes-squeeze", "head-eyes-shut", "head-eyes-squeeze"], colors=PALE),
        # the open-mouthed heads: the eye as on the art, the tongue
        dict(drawings=["atama-spit", "head-spit"], colors=EYE),
        dict(view="front", drawings=["atama-spit"], rect=[0, 15, 14, 9], colors=to("mouth", [11, 12])),
        dict(view="back", drawings=["head-spit"], rect=[17, 14, 7, 7], colors=to("mouth", [11, 12])),
        # the drawn poses (rect: the PNG's own pixels): the open eye is the eye, as on the art; an open mouth's
        # red is the mouth
        dict(view="front", drawings=["pose-lunge", "pose-bite"], rect=[12, 8, 8, 7], colors=EYE),
        dict(view="back", drawings=["pose-lunge", "pose-bite"], rect=[35, 6, 6, 8], colors=EYE),
        dict(view="front", drawings=["pose-bite"], rect=[4, 14, 8, 6], colors=to("mouth", [11, 12])),
        dict(view="back", drawings=["pose-bite"], rect=[36, 14, 5, 5], colors=to("mouth", [11, 12])),
        dict(view="front", drawings=["pose-slump"], rect=[8, 16, 4, 4], colors=to("mouth", [11, 12])),
        dict(view="front", drawings=["pose-down"], rect=[2, 16, 7, 4], colors=to("mouth", [11, 12])),
        dict(view="front", drawings=["pose-down-land"], rect=[2, 13, 7, 4], colors=to("mouth", [11, 12])),
    ],
)

REST = {}
SHUT = {"eyes": "shut"}
OUCH = {"eyes": "squeeze", "mouth": "open"}
SPIT = {"eyes": "narrow", "mouth": "open"}


def rear(k, x=0, **more):
    """Rearing back (the art's own parts): leaning away from the foe, head pulled back (the antenna goes with it,
    never turned), tail lifted; k from 0 (rest) to 1 (fully reared). The head rises only a pixel: higher, it bares the shaded top of the
    chest that the head covers at rest."""
    return {"all": dict(f=round(-2 * k), x=x), "chest": dict(sy=round(1 + 0.03 * k, 3)), "head": dict(f=round(-2 * k), d=round(-1 * k)),
            "tail": dict(turn=round(12 * k)), **more}


# tipping forward out of the rear, the instant before the lunge (the art's own parts)
TIP = {"all": dict(f=1), "chest": dict(sy=0.95), "head": dict(f=3, d=2), "tail": dict(turn=-8)}


def body(name, f=0, d=0, x=0, back_share=0.6):
    """A drawn whole-body pose, moved along the line to the foe (the back view travels less, to stay in its frame);
    x shakes it sideways on screen. Never squashed: the antenna in it keeps the art's size (a squash is drawn as its
    own pose: down-land, sleep-low)."""
    return {"body": name, "all": dict(front=dict(f=f, d=d, x=x), back=dict(f=round(f * back_share), d=d, x=x))}


def thrust(f, head_f=3, head_d=1, x=0):
    """String Shot let go (the art's own parts): the head thrust at the foe with its mouth wide open and its eye
    narrowed, the chest stretched behind it."""
    return {"all": dict(f=f, x=x), "chest": dict(sy=1.03), "head": dict(f=head_f, d=head_d), "tail": dict(turn=-6), **SPIT}


# sinking (the art's own parts): eye shut, the head dropping onto the chest as it squashes, the tail sagging;
# k from 0 to 1 (as low as the art goes before the slump)
def sink(k, f=0, **more):
    return {"head": dict(f=round(2 * k), d=round(7 * k)), "chest": dict(sy=round(1 - 0.22 * k, 3)), "tail": dict(turn=round(-16 * k)),
            **SHUT, **({"all": dict(f=f)} if f else {}), **more}


MOVES = {
    "Attack": dict(length=46, what="Tackle: rears back, then lunges at the foe head first, stretched out long and low, snaps at it and springs back", poses=[
        (0, REST),
        (3, rear(0.5)),
        (6, rear(1)),
        (9, TIP),
        (11, body("lunge", f=2)),
        (14, body("lunge", f=9)),
        (17, body("lunge", f=15)),
        (19, body("bite", f=15)),
        (23, body("bite", f=15)),
        (26, body("lunge", f=12)),
        (29, body("lunge", f=7, d=-2)),
        (33, body("lunge", f=3)),
        (36, {"all": dict(f=2), "chest": dict(sy=0.93), "head": dict(f=1, d=2), "tail": dict(turn=-6)}),
        (40, {"all": dict(f=1), "chest": dict(sy=0.97), "head": dict(d=1)}),
        (43, REST)]),
    "Special": dict(length=54, what="String Shot: rears up and draws its head back, trembling, then thrusts its head at the foe with its mouth wide open and holds it, pushed back a little, and settles", poses=[
        (0, REST),
        (3, rear(0.5)),
        (6, rear(1)),
        (9, rear(1, x=1)),
        (11, rear(1)),
        (13, rear(1, x=1)),
        (15, rear(1)),
        (17, rear(1.1, x=1)),
        (19, thrust(2, head_f=4)),
        (21, thrust(2)),
        (24, thrust(1, x=1)),
        (26, thrust(1)),
        (29, thrust(0, x=1)),
        (31, thrust(0)),
        (34, thrust(-1, x=1)),
        (36, thrust(-1)),
        (39, {"all": dict(f=-1), "chest": dict(sy=0.96), "head": dict(f=1, d=1)}),
        (44, {"chest": dict(sy=0.98)}),
        (48, REST)]),
    "Hit": dict(length=28, what="flinches back with its eye squeezed shut and its mouth open in a yelp, head thrown back", poses=[
        (0, REST),
        (2, {"all": dict(f=-5), "chest": dict(sy=0.95), "head": dict(f=-2, d=1), "tail": dict(turn=-15), **OUCH}),
        (5, {"all": dict(f=-8), "chest": dict(sy=0.9), "head": dict(f=-3, d=3), "tail": dict(turn=-22), **OUCH}),
        (9, {"all": dict(f=-6), "head": dict(f=-1), "tail": dict(turn=-10), **OUCH}),
        (13, {"all": dict(f=-7), "chest": dict(sy=0.94), "head": dict(f=-2, d=2), "tail": dict(turn=-18), "eyes": "squeeze"}),
        (17, {"all": dict(f=-3), "head": dict(f=-1), **SHUT}),
        (22, REST)]),
    "Faint": dict(length=72, what="its eye shuts, it sways and sags, its head drops, it slumps, then flops flat on the ground, knocked out", poses=[
        (0, REST),
        (4, {"head": dict(d=1), **SHUT}),
        (10, {"head": dict(f=-2, d=1), "chest": dict(sy=0.98), "tail": dict(turn=-4), **SHUT}),
        (16, {"head": dict(f=2, d=2), "chest": dict(sy=0.95), "tail": dict(turn=-8), **SHUT}),
        (22, {"head": dict(f=1, d=4), "chest": dict(sy=0.88), "tail": dict(turn=-12), **SHUT}),
        # the knees give: the head drops in front of the sinking chest
        (26, sink(1)),
        # the drawn slump (where the art's parts were), and it sinks on
        (29, body("slump")),
        (35, body("slump", f=1, d=1)),
        # it flops flat: lands squashed, bounces a pixel, lies still
        (39, body("down-land", f=2)),
        (42, body("down", f=2, d=-1)),
        (45, body("down", f=2))]),
    # breathing: the curled body sinks a pixel and rises again, in held steps
    "Sleep": dict(length=96, loop=True, what="curled up asleep on the ground, its eye peacefully shut, breathing slowly", poses=[
        (0, body("sleep")),
        (32, body("sleep-low")),
        (70, body("sleep"))]),
    # from rest to Sleep's first frame: drowsy, it nods off and jerks up, nods again, sinks, curls up and settles
    "Fall Asleep": dict(length=48, what="its eye droops, it nods off and jerks awake, nods again, sinks with its eye shut and curls up to sleep", poses=[
        (0, REST),
        (4, {"head": dict(d=1), "eyes": "narrow"}),
        (10, {"head": dict(f=1, d=3), "chest": dict(sy=0.96), **SHUT}),
        (14, {"head": dict(d=1), "eyes": "narrow"}),
        (19, sink(0.45)),
        (24, sink(0.75)),
        (29, sink(1)),
        (33, body("lift")),
        (37, body("sleep-low")),
        (41, body("sleep"))]),
    # from Sleep's first frame to rest: a deep breath, it lifts its head, pushes up with its eye shut, stretches tall
    # with a yawn, blinks awake
    "Wake Up": dict(length=48, what="stirs, lifts its head, pushes up into its rest pose with its eye still shut, yawns and stretches, blinks awake", poses=[
        (0, body("sleep")),
        (6, body("sleep-low")),
        (10, body("sleep")),
        (14, body("lift")),
        (18, sink(0.9)),
        (22, sink(0.4)),
        (26, {"head": dict(d=-1), "chest": dict(sy=1.04), "tail": dict(turn=6), "mouth": "open", **SHUT}),
        (32, {"head": dict(d=-1), "chest": dict(sy=1.04), "tail": dict(turn=6), "mouth": "open", **SHUT}),
        (36, {"chest": dict(sy=1.01), **SHUT}),
        (39, {"eyes": "narrow"}),
        (41, SHUT),
        (43, REST)]),
}

# Sleep is one animation in three parts: falling asleep, breathing (its loop, repeated while it sleeps), waking up
MOVES["Sleep"] = dict(what="falls asleep, breathes while it sleeps, wakes up",
                      way_in=MOVES.pop("Fall Asleep"), loop=MOVES.pop("Sleep"), way_out=MOVES.pop("Wake Up"))
RETIRE = ["fall-asleep", "wake-up"]   # now the way in and the way out of Sleep
