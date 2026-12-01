SPRITE = "black2-white2/0003-venusaur.spu"
# Venusaur: a huge four-legged toad carrying a flower on a trunk above a ring of fern leaves.
#   Attack (Body Slam): it sinks back, heaves its front off the ground with a roar, a foreleg raised, then crashes down
#            on the foe so the flower bounces, and settles back.
#   Special (Solar Beam): it plants its feet and braces, its leaves and petals lifting and spreading to drink in the
#            light, eyes squeezed shut, trembling as the power gathers; then it lunges its head forward with a roar,
#            the flower swung forward at the foe, and holds it against the recoil while the beam flies. The game draws
#            the beam.
#   Hit:     shoved back, the flower whipping, its eyes squeezed shut and its teeth bared in a grimace (small hand edits
#            of its eyes and jaw: the art's own open mouth reads as a grin).
#   Faint:   its eyes shut, it sways, its knees give, then its front legs fold and it slumps forward, the flower
#            tipping over its head; it falls flat on its belly, legs sprawled, knocked out with its tongue lolling.
#   Sleep:   lying low on its belly, legs folded under it and its chin on the ground, eyes peacefully shut;
#            it breathes slowly.
# The heave, the roaring release, the slump, the knocked-out sprawl and the sleeping pose are whole-body drawings
# (POSES) made by tools/pose.py from the sprite itself and snapped to its pixels and colors at the sprite's own size
# (the sleeping pose is an edit of the sprite at rest, so it keeps its face and body pixel for pixel). The moves into
# and out of them use the art's own parts: nothing big is turned; the trunk of the body, the head and the plant slide
# and squash, and only leaves and petals turn.
# Every drawn pose has its version for the female (a round seed rising from the crown of the flower) and, where its
# eyes are open, for the eyes-closed look; where a drawing kept the art's own crown, the female's is the art's own.
PETALS_L = ["flower-1l", "flower-2l", "flower-3l"]
GROUPS = {
    "trunk": dict(front=["body"], back=["body"], pivot=dict(front=(15, -10), back=(-4, -6))),
    "head": dict(front=["head", "head2"], back=["head"], pivot=dict(front=(8, -18), back=(30, -24))),
    # each leg folds about its own foot; the forelegs and their feet can also lift
    "fl": dict(front=["leg-r2"], back=[], pivot=dict(front=(-13, -10), back=(0, 0))),
    "fr": dict(front=["leg-r1"], back=["leg-fr"], pivot=dict(front=(34, -8), back=(30, -11))),
    "hl": dict(front=["leg-b"], back=["leg-bl"], pivot=dict(front=(44, -17), back=(-25, -6))),
    "hr": dict(front=[], back=["leg-br"], pivot=dict(front=(0, 0), back=(12, -3))),
    "forefeet": dict(front=["foot-r2", "foot-r1"], back=["foot-fr"], pivot=dict(front=(0, 0), back=(0, 0))),
    # the plant on its back: leaves, then the trunk ("miki") with the petals and the crown
    "plant": dict(front=["leaf-f", "leaf-l", "leaf-r", "miki", "kannmuri", "flower-3r", "flower-1r", "flower-2r"] + PETALS_L,
                  back=["leaf-a", "leaf-b", "leaf-c", "leaf-d", "miki", "meshibe", "flowe-3r", "flower-1r", "flower-2r"] + PETALS_L,
                  pivot=dict(front=(13, -36), back=(-1, -30))),
    "leaf-l": dict(front=["leaf-l"], back=["leaf-a"], pivot=dict(front=(8, -38), back=(-4, -36)), parent="plant"),
    "leaf-r": dict(front=["leaf-r"], back=["leaf-c", "leaf-d"], pivot=dict(front=(20, -38), back=(4, -36)), parent="plant"),
    "leaf-f": dict(front=["leaf-f"], back=["leaf-b"], pivot=dict(front=(7, -42), back=(-8, -35)), parent="plant"),
    "bloom": dict(front=["miki", "kannmuri", "flower-3r", "flower-1r", "flower-2r"] + PETALS_L,
                  back=["miki", "meshibe", "flowe-3r", "flower-1r", "flower-2r"] + PETALS_L,
                  pivot=dict(front=(13, -42), back=(-1, -36)), parent="plant"),
    "petals-l": dict(front=PETALS_L, back=PETALS_L, pivot=dict(front=(12, -55), back=(-2, -52)), parent="bloom"),
    "petals-r": dict(front=["flower-1r", "flower-2r", "flower-3r"], back=["flower-1r", "flower-2r", "flowe-3r"],
                     pivot=dict(front=(15, -55), back=(1, -52)), parent="bloom"),
}
# a whole-body pose squashes about the feet
PIVOT = dict(front=(14, 0), back=(1, 0))

P = "poses/0003-venusaur/"


def drawn(name, front_at=(0, 0), back_at=(0, 0), looks=()):
    """A drawn pose, front and back, with its versions for the looks that change what it shows."""
    p = dict(front=f"{P}{name}-front.png", back=f"{P}{name}-back.png", at=dict(front=front_at, back=back_at))
    if looks:
        p["looks"] = {look: {v: f"{P}{name}-{v}-{look}.png" for v in views} for look, views in looks}
    return p


POSES = {
    # Body Slam: its front heaved up off the ground, a foreleg raised to crash down, roaring
    "rear": drawn("rear", (0, 0), (0, 0), looks=[("female", ("front", "back")), ("eyes-closed", ("front", "back"))]),
    # Solar Beam let go: braced low, head thrust forward roaring, the flower swung forward at the foe
    "fire": drawn("fire", (-3, 0), (5, 0), looks=[("female", ("front", "back")), ("eyes-closed", ("front", "back"))]),
    # fainting: its front legs folded, chest and chin dropped to the ground, the flower tipping forward over its head
    "slump": drawn("slump", (-5, 0), (5, 0), looks=[("female", ("front", "back"))]),
    # knocked out flat on its belly, legs sprawled, eyes shut tight, tongue lolling
    "down": drawn("down", (-2, 0), (2, 0), looks=[("female", ("front", "back"))]),
    # asleep on its belly, legs folded under it, chin on the ground, eyes peacefully shut
    "sleep": drawn("sleep", (1, 0), (0, 0), looks=[("female", ("front", "back"))]),
}

SWAPS = {
    "mouth": dict(front=("head", {"shut": "head", "open": "head-2", "grimace": "head-grimace"})),
    "eyes": dict(front=("head2-overlay", {"open": "head2-eyes-open", "closed": "head2-eyes-closed", "squeezed": "head2-eyes-squeezed"})),
}

DRAWINGS = {
    # the Hit's pained face, small hand edits of the art (the pixels from a model's edit of the sprite at rest, kept
    # only where they change the eyes and the mouth): both eyes squeezed shut under a furrowed brow...
    "head2-eyes-squeezed": dict(front=dict(copy=("head2-eyes-open", "front"), pixels=[[-18, -6, 4], [-17, -6, 2], [-16, -6, 2], [-15, -6, 2], [6, -6, 2], [7, -6, 2], [8, -6, 2], [9, -6, 2], [10, -6, 3], [11, -6, 3], [-19, -5, 4], [-18, -5, 2], [-14, -5, 2], [6, -5, 3], [10, -5, 2], [11, -5, 2], [12, -5, 3], [-15, -4, 4], [6, -4, 3], [7, -4, 3], [-20, -3, 4], [-19, -3, 11], [-18, -3, 11], [-17, -3, 3], [-15, -3, 4], [-14, -3, 4], [-13, -3, 3], [3, -3, 2], [4, -3, 4], [6, -3, 3], [7, -3, 3], [8, -3, 3], [9, -3, 1], [10, -3, 11], [11, -3, 11], [-20, -2, 4], [-19, -2, 3], [-17, -2, 11], [-16, -2, 11], [-15, -2, 4], [-14, -2, 4], [-13, -2, 2], [3, -2, 1], [6, -2, 3], [7, -2, 1], [8, -2, 11], [9, -2, 11], [10, -2, 1], [11, -2, 1], [12, -2, 3], [-20, -1, 4], [-19, -1, 4], [-18, -1, 4], [-17, -1, 2], [-16, -1, 11], [-15, -1, 11], [-13, -1, 2], [5, -1, 2], [6, -1, 11], [7, -1, 11], [8, -1, 1], [9, -1, 3], [10, -1, 3], [11, -1, 3], [12, -1, 3], [-20, 0, 4], [-19, 0, 3], [-18, 0, 4], [-17, 0, 4], [-16, 0, 4], [-15, 0, 1], [-14, 0, 11], [-13, 0, 3], [3, 0, 3], [4, 0, 1], [5, 0, 11], [6, 0, 11], [7, 0, 3], [8, 0, 3], [9, 0, 3], [10, 0, 3], [11, 0, 3], [12, 0, 3], [-20, 1, 4], [-19, 1, 4], [-18, 1, 3], [-17, 1, 4], [-16, 1, 4], [-15, 1, 4], [-14, 1, 2], [-13, 1, 11], [4, 1, 11], [6, 1, 3], [7, 1, 3], [8, 1, 3], [9, 1, 3], [10, 1, 3], [11, 1, 3], [12, 1, 3], [-19, 2, 4], [-18, 2, 4], [-17, 2, 4], [-16, 2, 2], [-15, 2, 2], [4, 2, 3], [5, 2, 3], [7, 2, 2], [8, 2, 3], [9, 2, 3], [10, 2, 3], [11, 2, 3], [-22, 3, 3], [-18, 3, 4], [-17, 3, 4], [-16, 3, 4], [7, 3, 3], [8, 3, 3], [9, 3, 3], [10, 3, 3]])),
    # ...and the jaw clenched in a grimace, its teeth bared
    "head-grimace": dict(front=dict(copy=("head", "front"), pixels=[[-15, 5, 3], [-14, 5, 3], [11, 5, 2], [12, 5, 11], [13, 5, 11], [14, 5, 11], [15, 5, 11], [16, 5, 1], [-14, 6, 3], [-13, 6, 3], [-11, 6, 1], [-10, 6, 11], [-9, 6, 11], [-8, 6, 11], [-7, 6, 11], [-6, 6, 1], [-2, 6, 1], [3, 6, 1], [9, 6, 2], [10, 6, 11], [11, 6, 11], [12, 6, 11], [13, 6, 15], [14, 6, 15], [15, 6, 11], [16, 6, 11], [17, 6, 1], [22, 6, 2], [-13, 7, 2], [-11, 7, 3], [-10, 7, 11], [-9, 7, 11], [-8, 7, 15], [-7, 7, 15], [-6, 7, 11], [-5, 7, 11], [-4, 7, 11], [-3, 7, 1], [5, 7, 1], [6, 7, 11], [7, 7, 11], [8, 7, 11], [9, 7, 11], [10, 7, 15], [11, 7, 15], [12, 7, 15], [13, 7, 15], [14, 7, 15], [15, 7, 15], [16, 7, 15], [17, 7, 11], [18, 7, 11], [20, 7, 3], [21, 7, 2], [22, 7, 2], [-12, 8, 2], [-10, 8, 2], [-9, 8, 11], [-8, 8, 11], [-7, 8, 15], [-6, 8, 15], [-5, 8, 15], [-4, 8, 15], [-3, 8, 11], [-2, 8, 11], [-1, 8, 11], [0, 8, 11], [1, 8, 11], [2, 8, 11], [3, 8, 11], [4, 8, 11], [5, 8, 11], [6, 8, 15], [7, 8, 15], [8, 8, 15], [9, 8, 15], [10, 8, 15], [11, 8, 15], [12, 8, 11], [13, 8, 15], [14, 8, 11], [16, 8, 15], [17, 8, 11], [18, 8, 11], [19, 8, 3], [20, 8, 2], [21, 8, 2], [22, 8, 2], [-11, 9, 2], [-10, 9, 2], [-8, 9, 11], [-7, 9, 11], [-6, 9, 15], [-5, 9, 11], [-4, 9, 15], [-3, 9, 15], [-2, 9, 15], [-1, 9, 15], [0, 9, 15], [1, 9, 15], [2, 9, 15], [3, 9, 15], [4, 9, 15], [5, 9, 15], [6, 9, 15], [7, 9, 15], [8, 9, 15], [9, 9, 11], [10, 9, 15], [11, 9, 11], [13, 9, 15], [14, 9, 15], [15, 9, 11], [16, 9, 11], [17, 9, 15], [18, 9, 11], [20, 9, 2], [21, 9, 2], [-10, 10, 2], [-9, 10, 2], [-7, 10, 11], [-6, 10, 15], [-5, 10, 15], [-4, 10, 11], [-3, 10, 15], [-2, 10, 15], [-1, 10, 15], [0, 10, 15], [1, 10, 15], [2, 10, 15], [3, 10, 15], [4, 10, 15], [5, 10, 15], [6, 10, 15], [7, 10, 15], [8, 10, 15], [9, 10, 15], [10, 10, 15], [11, 10, 15], [12, 10, 15], [13, 10, 15], [14, 10, 15], [15, 10, 15], [16, 10, 15], [17, 10, 11], [-8, 11, 2], [-7, 11, 2], [-6, 11, 11], [-5, 11, 11], [-4, 11, 11], [-3, 11, 1], [-2, 11, 1], [-1, 11, 1], [0, 11, 1], [1, 11, 1], [2, 11, 1], [3, 11, 1], [4, 11, 1], [5, 11, 1], [6, 11, 1], [10, 11, 11], [11, 11, 11], [12, 11, 11], [13, 11, 11], [14, 11, 11], [15, 11, 11], [16, 11, 11], [-5, 12, 2], [-4, 12, 2], [-3, 12, 3], [5, 12, 3], [6, 12, 3], [7, 12, 3], [8, 12, 3], [9, 12, 3], [-2, 13, 2], [-1, 13, 2], [0, 13, 2], [1, 13, 2], [2, 13, 2], [3, 13, 2], [4, 13, 2]])),
}

INNER = "seams and wrinkles"
def to(name, colors): return {c: name for c in colors}
# the drawn poses are lit like the art's own drawings (tools/lighting/black2-white2/0003-venusaur.py): its trunk and the
# crown of its flower by region, as there; the lines between petals (one pixel wide, in the darkest petal color) as
# lines; the eyes, the insides of the ears and an open mouth in their own rows; leaf veins as seams
TRUNK = to("trunk", [7, 8])
CROWN = to("flower center", [7, 8, 9, 10])
EYE = {**to("eye (line art)", [7, 5, 6, 12]), 15: "eye (line art)"}
EAR = to("bumpy hide, ear insides", [7, 5, 6])
MOUTH = to("open mouth", [7, 5, 6, 12])
def at(view, pose, *rects, colors):
    return [dict(view=view, drawings=[f"pose-{pose}*"], rect=list(r), colors=colors) for r in rects]
LIGHTING = dict(
    # the inside of a mouth roaring or hanging open: dark, its red and its tongue, wet like the art's own open mouth
    MATERIALS=[dict(name="open mouth", shades=[7, 5, 6, 12], base=1, finish=0.8, body=0)],
    RULES=[
        dict(drawings=["pose-*"], thin_all={7: "outline"}),
        dict(drawings=["pose-*"], interior={1: ([13, 14], INNER)}),
        # ...but a clump of the darkest skin away from the leaves stays skin
        *at("back", "sleep", (21, 50, 7, 5), colors={1: "bumpy hide"}),
        *at("front", "slump", (39, 33, 5, 3), (46, 35, 1, 1), (47, 36, 1, 2), colors={1: "bumpy hide"}),
        *at("front", "fire", (51, 56, 4, 3), colors={1: "bumpy hide"}),
        *at("back", "fire", (39, 57, 2, 1), colors={1: "bumpy hide"}),
        *at("front", "rear", (33, 16, 11, 10), colors=TRUNK), *at("front", "rear", (30, 0, 17, 12), colors=CROWN),
        *at("front", "fire", (33, 16, 10, 10), colors=TRUNK), *at("front", "fire", (29, 1, 16, 11), colors=CROWN),
        *at("front", "slump", (28, 18, 13, 10), colors=TRUNK), *at("front", "slump", (24, 1, 17, 12), colors=CROWN),
        *at("front", "down", (42, 15, 10, 9), colors=TRUNK), *at("front", "down", (44, 1, 14, 9), colors=CROWN),
        *at("front", "sleep", (31, 16, 13, 12), colors=TRUNK), *at("front", "sleep", (29, 0, 17, 12), colors=CROWN),
        *at("back", "rear", (32, 18, 13, 9), colors=TRUNK), *at("back", "rear", (30, 0, 17, 12), colors=CROWN),
        *at("back", "fire", (36, 17, 13, 11), colors=TRUNK), *at("back", "fire", (32, 0, 16, 12), colors=CROWN),
        *at("back", "slump", (47, 20, 13, 9), colors=TRUNK), *at("back", "slump", (52, 3, 16, 12), colors=CROWN),
        *at("back", "down", (52, 16, 8, 8), colors=TRUNK), *at("back", "down", (50, 0, 16, 11), colors=CROWN),
        *at("back", "sleep", (32, 18, 13, 9), colors=TRUNK), *at("back", "sleep", (30, 0, 17, 12), colors=CROWN),
        # faces: eyes, ear insides, open mouths (the teeth stay teeth)
        *at("front", "rear", (12, 32, 4, 6), (32, 32, 7, 6), colors=EYE), *at("front", "rear", (41, 26, 6, 6), colors=EAR),
        *at("front", "rear", (14, 39, 27, 14), colors=MOUTH),
        *at("front", "fire", (13, 41, 6, 6), (37, 38, 8, 7), colors=EYE), *at("front", "fire", (45, 30, 6, 6), (12, 34, 5, 5), colors=EAR),
        *at("front", "fire", (17, 47, 32, 16), colors=MOUTH),
        *at("front", "slump", (39, 37, 7, 7), (7, 41, 4, 5), colors=EAR), *at("front", "slump", (10, 58, 26, 6), colors=MOUTH),
        *at("front", "down", (50, 30, 6, 7), (16, 29, 4, 7), colors=EAR), *at("front", "down", (18, 47, 30, 13), colors=MOUTH),
        *at("front", "sleep", (43, 34, 7, 7), (11, 36, 4, 5), colors=EAR),
        *at("back", "rear", (70, 16, 5, 5), colors=EYE), *at("back", "rear", (71, 24, 8, 8), colors=MOUTH),
        *at("back", "fire", (86, 33, 5, 6), colors=EYE), *at("back", "fire", (82, 26, 4, 6), colors=EAR), *at("back", "fire", (84, 41, 7, 10), colors=MOUTH),
        *at("back", "slump", (55, 41, 7, 6), colors=EAR),
        *at("back", "sleep", (47, 37, 7, 7), (75, 37, 5, 6), colors=EAR),
    ],
)

REST = {}

def pose(f=0, drop=0, legs=1.0, lift=0, head=(0, 0), plant=(0, 0), psy=1.0, tsy=1.0, bloom=0, leaf=0, petal=0, x=0, **swaps):
    """One pose of the art's own parts. f: the whole animal toward the foe. drop: the body lowered onto legs squashed to
    `legs`. lift: forelegs and their feet raised. head, plant: (toward the foe, down) on top of the body's own drop.
    psy: the plant squashed; tsy: the body stretched; bloom: the flower lowered on its trunk; leaf, petal: degrees
    lifted (negative: drooping); x: the whole of it shaken sideways on screen."""
    fore = dict(sy=1.0 if lift else legs, d=-lift)
    return {"all": dict(f=f, x=x), "trunk": dict(d=drop, sy=tsy), "head": dict(f=head[0], d=drop + head[1]),
            "fl": fore, "fr": fore, "hl": dict(sy=legs), "hr": dict(sy=legs), "forefeet": dict(d=-lift),
            "plant": dict(f=plant[0], d=drop + plant[1], sy=psy), "bloom": dict(d=bloom),
            "leaf-l": dict(rot=leaf), "leaf-r": dict(rot=-leaf), "leaf-f": dict(sy=1 - leaf / 100),
            "petals-l": dict(rot=petal), "petals-r": dict(rot=-petal), **swaps}


def body(name, f=0, d=0, sx=1.0, sy=1.0, x=0, back_share=0.6):
    """A drawn whole-body pose, moved along the line to the foe (the back view travels less, to stay in its frame)
    and squashed about the feet; x shakes it sideways on screen."""
    return {"body": name, "all": dict(front=dict(f=f, d=d, sx=sx, sy=sy, x=x), back=dict(f=round(f * back_share), d=d, sx=sx, sy=sy, x=x))}


ROAR = dict(mouth="open")
PAIN = dict(mouth="grimace", eyes="squeezed")
WINCE = dict(eyes="squeezed")
STRAIN = dict(eyes="squeezed")
OUT = dict(eyes="closed")

MOVES = {
    "Attack": dict(length=60, what="Body Slam: sinks back, heaves its front off the ground with a roar, a foreleg raised, then crashes down on the foe so the flower bounces", poses=[
        (0, REST),
        (4, pose(f=-2, drop=2, legs=0.92)),
        (8, pose(f=-4, drop=5, legs=0.8, plant=(0, 1), psy=0.96, leaf=-5, petal=-4)),
        (13, pose(f=-4, drop=6, legs=0.76, plant=(0, 1), psy=0.93, leaf=-8, petal=-6)),
        # heaving its front up (the art's own parts), on the way to the drawn pose
        (17, pose(f=-3, drop=-1, lift=4, head=(0, -3), plant=(-1, -1), tsy=1.05, leaf=6, petal=5, **ROAR)),
        (20, body("rear", f=-3, sx=0.98, sy=1.02)),
        (24, body("rear", f=-3, d=-1)),
        (28, body("rear", f=-1, d=-1)),
        # coming down at the foe: the front still up (the art's parts again), then the crash
        (31, pose(f=5, drop=-1, lift=6, head=(1, -4), plant=(-2, -1), tsy=1.05, leaf=10, petal=8, **ROAR)),
        (34, pose(f=10, drop=7, legs=0.72, head=(2, 1), plant=(1, 3), psy=0.88, bloom=2, leaf=-14, petal=-12, **ROAR)),
        (38, pose(f=10, drop=3, legs=0.88, head=(1, 0), plant=(0, -1), psy=1.04, leaf=8, petal=8)),
        (42, pose(f=8, drop=4, legs=0.84, plant=(0, 1), psy=0.96, leaf=-4, petal=-4)),
        (46, pose(f=4, drop=1, legs=0.95)),
        (50, pose(f=1, drop=2, legs=0.92, leaf=-2)),
        (54, REST)]),
    "Special": dict(length=60, what="Solar Beam: braces, its leaves and petals spreading to drink in the light, straining and trembling as the power gathers, then lunges its head forward with a roar, the flower swung at the foe, and holds against the recoil", poses=[
        (0, REST),
        (3, pose(f=-1, drop=1, legs=0.95, leaf=5, petal=5)),
        (6, pose(f=-2, drop=3, legs=0.88, plant=(0, -1), bloom=-1, leaf=11, petal=9)),
        (9, pose(f=-2, drop=3, legs=0.88, plant=(0, -1), bloom=-1, leaf=13, petal=11, x=1)),
        (11, pose(f=-2, drop=4, legs=0.86, plant=(0, -1), bloom=-2, leaf=12, petal=10, **STRAIN)),
        (13, pose(f=-2, drop=4, legs=0.86, plant=(0, -1), bloom=-2, leaf=14, petal=12, x=1, **STRAIN)),
        (15, pose(f=-2, drop=4, legs=0.86, plant=(0, -2), bloom=-2, leaf=15, petal=13, **STRAIN)),
        (17, pose(f=-2, drop=4, legs=0.86, plant=(0, -2), bloom=-2, leaf=16, petal=14, x=1, **STRAIN)),
        (19, pose(f=-3, drop=5, legs=0.84, plant=(0, -2), bloom=-2, leaf=15, petal=13, **STRAIN)),
        (21, pose(f=-3, drop=5, legs=0.84, plant=(0, -2), bloom=-2, leaf=16, petal=14, x=1, **STRAIN)),
        # the lunge begins: the head and the flower swing forward, the mouth opens
        (23, pose(f=0, drop=3, legs=0.88, head=(2, 0), plant=(2, -1), leaf=6, petal=4, **ROAR)),
        (26, body("fire", f=1, sx=0.98, sy=1.02)),
        (29, body("fire", f=-1, sx=1.02, sy=0.98)),
        (32, body("fire", f=-1)),
        (36, body("fire", f=-2)),
        (40, body("fire", f=-2, sx=1.01, sy=0.99)),
        (44, pose(f=-1, drop=3, legs=0.88, head=(1, 0), plant=(1, 0), leaf=4, petal=3, **ROAR)),
        (48, pose(f=-1, drop=2, legs=0.92, leaf=2, petal=1)),
        (52, pose(drop=1, legs=0.96)),
        (55, REST)]),
    "Hit": dict(length=32, what="is shoved back, the flower whipping, eyes squeezed shut and teeth bared in a grimace", poses=[
        (0, REST),
        (2, pose(f=-3, drop=2, legs=0.92, head=(-2, -2), plant=(3, 0), leaf=10, petal=8, **PAIN)),
        (5, pose(f=-6, drop=4, legs=0.84, head=(-3, -1), plant=(-3, 1), psy=0.95, leaf=14, petal=-8, **PAIN)),
        (9, pose(f=-5, drop=2, legs=0.92, head=(-1, 0), plant=(-4, 0), leaf=-8, petal=-10, **PAIN)),
        (13, pose(f=-6, drop=3, legs=0.88, head=(-2, 0), plant=(1, 1), psy=0.97, leaf=-10, petal=5, **PAIN)),
        (17, pose(f=-4, drop=2, legs=0.92, plant=(-1, 0), leaf=-4, petal=-3, **WINCE)),
        (22, pose(f=-2, drop=1, legs=0.96, **WINCE)),
        (26, pose(f=-1)),
        (28, REST)]),
    "Faint": dict(length=72, what="its eyes shut, it sways, its knees give, then its front legs fold and it slumps forward, the flower tipping over its head; it falls flat on its belly, knocked out, legs sprawled", poses=[
        (0, REST),
        (5, pose(f=-1, drop=1, legs=0.96, head=(-1, 1), plant=(1, 0), **OUT)),
        (11, pose(f=1, drop=2, legs=0.92, head=(1, 2), plant=(-2, 0), leaf=-4, petal=-4, **OUT)),
        (17, pose(f=-1, drop=3, legs=0.88, head=(0, 3), plant=(1, 0), leaf=-6, petal=-6, **OUT)),
        (22, pose(drop=5, legs=0.8, head=(1, 4), plant=(-1, 1), psy=0.97, leaf=-8, petal=-8, **OUT)),
        # the drawn slump starts no taller than the sagging art, and sinks on
        (26, body("slump", sx=1.02, sy=0.97)),
        (32, body("slump", f=1, d=1, sx=1.04, sy=0.93)),
        (36, body("down", f=2, sx=1.04, sy=0.86)),
        (39, body("down", f=2, d=-1)),
        (42, body("down", f=2, sx=1.02, sy=0.96)),
        (45, body("down", f=2))]),
    # breathing: the whole sleeping body sinks a little and rises again, in held steps
    "Sleep": dict(length=96, loop=True, what="asleep on its belly, legs folded and chin on the ground, eyes shut, breathing slowly", poses=[
        (0, body("sleep")),
        (16, body("sleep", sy=0.99)),
        (28, body("sleep", sy=0.98)),
        (40, body("sleep", sx=1.01, sy=0.97)),
        (58, body("sleep", sy=0.98)),
        (70, body("sleep", sy=0.99)),
        (84, body("sleep"))]),
}
