SPRITE = "black2-white2/0018-pidgeot.spu"
# Pidgeot: a big standing bird with a long crest. Attack: it crouches, springs up with its wings flung high and
# swoops at the foe with both legs thrust forward and its great talons spread (Pokedex: "its large talons are
# feared as wicked weapons"), then flies back and lands, wings sweeping down. Special (Gust, Hurricane): it draws back and braces, flings both wings
# up and beats them, down and up, driving the wind at the foe, then folds them. Hit: knocked back, eyes shut,
# wing thrown up and crest whipping. Faint: its eyes shut, it sways, its legs give and it sinks with its wings
# drooping and its head hanging, then collapses flat on its belly, wings spread limp on the ground. Sleep: it
# sleeps as it stands, at its own proportions, its head turned back and its beak tucked into its feathers,
# breathing slowly. Fall Asleep: its eyes droop shut, it nods off, turns its head back and tucks it in. Wake Up:
# it stirs, lifts its head, turns it to the front with its eyes still shut, stretches its wings and blinks awake.
# The strike, the wingbeat (up and down), the slump, the knocked-out pose, the sleeping pose and its in-between are
# whole-body drawings (POSES), drawn by tools/pose.py from the sprite itself and snapped to its pixels and
# colors (the sleeping pose and its in-between are the sprite at rest with only its head changed, by pose.py edit:
# a sleeping pose drawn whole came out too fat); the moves into and out of them use the art's own parts. No wind, beam or impact effect: the game
# draws those.
GROUPS = {
    # everything above the legs: squashes and slides as one, about the hips
    "upper": dict(front=["hane02", "kuti", "kami01", "atama", "kami03", "kami02", "ksmi011", "karada", "hane01", "o"],
                  back=["parts01", "parts02", "parts04", "r-wings01", "tail01", "body01", "head01", "l-wings01"],
                  pivot=dict(front=(8, -12), back=(4, -10))),
    "head": dict(front=["kuti", "kami01", "atama", "kami02", "ksmi011", "kami03"], back=["parts01", "parts02", "parts04", "head01"],
                 pivot=dict(front=(5, -45), back=(14, -40)), parent="upper"),
    # the long streamer of the crest
    "crest": dict(front=["kami03"], back=["parts04"], pivot=dict(front=(20, -46), back=(0, -38)), parent="head"),
    "wing": dict(front=["hane02"], back=["r-wings01"], pivot=dict(front=(8, -44), back=(23, -38)), parent="upper"),
    "wing-far": dict(front=["hane01"], back=["l-wings01"], pivot=dict(front=(-2, -46), back=(2, -44)), parent="upper"),
    "tail": dict(front=["o"], back=["tail01"], pivot=dict(front=(10, -22), back=(-3, -20)), parent="upper"),
}
SWAPS = {"eyes": dict(front=("atama-overlay", {"open": "atama-eyes-open", "closed": "atama-eyes-closed"}),
                      back=("head01-overlay", {"open": "head01-eyes-open", "closed": "head01-eyes-closed"}))}

# the drawn whole-body poses; `at` keeps the feet where they stand at rest (the wingbeat), or sets the pose
# where the move needs it. The eyes-closed look gets its own version of every pose that shows an open eye.
P = "poses/0018-pidgeot/"
def pose(name, at=None, closed=False):
    d = dict(front=P + name + "-front.png", back=P + name + "-back.png")
    if at: d["at"] = at
    if closed: d["looks"] = {"eyes-closed": dict(front=P + name + "-front-eyes-closed.png", back=P + name + "-back-eyes-closed.png")}
    return d
POSES = {
    "strike": pose("strike", at=dict(front=(4, 0), back=(-2, 0)), closed=True),       # swooping, talons forward
    "wings-up": pose("wings-up", at=dict(front=(0, 0), back=(1, 0)), closed=True),    # the wingbeat's top
    "wings-down": pose("wings-down", at=dict(front=(0, 0), back=(2, 0)), closed=True),  # and its bottom
    "slump": pose("slump"),
    "down": pose("down"),        # flat on its belly: the whole underside on the floor
    "sleep": pose("sleep"),
    "waking": pose("waking"),    # the sleeping pose with the head lifted out of its feathers, eyes still shut
}

def to(name, colors): return {c: name for c in colors}
LINE, CREAM, YELLOW, MASK, BEAK, LEGS, EYE = ("outline", "glossy feathers, cream", "glossy feathers, crest yellow",
                                               "glossy feathers, mask", "beak", "dry hide, legs", "eye (line art)")
# where each pose drawing has its beak, its legs and feet, the black mask through its eye, and an open eye
# (rects in the PNG's own pixels: tools/pose.py numbers)
PARTS_OF = {
    ("front", "strike"): dict(beak=[[6, 33, 9, 8]], legs=[[6, 60, 16, 11], [28, 60, 11, 13]], mask=[12, 24, 13, 10], eye=[12, 28, 6, 6]),
    ("back", "strike"): dict(beak=[[62, 34, 7, 7]], legs=[[52, 60, 16, 12], [40, 62, 10, 9]], mask=[56, 26, 9, 9], eye=[60, 29, 5, 5]),
    ("front", "wings-up"): dict(beak=[[18, 27, 7, 6]], legs=[[19, 68, 13, 8], [35, 70, 12, 9]], mask=[24, 22, 11, 11], eye=[25, 24, 4, 5]),
    ("back", "wings-up"): dict(beak=[[53, 24, 4, 6]], legs=[[33, 64, 8, 7], [47, 64, 12, 10]], mask=[45, 20, 9, 11], eye=[50, 21, 3, 5]),
    ("front", "wings-down"): dict(beak=[[18, 13, 7, 6]], legs=[[19, 53, 14, 9], [34, 56, 12, 9]], mask=[24, 8, 11, 11], eye=[25, 10, 4, 5]),
    ("back", "wings-down"): dict(beak=[[52, 10, 4, 6]], legs=[[32, 50, 8, 7], [46, 50, 12, 10]], mask=[44, 6, 9, 11], eye=[49, 7, 3, 5]),
    ("front", "slump"): dict(beak=[[6, 17, 7, 6]], legs=[[33, 54, 6, 5], [21, 55, 7, 3]], mask=[12, 8, 14, 10]),
    ("back", "slump"): dict(beak=[[44, 20, 5, 5]], legs=[[19, 53, 2, 3], [31, 53, 12, 6]], mask=[40, 13, 9, 6]),
    ("front", "down"): dict(beak=[[13, 20, 11, 10]], legs=[[68, 23, 14, 11]], mask=[20, 13, 14, 11]),
    ("back", "down"): dict(beak=[[65, 26, 12, 11]], legs=[[0, 30, 13, 11]], mask=[56, 19, 14, 11]),
    ("front", "sleep"): dict(beak=[[22, 17, 8, 4]], legs=[[3, 54, 16, 12], [20, 56, 16, 12]], mask=[9, 9, 15, 12]),
    ("back", "sleep"): dict(beak=[[38, 16, 8, 9]], legs=[[36, 55, 13, 9], [22, 56, 8, 7]], mask=[43, 10, 16, 14]),
    ("front", "waking"): dict(beak=[[22, 13, 8, 7]], legs=[[3, 54, 16, 12], [20, 56, 16, 12]], mask=[9, 9, 15, 11]),
    ("back", "waking"): dict(beak=[[36, 15, 9, 8]], legs=[[36, 55, 13, 9], [22, 56, 8, 7]], mask=[43, 10, 16, 13]),
}
# the yellow stripes of the crest (the art lights them as their own row), where no chest or wing feather is near
CREST_OF = {
    ("front", "strike"): [[6, 18, 27, 12]],
    ("back", "strike"): [[6, 28, 28, 11]],
    ("front", "wings-up"): [[18, 14, 24, 11], [34, 18, 12, 14]],
    ("back", "wings-up"): [[32, 14, 22, 10], [20, 24, 16, 12]],
    ("front", "wings-down"): [[18, 0, 24, 11], [34, 4, 10, 10]],
    ("back", "wings-down"): [[30, 0, 24, 10], [20, 10, 14, 12]],
    ("front", "slump"): [[5, 0, 30, 10], [33, 8, 15, 18]],
    ("back", "slump"): [[20, 0, 32, 10], [17, 10, 12, 22]],
    ("front", "down"): [[14, 0, 46, 9], [14, 9, 10, 12]],
    ("back", "down"): [[36, 0, 42, 12], [60, 12, 14, 12]],
    ("front", "sleep"): [[4, 0, 28, 9], [2, 9, 8, 13], [29, 9, 11, 19]],
    ("back", "sleep"): [[33, 0, 30, 10], [22, 10, 15, 20], [4, 28, 26, 19]],
    ("front", "waking"): [[4, 0, 28, 9], [2, 9, 8, 13], [29, 8, 11, 19]],
    ("back", "waking"): [[33, 0, 30, 10], [22, 10, 15, 20], [4, 28, 26, 19]],
}
def rules():
    out = [dict(drawings=["pose-*"], thin_all={13: LINE, 14: LINE, 9: LINE})]    # feather creases, as on the art's wings, crest and tail
    for (view, name), p in PARTS_OF.items():
        d = [f"pose-{name}", f"pose-{name}-*"]
        out += [dict(view=view, drawings=d, rect=r, colors=to(YELLOW, [4, 5])) for r in CREST_OF[(view, name)]]
        out += [dict(view=view, drawings=d, rect=r, colors=to(LEGS, [10, 11, 13, 14])) for r in p["legs"]]
        out += [dict(view=view, drawings=d, rect=r, colors=to(BEAK, [13, 14])) for r in p["beak"]]
        out.append(dict(view=view, drawings=d, rect=p["mask"], colors=to(MASK, [15, 14])))
        if "eye" in p:     # the open eye only: closed, it is the mask
            out.append(dict(view=view, drawings=[f"pose-{name}"], rect=p["eye"], colors=to(EYE, [1, 2, 15])))
    return out
LIGHTING = dict(RULES=rules())

def wings(a): return {"wing": dict(turn=a), "wing-far": dict(turn=a * 0.3)}
REST = {}
SHUT = {"eyes": "closed"}
# a whole-body pose, moved along the line to the foe (the back view travels less, to stay in its frame)
def body(name, f=0, d=0, sx=1.0, sy=1.0, back_share=0.6):
    return {"body": name, "all": dict(front=dict(f=f, d=d, sx=sx, sy=sy), back=dict(f=round(f * back_share), d=d, sx=sx, sy=sy))}

MOVES = {
    "Attack": dict(length=48, what="crouches, springs up with its wings flung high, swoops at the foe with its talons spread, flies back and lands", poses=[
        (0, REST),
        (3, {"upper": dict(sy=0.95), "head": dict(d=1), **wings(8), "crest": dict(turn=-6), "tail": dict(turn=-6)}),
        (6, {"all": dict(f=-2), "upper": dict(sy=0.9), "head": dict(f=-1, d=2), **wings(18), "crest": dict(turn=-12), "tail": dict(turn=-10)}),
        (9, body("wings-up", f=-1, d=-4, sx=0.97, sy=1.04)),
        (12, body("strike", f=4, d=-9, back_share=0.9)),
        (15, body("strike", f=9, d=-6, back_share=0.9)),
        (18, body("strike", f=12, d=-2, sx=1.04, sy=0.96, back_share=0.9)),
        (22, body("strike", f=11, d=-5, back_share=0.9)),
        (26, body("strike", f=7, d=-8, back_share=0.9)),
        (30, body("wings-down", f=3, d=-3)),
        (33, {"all": dict(f=1), "upper": dict(sy=0.9), "head": dict(d=2), **wings(24), "crest": dict(turn=8), "tail": dict(turn=10)}),
        (37, {"upper": dict(sy=0.96), **wings(10), "crest": dict(turn=-4)}),
        (41, REST)]),
    # the downstroke is held longer than the upstroke, and lifts the body a little
    "Special": dict(length=46, what="Gust: draws back and braces, flings its wings up and beats them, driving the wind at the foe, then folds them", poses=[
        (0, REST),
        (3, {"all": dict(f=-1), "upper": dict(sy=0.96), "head": dict(f=-1, d=1), **wings(10), "crest": dict(turn=-8), "tail": dict(turn=-6)}),
        (6, {"all": dict(f=-2), "upper": dict(sy=0.92), "head": dict(f=-2, d=2), **wings(22), "crest": dict(turn=-14), "tail": dict(turn=-10)}),
        (8, body("wings-up", f=-2, sx=0.98, sy=1.03)),
        (11, body("wings-down", f=-3, d=-1)),
        (14, body("wings-up", f=-3)),
        (16, body("wings-down", f=-4, d=-1)),
        (19, body("wings-up", f=-4)),
        (21, body("wings-down", f=-4, d=-1)),
        (24, body("wings-up", f=-4)),
        (26, body("wings-down", f=-4, d=-1)),
        (29, {"all": dict(f=-3), "upper": dict(sy=0.95), **wings(30), "crest": dict(turn=10), "tail": dict(turn=8)}),
        (33, {"all": dict(f=-1), "upper": dict(sy=0.97), **wings(12), "crest": dict(turn=4)}),
        (37, REST)]),
    # kept from the filed sample: a flinch that reads, with no flash
    "Hit": dict(length=28, what="knocked back, eyes shut, wing thrown up and crest whipping", poses=[
        (0, REST), (2, {"all": dict(f=-5), "upper": dict(sy=0.95), "head": dict(f=-2, d=-1), **SHUT, **wings(30), "crest": dict(turn=18), "tail": dict(turn=14)}),
        (5, {"all": dict(f=-9), "upper": dict(sy=0.92), "head": dict(f=-4, d=-1), **SHUT, **wings(50), "crest": dict(turn=32), "tail": dict(turn=24)}),
        (9, {"all": dict(f=-7), "upper": dict(sy=0.96), "head": dict(f=-2), **SHUT, **wings(28), "crest": dict(turn=10), "tail": dict(turn=8)}),
        (13, {"all": dict(f=-8), "upper": dict(sy=0.94), "head": dict(f=-3, d=-1), **SHUT, **wings(36), "crest": dict(turn=18), "tail": dict(turn=14)}),
        (17, {"all": dict(f=-3), "head": dict(f=-1), **wings(12), "crest": dict(turn=-6)}), (22, REST)]),
    "Faint": dict(length=64, what="its eyes shut, it sways, its legs give and it sinks with its wings drooping, then collapses flat on its belly", poses=[
        (0, REST),
        (4, {"head": dict(d=1), **SHUT, **wings(4), "crest": dict(turn=-6)}),
        (9, {"all": dict(turn=-4), "head": dict(d=1, f=-1), **SHUT, **wings(8), "crest": dict(turn=8), "tail": dict(turn=-6)}),
        (14, {"all": dict(turn=4, f=1), "upper": dict(sy=0.96), "head": dict(d=2, f=1), **SHUT, **wings(12), "crest": dict(turn=-10), "tail": dict(turn=6)}),
        (19, {"all": dict(turn=-2), "upper": dict(sy=0.9), "head": dict(d=3), **SHUT, **wings(16), "crest": dict(turn=-16), "tail": dict(turn=-10)}),
        (24, body("slump", sx=1.02, sy=0.97)),
        (30, body("slump", f=1, d=1, sx=1.04, sy=0.93)),
        (35, body("down", f=2, sx=1.05, sy=0.86)),
        (38, body("down", f=2, d=-1)),
        (41, body("down", f=2, sx=1.03, sy=0.95)),
        (44, body("down", f=2))]),
    "Sleep": dict(length=96, loop=True, what="asleep where it stands, its head turned back and tucked into its feathers, breathing slowly", poses=[
        (0, body("sleep")),
        (24, body("sleep", sy=0.99)),
        (34, body("sleep", sy=0.98)),
        (44, body("sleep", sy=0.97)),
        (64, body("sleep", sy=0.98)),
        (74, body("sleep", sy=0.99))]),
    # the bridges into and out of Sleep (docs/animations.md: Idle is the hub, Sleep is reached and left only
    # through these): Fall Asleep ends on Sleep's first frame, Wake Up starts there and ends at rest
    "Fall Asleep": dict(length=42, what="its eyes droop shut, it nods off, turns its head back and tucks it into its feathers", poses=[
        (0, REST),
        (4, SHUT),
        (7, REST),
        (11, {**SHUT, "head": dict(d=1)}),
        (15, {**SHUT, "upper": dict(sy=0.98), "head": dict(d=2), "crest": dict(turn=-4)}),
        (18, {**SHUT, "head": dict(d=1)}),
        (22, {**SHUT, "upper": dict(sy=0.96), "head": dict(d=3), "crest": dict(turn=-6)}),
        (26, body("waking", sy=0.98)),
        (31, body("sleep", sy=0.96)),
        (35, body("sleep", sy=0.98)),
        (39, body("sleep"))]),
    "Wake Up": dict(length=42, what="stirs, lifts its head out of its feathers, turns it to the front with its eyes still shut, stretches its wings and blinks awake", poses=[
        (0, body("sleep")),
        (5, body("sleep", sy=0.97)),
        (9, body("waking")),
        (14, {**SHUT, "upper": dict(sy=0.97), "head": dict(d=1)}),
        (18, {**SHUT, "upper": dict(sy=1.03), "head": dict(d=-1), **wings(12), "crest": dict(turn=6)}),
        (22, {**SHUT, "upper": dict(sy=1.04), "head": dict(d=-2), **wings(20), "crest": dict(turn=10), "tail": dict(turn=6)}),
        (26, {"upper": dict(sy=1.01), **wings(6)}),
        (29, SHUT),
        (31, REST),
        (34, {**wings(3), "crest": dict(turn=-3)}),
        (38, REST)]),
}

# Sleep is one animation in three parts: falling asleep, breathing (its loop, repeated while it sleeps), waking up
MOVES["Sleep"] = dict(what="falls asleep, breathes while it sleeps, wakes up",
                      way_in=MOVES.pop("Fall Asleep"), loop=MOVES.pop("Sleep"), way_out=MOVES.pop("Wake Up"))
RETIRE = ["fall-asleep", "wake-up"]   # now the way in and the way out of Sleep
