SPRITE = "black2-white2/0015-beedrill.spu"
# Beedrill: a hovering wasp with a big white drill stinger on each foreleg and a yellow stinger at the tip of its
# abdomen. It floats about 20 pixels above the ground, its wings buzzing.
#   Attack (Poison Jab): draws back, darts in and thrusts its forward stinger, buzzes back (the art's own parts).
#   Special (Toxic Spikes, Venoshock): rises and draws back, both stingers cocked, wings buzzing hard and its whole
#            body shaking as it takes aim; then swings both stingers forward at the foe side by side, its wings swept
#            back, and holds them there, kicked back a little by each volley; then eases back to rest. No needles
#            or poison: the game draws those.
#   Hit:     knocked back with its eyes squeezed shut and its wings crumpled, then buzzes upright.
#   Faint:   its eyes shut and its wings falter: it sinks and sways, its stingers drooping; its wings give out and
#            hang limp, its stingers dangle, and it drops to the ground, where it lies sprawled, knocked out, its
#            wings splayed on the ground, its stingers flopped in front of it, mouth hanging open.
#   Sleep:   landed on the ground, lying low on its belly with its wings folded up over its back and its stingers
#            resting on the ground before it, eyes shut, breathing slowly.
# The thrust, the limp fall, the knocked-out sprawl and the sleeping pose are whole-body drawings (POSES) drawn by
# tools/pose.py from the sprite itself and snapped to its pixels and colors; the thrust and the fall are edits of the
# sprite at rest, so their head and body sit exactly where the art's are. The moves into and out of them use the
# art's own parts. Its closed-eye look shows the same eyes as its open one, so no pose needs a version for it.
# Every part of the art is joined to "whole-sprite" (the Idle's hover), so that one part is what moves the art;
# "all" moves only the drawn poses.
GROUPS = {
    "whole": dict(front=["whole-sprite"], back=["whole-sprite"], pivot=dict(front=(0, -40), back=(0, -40))),
    # each pair of wings closes toward its root, as the Idle's flap does (screen-left pair, screen-right pair)
    "wing-a": dict(front=["wing-l", "wing-l-2"], back=["r-wings01", "r-wings02"], pivot=dict(front=(-1, -43), back=(-6, -45))),
    "wing-b": dict(front=["wing-r1", "wing-r2"], back=["l-wings01", "part-0"], pivot=dict(front=(3, -46), back=(2, -44))),
    # the stinger held out at the foe, and the one raised overhead
    "lance": dict(front=["hand-l"], back=["r-arm01"], pivot=dict(front=(-6, -44), back=(3, -41))),
    "raised": dict(front=["hand-r"], back=["l-arm01"], pivot=dict(front=(2, -50), back=(0, -46))),
    "abdomen": dict(front=["body"], back=["body02"], pivot=dict(front=(2, -42), back=(-2, -38))),
    "leg-a": dict(front=["foot-l"], back=["l-leg01"], pivot=dict(front=(-2, -43), back=(-5, -41))),
    "leg-b": dict(front=["foot-r"], back=["r-leg01"], pivot=dict(front=(6, -42), back=(1, -38))),
}

P = "poses/0015-beedrill/"
# The drawings' bottom middle sits where the art's lowest point is at rest (front (-5, -20), back (6, -16)); the
# floor is 19 (front) and 15 (back) pixels below that.
FLOOR = dict(front=19, back=15)
POSES = {
    # both stingers thrust forward at the foe side by side, wings swept back (an edit of the art at rest: in place)
    "fire": dict(front=P + "fire-front.png", back=P + "fire-back.png"),
    # limp: wings drooping, both stingers dangling, eyes shut (an edit of the art at rest: head and body in place)
    "slump": dict(front=P + "slump-front.png", back=P + "slump-back.png", at=dict(front=(5, 0), back=(0, 0))),
    # knocked out on the ground: sprawled, wings splayed, stingers flopped, eyes shut, mouth open
    "down": dict(front=P + "down-front.png", back=P + "down-back.png", at=dict(front=(-2, FLOOR["front"]), back=(2, FLOOR["back"]))),
    # asleep on the ground: lying low, wings folded up over its back, stingers resting before it, eyes shut
    "sleep": dict(front=P + "sleep-front.png", back=P + "sleep-back.png", at=dict(front=(0, FLOOR["front"]), back=(0, FLOOR["back"]))),
}

# The art's eyes (front; from behind they do not show): open, shut (the dazed sway before it falls) and squeezed shut
# (a blow). Small hand edits of the open eyes, written in the head overlay's picture (24 x 16, its top-left at (-7, -6)):
# the near eye is its columns 9-14, rows 2-7, the far eye its columns 1-3, rows 3-8.
SWAPS = {"eyes": dict(front=("head-overlay", {"open": "head-eyes-open", "shut": "head-eyes-shut", "squeezed": "head-eyes-squeezed"}))}
def overlay(cells): return [[c - 7, r - 6, k] for c, r, k in cells]
DRAWINGS = {
    # shut: a gently curved dark lid line low on each eye (the drawn slump and sleep have the same eyes)
    "head-eyes-shut": dict(front=dict(copy=("head-eyes-open", "front"), pixels=overlay([
        [10, 2, 3], [11, 2, 3], [12, 2, 3], [13, 2, 4], [10, 3, 3], [11, 3, 3], [12, 3, 3], [13, 3, 3], [14, 3, 4],
        [9, 4, 3], [10, 4, 3], [11, 4, 3], [12, 4, 3], [13, 4, 3], [14, 4, 4], [9, 5, 3], [10, 5, 3], [11, 5, 3],
        [12, 5, 3], [13, 5, 3], [14, 5, 4], [9, 6, 15], [10, 6, 3], [11, 6, 3], [12, 6, 3], [13, 6, 15], [14, 6, 4],
        [9, 7, 3], [10, 7, 15], [11, 7, 15], [12, 7, 15], [13, 7, 4], [2, 3, 6], [2, 4, 3], [1, 4, 6], [2, 5, 3],
        [1, 5, 6], [1, 6, 6], [2, 6, 3], [3, 6, 3], [1, 7, 6], [2, 7, 15], [3, 7, 15], [2, 8, 6], [3, 8, 6]]))),
    # squeezed shut against the blow: > <
    "head-eyes-squeezed": dict(front=dict(copy=("head-eyes-open", "front"), pixels=overlay([
        [10, 2, 3], [11, 2, 3], [12, 2, 4], [13, 2, 4], [10, 3, 3], [11, 3, 3], [12, 3, 3], [13, 3, 15], [14, 3, 4],
        [9, 4, 3], [10, 4, 3], [11, 4, 15], [12, 4, 15], [13, 4, 3], [14, 4, 4], [9, 5, 3], [10, 5, 15], [11, 5, 3],
        [12, 5, 3], [13, 5, 3], [14, 5, 4], [9, 6, 3], [10, 6, 3], [11, 6, 15], [12, 6, 15], [13, 6, 3], [14, 6, 4],
        [9, 7, 3], [10, 7, 3], [11, 7, 3], [12, 7, 15], [13, 7, 15], [2, 3, 6], [1, 4, 6], [2, 4, 15], [3, 4, 3],
        [1, 5, 6], [2, 5, 3], [3, 5, 15], [1, 6, 6], [2, 6, 15], [3, 6, 3], [1, 7, 6], [2, 7, 3], [3, 7, 3],
        [2, 8, 6], [3, 8, 6]]))),
}

# The drawn poses are lit like the art (tools/lighting/black2-white2/0015-beedrill.py): rects in each PNG's own pixels.
def to(name, colors): return {c: name for c in colors}
PALE, YELLOW = [10, 9, 8, 7, 1], [6, 5, 4, 3, 2]
STING = to("claws and teeth, stingers", PALE)
TIP = to("claws and teeth, tail stinger", YELLOW)
GLINT = {1: "eye (line art)"}
STRIPE = {14: "insect shell, stripes"}
VEINS = {9: ([1, 7, 8, 10], "seams and wrinkles"), 10: ([1, 7, 8, 9], "seams and wrinkles")}
def rule(view, pose, rect, colors): return dict(view=view, drawings=[f"pose-{pose}*"], rect=rect, colors=colors)
LIGHTING = dict(
    # the open mouth of the knocked-out sprawl: its dark red inside, matte
    MATERIALS=[dict(name="mouth", shades=[15, 13], base=1, finish=0.3, body=0)],
    # the shell keeps its palest yellow as a shade, as in the library sprite: the drawn poses use more of the darker
    # yellows, and without this the palest would count as a rare glint and the art at rest would light differently
    KEEP_TOP=["insect shell"],
    RULES=[
        # wing veins are lines inside one flat sheet, as on the art's wings (the stinger rules below come after, so
        # the stingers' own shading stays theirs)
        dict(drawings=["pose-*"], interior=VEINS),
        # the abdomen's black bands are stripes, as on the art: black wholly inside the yellow, and the blue-gray in it
        # (the black along the silhouette stays the outline)
        dict(drawings=["pose-*"], interior={15: ([2, 3, 4, 5, 6, 14], "insect shell, stripes")}),
        rule("front", "fire", [30, 36, 20, 22], STRIPE), rule("back", "fire", [12, 37, 22, 20], STRIPE),
        rule("front", "slump", [20, 17, 20, 25], STRIPE), rule("back", "slump", [12, 19, 23, 22], STRIPE),
        rule("front", "down", [36, 2, 26, 20], STRIPE), rule("back", "down", [6, 8, 30, 27], STRIPE),
        rule("front", "sleep", [29, 23, 30, 18], STRIPE), rule("back", "sleep", [0, 19, 26, 27], STRIPE),
        # the shut eyes' lid lines are drawn lines
        rule("front", "slump", [11, 8, 16, 9], {15: "outline"}), rule("front", "down", [12, 9, 16, 10], {15: "outline"}),
        rule("front", "sleep", [11, 21, 14, 8], {15: "outline"}),
        # the thrust: two stingers ahead, the eyes' glints, the tail stinger
        rule("front", "fire", [0, 35, 21, 16], STING), rule("front", "fire", [21, 37, 17, 14], STING),
        rule("front", "fire", [29, 26, 5, 3], GLINT), rule("front", "fire", [20, 27, 3, 3], GLINT),
        rule("front", "fire", [32, 49, 8, 10], TIP),
        rule("back", "fire", [40, 17, 21, 10], STING), rule("back", "fire", [38, 31, 23, 11], STING),
        rule("back", "fire", [23, 48, 8, 10], TIP),
        # the limp fall: two dangling stingers, the tail stinger
        rule("front", "slump", [0, 16, 15, 22], STING), rule("front", "slump", [37, 6, 7, 29], STING),
        rule("front", "slump", [22, 33, 10, 9], TIP),
        rule("back", "slump", [37, 17, 11, 23], STING), rule("back", "slump", [21, 33, 8, 9], TIP),
        # knocked out: the flopped stingers, the open mouth, the tail stinger
        rule("front", "down", [0, 12, 14, 14], STING), rule("front", "down", [17, 21, 16, 15], STING),
        rule("front", "down", [18, 18, 3, 3], {13: "mouth"}), rule("front", "down", [54, 9, 8, 9], TIP),
        rule("back", "down", [56, 13, 17, 16], STING), rule("back", "down", [7, 27, 8, 8], TIP),
        # asleep: the stingers resting on the ground, the tail stinger
        rule("front", "sleep", [0, 30, 19, 15], STING), rule("front", "sleep", [16, 32, 18, 14], STING),
        rule("front", "sleep", [49, 32, 10, 8], TIP),
        rule("back", "sleep", [31, 32, 28, 14], STING), rule("back", "sleep", [0, 36, 9, 9], TIP),
    ],
)

REST = {}
SHUT = {"eyes": "shut"}
OUCH = {"eyes": "squeezed"}
def w(**kw): return {"whole": kw}
def wings(s): return {"wing-a": dict(sx=s), "wing-b": dict(sx=s)}
# the forward stinger slides along its own line: toward the foe in front, along the arm (screen right) in back
def lance(n, sx=1.0, turn=0): return {"lance": dict(front=dict(f=n, sx=sx, turn=turn), back=dict(x=n, sx=sx, turn=turn))}
def limbs(raised=0, abdomen=0, legs=0):
    return {"raised": dict(turn=raised), "abdomen": dict(turn=abdomen), "leg-a": dict(turn=legs), "leg-b": dict(turn=legs)}

BUZZ = [1.0, 0.5, 0.25]                          # the Idle's flap: open, closing, closed, a beat every two ticks
def flap(keys, until, beat=2, cycle=BUZZ, start=0):
    """Key poses with the wings buzzing through them from tick `start` up to tick `until`; other keys are left as written.
    A drawn pose (its own wings, still) is left as written too."""
    out = []; ticks = sorted({t for t, _ in keys} | set(range(start, until, beat)))
    for t in ticks:
        pose = dict([p for k, p in keys if k <= t][-1])
        if start < t < until and "body" not in pose: pose.update(wings(cycle[(t // beat) % len(cycle)]))
        out.append((t, pose))
    return out

# a whole-body drawing, moved along the line to the foe (the back view travels less, to stay in its frame), squashed
# about the floor; x shakes it sideways on screen
def body(name, f=0, d=0, sx=1.0, sy=1.0, x=0, back_share=0.6, turn=0):
    return {"body": name, "all": dict(front=dict(f=f, d=d, sx=sx, sy=sy, x=x, turn=turn), back=dict(f=round(f * back_share), d=d, sx=sx, sy=sy, x=x, turn=turn))}

# Special: drawn back and up with both stingers cocked (the raised one tipped back, the forward one pulled in along its
# line and lifted), the abdomen swung a little forward, legs tucked; `x` shakes it
def cocked(f, d, k=1.0, x=0):
    return {"whole": dict(f=f, d=d, x=x), **lance(round(-4 * k), 1 - 0.06 * k, round(-10 * k)),
            **limbs(raised=round(-16 * k), abdomen=round(8 * k), legs=round(-10 * k))}

# Faint: sinking on faltering wings, eyes shut, the stingers drooping (the raised one tips back, the forward one hangs
# lower), the legs hanging
def sag(f, d, s, k):
    return {**w(f=f, d=d), **wings(s), **SHUT, **lance(-k, turn=round(16 * k / 2)),
            **limbs(raised=round(-11 * k), abdomen=round(4 * k), legs=round(7 * k))}

# falling, the limp body tipped over head first, toward where its head will lie (turned about the floor below the
# art, so slid back over its fall)
TUMBLE = {"body": "slump", "all": dict(front=dict(d=8, turn=30, x=10), back=dict(d=8, turn=30, x=-8))}

MOVES = {
    "Attack": dict(length=48, what="draws back, darts in and thrusts its forward stinger", poses=flap([
        (0, REST),
        (4, {**w(f=-3, d=-2), **lance(-2), **limbs(raised=-6)}),
        (8, {**w(f=-6, d=-4), **lance(-4, 0.92), **limbs(raised=-12, abdomen=-6, legs=-6)}),
        (14, {**w(f=-7, d=-5), **lance(-5, 0.9), **limbs(raised=-15, abdomen=-8, legs=-8)}),
        (17, {**w(f=4, d=-1), **lance(2), **limbs(raised=0, abdomen=4)}),
        (19, {**w(f=11, d=1), **lance(4, 1.15), **limbs(raised=14, abdomen=12, legs=10)}),
        (21, {**w(f=13, d=1), **lance(5, 1.2), **limbs(raised=16, abdomen=14, legs=12)}),
        (26, {**w(f=12, d=1), **lance(4, 1.1), **limbs(raised=10, abdomen=10, legs=8)}),
        (30, {**w(f=6), **lance(2), **limbs(raised=4, abdomen=4, legs=4)}),
        (35, {**w(f=3, d=-1), **lance(0)}),
        (40, {**w(f=1)}),
        (44, REST)], until=44)),
    "Special": dict(length=52, what="rises and draws back, both stingers cocked, buzzing hard and shaking as it takes aim, then swings both stingers forward at the foe and holds them, kicked back by each volley; eases back to rest", poses=flap([
        (0, REST),
        (3, cocked(-3, -2, 0.6)),
        (6, cocked(-6, -4, 1.2)),
        (9, cocked(-6, -4, 1.3, x=1)),
        (11, cocked(-6, -4, 1.3, x=-1)),
        (13, cocked(-7, -4, 1.4, x=1)),
        (15, cocked(-7, -4, 1.4)),
        # the swing: the raised stinger comes over and down, the forward one shoots out along its line
        (17, {**w(f=-3, d=-2), **lance(3, 1.1, 4), **limbs(raised=24, abdomen=6, legs=-4)}),
        # both stingers at the foe, the wings swept back (drawn), kicked back a pixel by each volley
        (19, body("fire", f=2)),
        (22, body("fire", f=0)),
        (24, body("fire", f=1)),
        (27, body("fire", f=-1)),
        (29, body("fire", f=0)),
        (32, body("fire", f=-2)),
        (35, body("fire", f=-1)),
        # back through the art: the raised stinger lifting back up over its head
        (38, {**w(f=-1), **lance(2, 1.05), **limbs(raised=22, abdomen=4)}),
        (41, {**w(f=-1), **lance(1), **limbs(raised=10, abdomen=2)}),
        (44, {**w(f=0), **limbs(raised=4)}),
        (48, REST)], until=48, beat=1)),
    "Hit": dict(length=30, what="is knocked back with its eyes squeezed shut and its wings crumpled, then buzzes upright", poses=[
        (0, REST),
        (2, {**w(f=-5, d=-2), **wings(0.55), **lance(-3, turn=-15), **limbs(raised=-18, abdomen=-10, legs=-12), **OUCH}),
        (5, {**w(f=-9, d=-3), **wings(0.4), **lance(-5, turn=-25), **limbs(raised=-28, abdomen=-16, legs=-18), **OUCH}),
        (9, {**w(f=-8, d=0), **wings(0.5), **lance(-4, turn=-18), **limbs(raised=-20, abdomen=-10, legs=-12), **OUCH}),
        (12, {**w(f=-8, d=2), **wings(0.9), **lance(-3, turn=-12), **limbs(raised=-14, abdomen=-6, legs=-8), **OUCH}),
        (14, {**w(f=-7, d=1), **wings(0.3), **lance(-2, turn=-8), **limbs(raised=-10, abdomen=-4, legs=-5), **SHUT}),
        (16, {**w(f=-6, d=0), **wings(1.0), **lance(-2), **limbs(raised=-6), **SHUT}),
        (18, {**w(f=-4, d=-1), **wings(0.3)}),
        (20, {**w(f=-3, d=-1), **wings(0.8)}),
        (22, {**w(f=-2), **wings(0.3)}),
        (24, {**w(f=-1), **wings(0.8)}),
        (26, REST)]),
    "Faint": dict(length=80, what="its eyes shut and its wings falter: it sinks and sways, stingers drooping; its wings give out, it drops to the ground and lies sprawled, knocked out", poses=[
        (0, REST),
        (3, sag(-1, 1, 0.5, 0.3)),
        (6, sag(-1, 1, 1.0, 0.5)),
        (9, sag(0, 2, 0.3, 0.8)),
        (13, sag(1, 3, 0.9, 1.1)),
        (16, sag(1, 4, 0.5, 1.4)),
        (20, sag(0, 5, 1.0, 1.7)),
        (24, sag(-1, 7, 0.4, 2.0)),
        # the wings give out: limp, it drops, faster and faster, and tips over toward where it will lie
        (28, body("slump", d=8)),
        (31, body("slump", d=10)),
        (34, body("slump", f=1, d=14, sy=1.03)),
        (36, TUMBLE),
        # it hits the ground and lies there, sprawled
        (38, body("down", sx=1.05, sy=0.86)),
        (41, body("down", d=-1)),
        (44, body("down", sx=1.02, sy=0.96)),
        (47, body("down"))]),
    # breathing: the body sinks a pixel and rises again, in held steps
    "Sleep": dict(length=96, loop=True, what="landed and asleep, lying low with its wings folded, breathing slowly", poses=[
        (0, body("sleep")),
        (20, body("sleep", sy=0.985)),
        (34, body("sleep", sy=0.97)),
        (58, body("sleep", sy=0.985)),
        (74, body("sleep"))]),
}
