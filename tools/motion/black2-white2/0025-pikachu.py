SPRITE = "black2-white2/0025-pikachu.spu"
# Pikachu. Attack (Quick Attack): crouches with its cheeks crackling, drops onto all fours and dashes into the
# foe, then hops back and stands. Hit: knocked back with its eyes squeezed shut and a yelp, arms flung up.
# Faint: its eyes shut, it sways, its knees give and it slumps, then it falls onto its belly and lies limp.
# Special (Thunderbolt): its cheeks start to crackle, it hunches with its fists clenched and its eyes squeezed shut,
# shivering, then throws its arms wide and lets it go with a shout, held while its cheeks crackle; pushed back a
# little, it settles to rest. No bolt: the game draws that. Sleep: curled up on the ground, its chin on its paws,
# eyes shut, its tail lying beside it, breathing slowly.
# The poses on all fours, slumping, lying down, charging, letting go and asleep are whole-body drawings (POSES),
# drawn by tools/pose.py from the sprite itself and snapped to its pixels and colors; the moves into and out of
# them use the art's own parts.
GROUPS = {
    "head": dict(front=["atama", "atama-overlay", "kuti01", "mimi01", "mimi02", "fx"], back=["atama", "mimi01", "mimi02", "fx"],
                 pivot=dict(front=(0, -24), back=(3, -23))),
    "ear-1": dict(front=["mimi01"], back=["mimi01"], pivot=dict(front=(-5, -34), back=(10, -34)), parent="head"),
    "ear-2": dict(front=["mimi02"], back=["mimi02"], pivot=dict(front=(7, -35), back=(-2, -33)), parent="head"),
    "tail": dict(front=["o"], back=["o"], pivot=dict(front=(10, -9), back=(-6, -8))),
    "torso": dict(front=["karada"], back=["karada"], pivot=dict(front=(3, -3), back=(2, -2))),
    "arm-near": dict(front=["te02"], back=["te01"], pivot=dict(front=(2, -20), back=(9, -19)), parent="torso"),
    "arm-far": dict(front=["te01"], back=[], pivot=dict(front=(-2, -20), back=(0, 0)), parent="torso"),
    "foot-near": dict(front=["asi01"], back=["asi01"], pivot=dict(front=(8, -4), back=(7, -3))),
    "foot-far": dict(front=["asi02"], back=["asi02"], pivot=dict(front=(-5, -4), back=(-6, -3))),
}
PIVOT = dict(front=(-5, -2), back=(6, -2))
PARTS = {
    "fx": dict(name="Cheek sparks", z=dict(front=1, back=1), at=dict(front=(0, -24), back=(3, -23))),
}
POSES = {
    "dash": dict(front="poses/0025-pikachu/dash-front.png", back="poses/0025-pikachu/dash-back.png",
                 at=dict(front=(-2, 0), back=(2, 0)),
                 looks={"female": dict(front="poses/0025-pikachu/dash-front-female.png", back="poses/0025-pikachu/dash-back-female.png"),
                        "eyes-closed": dict(front="poses/0025-pikachu/dash-front-eyes-closed.png")}),
    "slump": dict(front="poses/0025-pikachu/slump-front.png", back="poses/0025-pikachu/slump-back.png",
                  looks={"female": dict(front="poses/0025-pikachu/slump-front-female.png", back="poses/0025-pikachu/slump-back-female.png")}),
    "down": dict(front="poses/0025-pikachu/down-front.png", back="poses/0025-pikachu/down-back.png",
                 at=dict(front=(-4, 1), back=(4, 1)),
                 looks={"female": dict(front="poses/0025-pikachu/down-front-female.png", back="poses/0025-pikachu/down-back-female.png")}),
    # Special: hunched, fists clenched, eyes squeezed shut, straining as the charge builds...
    "charge": dict(front="poses/0025-pikachu/charge-front.png", back="poses/0025-pikachu/charge-back.png",
                   looks={"female": dict(front="poses/0025-pikachu/charge-front-female.png", back="poses/0025-pikachu/charge-back-female.png")}),
    # ...then the instant the Thunderbolt bursts out of it: arms flung wide, eyes squeezed shut, shouting
    "zap": dict(front="poses/0025-pikachu/zap-front.png", back="poses/0025-pikachu/zap-back.png",
                at=dict(front=(-1, 0), back=(0, 0)),
                looks={"female": dict(front="poses/0025-pikachu/zap-front-female.png", back="poses/0025-pikachu/zap-back-female.png")}),
    # Sleep: curled up, resting on the ground, its chin on its paws, eyes shut, the tail lying beside it on the ground
    # (moved so the body stays where it was: the tail stretches out past its hind end)
    "sleep": dict(front="poses/0025-pikachu/sleep-front.png", back="poses/0025-pikachu/sleep-back.png",
                  at=dict(front=(11, 0), back=(-10, 0)),
                  looks={"female": dict(front="poses/0025-pikachu/sleep-front-female.png", back="poses/0025-pikachu/sleep-back-female.png")}),
}
# where the cheek sparks go in each drawn pose: screen pixels from where they are at rest (the drawn cheeks)
CHEEKS = {"charge": dict(front=(-1, 5), back=(0, 1)), "zap": dict(front=(0, 0), back=(-4, -1))}
SWAPS = {
    "eyes": dict(front=("atama-overlay", {"open": "atama-eyes-open", "closed": "atama-eyes-closed", "squeezed": "atama-eyes-squeezed"})),
    "mouth": dict(front=("kuti01", {"open": "kuti01", "shut": "kuti01-2"})),
    "spark": dict(front=("fx", {"off": None, "a": "fx-spark-a", "b": "fx-spark-b"}), back=("fx", {"off": None, "a": "fx-spark-a", "b": "fx-spark-b"})),
}
def to(name, colors): return {c: name for c in colors}
EYE = to("eye (line art)", [1, 13, 14, 15])
STRIPES = to("short fur, stripes and tail base", [7, 6, 5])
LIGHTING = dict(
    MATERIALS=[dict(name="spark", shades=[], finish=0, body=0)],
    RULES=[
        # the drawn poses: eyes (and closed eyes) are line art, open mouths are the mouth, the back's stripes and the
        # tail's brown base are their own row, as on the art
        dict(view="front", drawings=["pose-dash*"], rect=[1, 27, 5, 6], colors=EYE),
        dict(view="front", drawings=["pose-dash*"], rect=[10, 27, 6, 5], colors=EYE),
        dict(view="front", drawings=["pose-dash*"], rect=[0, 31, 3, 3], colors=to("mouth", [9, 10])),
        dict(view="front", drawings=["pose-dash*"], rect=[19, 21, 14, 9], colors=STRIPES),
        dict(view="front", drawings=["pose-dash*"], rect=[27, 13, 8, 10], colors=STRIPES),
        dict(view="back", drawings=["pose-dash*"], rect=[11, 22, 15, 9], colors=to("short fur, stripes and tail base", [6, 5])),
        dict(view="back", drawings=["pose-dash*"], rect=[3, 13, 9, 18], colors=STRIPES),
        dict(view="front", drawings=["pose-slump*"], rect=[6, 6, 14, 6], colors=EYE),
        dict(view="front", drawings=["pose-slump*"], rect=[7, 12, 6, 3], colors=to("mouth", [9, 10])),
        dict(view="front", drawings=["pose-down*"], rect=[10, 13, 7, 3], colors=EYE),
        dict(view="front", drawings=["pose-down*"], rect=[21, 13, 7, 3], colors=EYE),
        dict(view="front", drawings=["pose-down*"], rect=[8, 15, 5, 5], colors=to("mouth", [9, 10])),
        dict(view="front", drawings=["pose-down*"], rect=[28, 0, 23, 13], colors=to("short fur, stripes and tail base", [6, 5])),
        dict(view="front", drawings=["pose-down*"], rect=[51, 6, 10, 7], colors=STRIPES),
        dict(view="back", drawings=["pose-down*"], rect=[12, 5, 24, 9], colors=to("short fur, stripes and tail base", [6, 5])),
        dict(view="back", drawings=["pose-down*"], rect=[10, 16, 8, 8], colors=STRIPES),
        # the charge: squeezed eyes, the nose and the clamped mouth's line, the tail's brown base; from behind, the two
        # stripes and the tail's base
        dict(view="front", drawings=["pose-charge*"], rect=[2, 19, 13, 3], colors=EYE),
        dict(view="front", drawings=["pose-charge*"], rect=[6, 22, 1, 1], colors={7: "outline"}),
        dict(view="front", drawings=["pose-charge*"], rect=[5, 24, 5, 1], colors=to("outline", [7, 6, 5])),
        dict(view="front", drawings=["pose-charge*"], rect=[24, 26, 8, 9], colors=STRIPES),
        dict(view="back", drawings=["pose-charge*"], rect=[10, 23, 15, 11], colors=to("short fur, stripes and tail base", [6, 5])),
        dict(view="back", drawings=["pose-charge*"], rect=[4, 26, 8, 11], colors=STRIPES),
        # the release: squeezed eyes, the shouting mouth (its brown rim is drawn line, as on the art's mouth), the
        # tail's brown base; from behind, the two stripes and the tail's base
        dict(view="front", drawings=["pose-zap*"], rect=[4, 14, 4, 5], colors=EYE),
        dict(view="front", drawings=["pose-zap*"], rect=[12, 14, 5, 4], colors=EYE),
        dict(view="front", drawings=["pose-zap*"], rect=[7, 19, 6, 6], colors={**to("mouth", [9, 10]), **to("outline", [7, 6, 5])}),
        dict(view="front", drawings=["pose-zap*"], rect=[27, 24, 8, 13], colors=STRIPES),
        dict(view="back", drawings=["pose-zap*"], rect=[9, 27, 14, 10], colors=to("short fur, stripes and tail base", [6, 5])),
        dict(view="back", drawings=["pose-zap*"], rect=[4, 30, 9, 12], colors=STRIPES),
        # asleep: the closed eyes and the nose, the closed mouth's line, the stripes on its curled back, the tail's base
        dict(view="front", drawings=["pose-sleep*"], rect=[3, 20, 15, 3], colors=EYE),
        dict(view="front", drawings=["pose-sleep*"], rect=[5, 24, 7, 2], colors=to("outline", [7, 6, 5])),
        dict(view="front", drawings=["pose-sleep*"], rect=[25, 13, 10, 6], colors=to("short fur, stripes and tail base", [6, 5])),
        dict(view="front", drawings=["pose-sleep*"], rect=[35, 26, 9, 7], colors=STRIPES),
        dict(view="back", drawings=["pose-sleep*"], rect=[49, 20, 3, 3], colors=EYE),
        dict(view="back", drawings=["pose-sleep*"], rect=[25, 18, 17, 9], colors=to("short fur, stripes and tail base", [6, 5])),
        dict(view="back", drawings=["pose-sleep*"], rect=[16, 29, 18, 8], colors=STRIPES),
        dict(drawings=["fx-spark-*"], colors={15: "spark", 2: "spark", 3: "spark"}),
        dict(drawings=["atama-eyes-squeezed"], colors=EYE),
    ],
    GLOW=[dict(material="spark", glow=230, intent="the sparks give off light")],
)
DRAWINGS = {
    'atama-eyes-squeezed': dict(
        front=dict(copy=('atama-eyes-closed', 'front'), pixels=[[-7, -9, 1], [-6, -9, 3], [-6, -8, 1], [-5, -8, 4], [-7, -8, 3], [-7, -7, 1], [-6, -7, 3], [-7, -6, 4], [2, -9, 3], [3, -9, 3], [4, -9, 1], [5, -9, 1], [2, -8, 1], [3, -8, 1], [4, -8, 3], [5, -8, 3], [2, -7, 3], [3, -7, 3], [4, -7, 1], [5, -7, 1], [2, -10, 3], [3, -10, 3], [4, -10, 3], [5, -10, 3]]),
    ),
    'fx-spark-a': dict(
        front=dict(x=-14, y=-11, rows=[
            '. . . . . . . . . . . . . . . . . . . . . . . . . . 2 . .',
            '. . . . . . . . . . . . . . . . . . . . . . . . . 15 . . .',
            '. . . . . . . . . . . . . . . . . . . . . . . . 15 15 . . 2',
            '. . . . . . . . . . . . . . . . . . . . . . . . . 15 . 15 .',
            '. . . . . . . . . . . . . . . . . . . . . . . . 2 . 15 15 .',
            '. . 2 15 . . . . . . . . . . . . . . . . . . . . . . . . .',
            '. . 15 15 . . . . . . . . . . . . . . . . . . . . 15 15 2 . .',
            '2 . . 15 . . . . . . . . . . . . . . . . . . . . . . 15 . .',
            '. 15 15 . . . . . . . . . . . . . . . . . . . . . . 15 15 . 2',
            '. . 2 . . . . . . . . . . . . . . . . . . . . . . . . 15 .',
            '. . . . . . . . . . . . . . . . . . . . . . . . . . 2 . .',
        ]),
        back=dict(x=13, y=-8, rows=[
            '. . 2 . .',
            '. 15 . . .',
            '15 15 . . 2',
            '. 15 . 15 .',
            '. . 15 15 .',
            '. . . . .',
            '15 15 2 . .',
            '. . 15 . .',
            '. 15 15 . 2',
            '. . . 15 .',
            '. . 2 . .',
        ]),
    ),
    'fx-spark-b': dict(
        front=dict(x=-14, y=-10, rows=[
            '. . . . . . . . . . . . . . . . . . . . . . . . . . . . 2 .',
            '. . . . . . . . . . . . . . . . . . . . . . . . . . . 15 . .',
            '. 2 . . . . . . . . . . . . . . . . . . . . . . . 2 15 15 . .',
            '. . 15 . . . . . . . . . . . . . . . . . . . . . 15 . . . . .',
            '15 15 . . . . . . . . . . . . . . . . . . . . . . . 15 15 . . 2',
            '. . 15 . . . . . . . . . . . . . . . . . . . . . . . . 15 15 .',
            '. . . . . . . . . . . . . . . . . . . . . . . . . . 15 . . 15',
            '. . 15 . . . . . . . . . . . . . . . . . . . . . . . . . 15 .',
            '. 15 15 . . . . . . . . . . . . . . . . . . . . . 15 . . . . .',
            '2 . . . . . . . . . . . . . . . . . . . . . . . . 2 . . . .',
        ]),
        back=dict(x=13, y=-7, rows=[
            '. . . . 2 .',
            '. . . 15 . .',
            '. 2 15 15 . .',
            '15 . . . . .',
            '. 15 15 . . 2',
            '. . . 15 15 .',
            '. . 15 . . 15',
            '. . . . 15 .',
            '15 . . . . .',
            '. 2 . . . .',
        ]),
    ),
}
REST = {}
SHUT = {"eyes": "closed"}
OUCH = {"eyes": "squeezed", "mouth": "open"}
def ears(a, b=None): return {"ear-1": dict(turn=a), "ear-2": dict(turn=a if b is None else b)}
def arms(a, b=None): return {"arm-near": dict(turn=a), "arm-far": dict(turn=a if b is None else b)}
# the trunk squashed (a crouch), the head lowered to stay on it: the face is never squashed or turned
def crouch(sy, head_d, head_f=0, **more):
    return {"torso": dict(sy=sy), "head": dict(d=head_d, f=head_f), **more}
# a whole-body pose, moved along the line to the foe (the back view travels less, to stay in its frame)
def body(name, f=0, d=0, sx=1.0, sy=1.0, back_share=0.6, **more):
    return {"body": name, "all": dict(front=dict(f=f, d=d, sx=sx, sy=sy), back=dict(f=round(f * back_share), d=d, sx=sx, sy=sy)), **more}
# Special: the art's own parts settling into and out of it (crouched, ears back, arms in)...
def brace(sy, head_d, ear=0, arm=0, **more):
    return {**crouch(sy, head_d), **ears(ear), **arms(arm), **more}
# ...and the drawn poses (charge, zap), standing their ground: slid level `f` pixels toward the foe (negative: drawn
# back; the back view travels less), with a one-pixel shiver while the charge builds; the cheek sparks moved onto the
# drawn cheeks
def drawn(name, f, spark=None, sy=1.0, shiver=0):
    (fx, fy), (bx, by) = CHEEKS[name]["front"], CHEEKS[name]["back"]
    return {"body": name, "all": dict(front=dict(x=-f + shiver, sy=sy), back=dict(x=round(f * 0.6) + shiver, sy=sy)),
            "head": dict(front=dict(x=fx, y=fy), back=dict(x=bx, y=by)), **({"spark": spark} if spark else {})}
MOVES = {
    "Attack": dict(length=50, what="Quick Attack: crouches with its cheeks crackling, drops onto all fours, dashes into the foe, hops back and stands", poses=[
        (0, REST),
        (3, crouch(0.92, 2, 1, **ears(-10), **arms(25), spark="a")),
        (6, crouch(0.86, 3, 1, **ears(-16), **arms(35), spark="b")),
        (9, body("dash", f=0, sx=1.04, sy=0.94)),
        (12, body("dash", f=7)),
        (15, body("dash", f=15, d=-1)),
        (18, body("dash", f=22, sx=1.05, sy=0.95)),
        (22, body("dash", f=19)),
        (26, body("dash", f=12, d=-3)),
        (30, body("dash", f=5, d=-2)),
        (34, body("dash", f=1)),
        (38, crouch(0.9, 2, 1, **ears(-8), **arms(20))),
        (42, crouch(0.96, 1, 0, **ears(-3))),
        (45, REST)]),
    "Hit": dict(length=28, what="knocked back with its eyes squeezed shut and a yelp, arms flung up", poses=[
        (0, REST),
        (2, {"all": dict(f=-3), "head": dict(f=-1, d=-1), **OUCH, **ears(-30), "arm-near": dict(front=dict(rot=-60), back=dict(rot=-60)),
             "arm-far": dict(front=dict(rot=60)), "tail": dict(turn=-8)}),
        (5, {"all": dict(f=-6), "head": dict(f=-2), **crouch(0.94, 1, -2), **OUCH, **ears(-42), "arm-near": dict(front=dict(rot=-75), back=dict(rot=-75)),
             "arm-far": dict(front=dict(rot=75)), "tail": dict(turn=-14)}),
        (9, {"all": dict(f=-5), "head": dict(f=-1), **OUCH, **ears(-26), "arm-near": dict(front=dict(rot=-45), back=dict(rot=-45)),
             "arm-far": dict(front=dict(rot=45)), "tail": dict(turn=-6)}),
        (13, {"all": dict(f=-6), **crouch(0.95, 1, -2), **OUCH, **ears(-34), "arm-near": dict(front=dict(rot=-55), back=dict(rot=-55)),
              "arm-far": dict(front=dict(rot=55)), "tail": dict(turn=-12)}),
        (17, {"all": dict(f=-3), **SHUT, **ears(-12), **arms(-10), "tail": dict(turn=-4)}),
        (21, {"all": dict(f=-1), **ears(-4)}),
        (24, REST)]),
    "Faint": dict(length=72, what="its eyes shut, it sways, its knees give and it slumps, then it falls onto its belly and lies limp", poses=[
        (0, REST),
        (4, {"head": dict(d=1), **SHUT, **ears(14, -14), **arms(-10), "tail": dict(turn=-4)}),
        (10, {"all": dict(turn=-5), "head": dict(d=1), **SHUT, **ears(22, -22), **arms(-20), "tail": dict(turn=-8)}),
        (16, {"all": dict(turn=5, f=1), **crouch(0.95, 2), **SHUT, **ears(28, -28), **arms(-28), "tail": dict(turn=-12)}),
        (22, {"all": dict(turn=-3), **crouch(0.9, 3), **SHUT, **ears(34, -34), **arms(-35), "tail": dict(turn=-16)}),
        (27, body("slump", sx=1.02, sy=0.97)),
        (33, body("slump", f=1, d=1, sx=1.05, sy=0.92)),
        (37, body("down", f=2, sx=1.04, sy=0.84)),
        (40, body("down", f=2, d=-1)),
        (43, body("down", f=2, sx=1.03, sy=0.95)),
        (46, body("down", f=2))]),
    "Special": dict(length=52, what="Thunderbolt: hunches, fists clenched and eyes squeezed shut, shivering as its cheeks crackle, then throws its arms wide and lets it go with a shout; a small recoil, and back to rest", poses=[
        (0, REST),
        (3, brace(0.95, 1, ear=-8, arm=15, spark="a")),
        (5, drawn("charge", -1, "b")),
        (7, drawn("charge", -1, "a", shiver=1)),
        (9, drawn("charge", -1, "b")),
        (11, drawn("charge", -1, "a", shiver=1)),
        (13, drawn("charge", -2, "b")),
        (15, drawn("charge", -2, "a", shiver=1)),
        (17, drawn("charge", -2, "b")),
        (19, drawn("charge", -2, "a", shiver=1)),
        (21, drawn("zap", 2, "b", sy=1.03)),
        (23, drawn("zap", 2, "a")),
        (25, drawn("zap", 1, "b")),
        (27, drawn("zap", 1, "a")),
        (29, drawn("zap", 0, "b")),
        (31, drawn("zap", 0, "a")),
        (33, drawn("zap", -1, "b")),
        (35, drawn("zap", -1, "a")),
        (37, drawn("zap", -1, "b")),
        (39, brace(0.93, 2, ear=-6, arm=10)),
        (43, brace(0.97, 1)),
        (47, REST)]),
    # breathing: the curled body sinks a pixel and rises again, in held steps
    "Sleep": dict(length=96, loop=True, what="curled up asleep, its chin on its paws, breathing slowly", poses=[
        (0, body("sleep")),
        (20, body("sleep", sy=0.985)),
        (34, body("sleep", sy=0.97)),
        (58, body("sleep", sy=0.985)),
        (74, body("sleep"))]),
}
