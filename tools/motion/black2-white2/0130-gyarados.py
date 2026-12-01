SPRITE = "black2-white2/0130-gyarados.spu"
# Gyarados: a floating sea serpent, head low in front and the body arching up behind it.
#   Attack:  rears its head back, strikes forward and bites, draws back (the art's own parts).
#   Special: Hyper Beam: draws its head back and springs up tall from its coils, jaws gaping (drawn); leans back
#            gathering power, shuddering; swings forward (the drawing tipped toward the foe, in two steps) into a lunge
#            with its jaws wide open, holds it as long as a beam would play, recoiling a little, and eases back; no beam.
#   Hit:     its head knocked back with its eyes shut, the shock running down its body (the art's own parts).
#   Faint:   its eyes shut, it flinches and rears up with a last roar, its body gives way and it sags, falls out
#            of the air with its head on the ground (drawn), then lies limp along the ground, tongue lolling (drawn).
#   Sleep:   coiled up on the ground like a sleeping snake, its head resting on its coils, mouth shut, breathing.
# The rearing, falling, lying and sleeping poses are whole-body drawings (POSES), drawn by tools/pose.py from the
# sprite itself and snapped to its pixels and colors; the moves into and out of them use the art's own parts.
#
# The body is a chain from the tail end to the head: each piece follows the one behind it, so a
# small push on every joint adds up to a big move of the head and no joint ever opens far.
import os

GROUPS = {
    "s5": dict(front=["karada05"], back=["body-2", "body"], pivot=dict(front=(48, -47), back=(-15, -53))),
    "tail": dict(front=["o"], back=["o"], pivot=dict(front=(45, -59), back=(-34, -34)), parent="s5"),
    "s4": dict(front=["karada04"], back=["body-3"], pivot=dict(front=(39, -42), back=(-16, -52)), parent="s5"),
    "s3": dict(front=["karada03"], back=["body-4", "body-5"], pivot=dict(front=(22, -55), back=(-10, -34)), parent="s4"),
    "s2": dict(front=["karada02"], back=["body-6"], pivot=dict(front=(10, -64), back=(8, -36)), parent="s3"),
    "s1": dict(front=["karada01"], back=["body-7"], pivot=dict(front=(0, -56), back=(9, -50)), parent="s2"),
    "head": dict(front=["atama", "mimi01", "mimi02", "ago"], back=["atama", "ago", "hire", "hige-r", "hige-l"],
                 pivot=dict(front=(-3, -42), back=(22, -58)), parent="s1"),
    "jaw": dict(front=["ago"], back=["ago"], pivot=dict(front=(1, -23), back=(21, -42)), parent="head"),
    "fin-near": dict(front=["mimi01"], back=["hire"], pivot=dict(front=(-13, -25), back=(27, -47)), parent="head"),
    "fin-far": dict(front=["mimi02"], back=[], pivot=dict(front=(11, -36)), parent="head"),
    "wr": dict(front=[], back=["hige-r"], pivot=dict(back=(25, -39)), parent="head"),
    "wl": dict(front=[], back=["hige-l"], pivot=dict(back=(17, -37)), parent="head"),
}
# the drawn whole-body pose turns about its base: the reared-up pose leans back to gather and swings forward to strike
GROUPS["drawn"] = dict(front=["pose"], back=["pose"], pivot=dict(front=(12, -6), back=(0, -8)))
# the back view shows no eyes
SWAPS = {"eyes": dict(front=("atama-overlay", {"open": "atama-eyes-open", "closed": "atama-eyes-closed"}))}

# The drawn poses. Each sits with its bottom middle where the art's lowest point is at rest (6 pixels above the
# floor in front, 8 behind: it floats), moved by `at`: the fallen, lying and sleeping poses lie on the floor.
P = "poses/0130-gyarados/"
def views(name, **more):
    """A pose drawn front and back, with the female's version of each (her barbels are white, as on the art)."""
    return dict(front=P + f"{name}-front.png", back=P + f"{name}-back.png",
                looks={"female": dict(front=P + f"{name}-front-female.png", back=P + f"{name}-back-female.png"),
                       **more.pop("looks", {})}, **more)
POSES = {
    # the Special's gathering: reared up tall from its coils, its jaws gaping (its eyes shut in the eyes-closed look)
    "rear": views("rear", at=dict(front=(0, 0), back=(0, 0)), looks={"eyes-closed": dict(front=P + "rear-front-eyes-closed.png")}),
    # falling out of the air: its head down on the ground, the body still sagging in an arch, eyes shut
    "slump": views("slump", at=dict(front=(0, 4), back=(0, 6))),
    # knocked out: lying limp along the ground, head down, eye shut, the jaws slack and the tongue lolling
    "down": views("down", at=dict(front=(4, 6), back=(0, 8))),
    # asleep, coiled on the ground, its head resting on its coils, mouth shut, its barbels hanging over its coils
    "sleep": views("sleep", at=dict(front=(0, 6), back=(0, 8))),
}

# ---------------------------------------------------------------- lighting the drawn poses
# The lighting file (tools/lighting/black2-white2/0130-gyarados.py) decides some things by drawing: the fin rays,
# the jaw rim, the fangs, the eyes, the flank ovals. The same for each pose drawing (rect: the PNG's own pixels).
SPOT, JAW, TEETH, EYE, INNER = "fish skin, flank spots", "fish skin, jaw", "claws and teeth", "eye (line art)", "seams and wrinkles"
MALE, FEMALE = "fish skin, barbels", "fish skin, barbels (female)"
def to(name, colors): return {c: name for c in colors}
PAL = ['#7bd6ad', '#191919', '#194273', '#196394', '#218cad', '#42b5ef', '#7bd6ef', '#737b7b', '#d6def7', '#f7f7f7',
       '#6b1921', '#bd3163', '#ef6342', '#5a4221', '#ceb57b', '#f7e6ad']
_HERE = os.path.dirname(os.path.abspath(__file__))


def _grid(png):
    """A pose drawing as {(x, y): palette number}."""
    from PIL import Image
    index = {tuple(int(c[i:i + 2], 16) for i in (1, 3, 5)): n for n, c in enumerate(PAL)}
    im = Image.open(os.path.join(_HERE, png)).convert("RGBA")
    return {(x, y): index[im.getpixel((x, y))[:3]] for y in range(im.height) for x in range(im.width) if im.getpixel((x, y))[3] > 127}


def spots(name, view):
    """The cream ovals along the flanks, as on the art (its MARKS): a small cream patch with blue skin around it
    and no belly line, fin or edge of the sprite next to it. One rule per pixel."""
    g = _grid(POSES[name][view]); seen = set(); out = []
    for p, c in g.items():
        if c not in (14, 15) or p in seen: continue
        reg, st = [], [p]; seen.add(p)
        while st:
            x, y = st.pop(); reg.append((x, y))
            for q in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                if q not in seen and g.get(q) in (14, 15): seen.add(q); st.append(q)
        rs = set(reg)
        around = [g.get(q) for x, y in reg for q in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)) if q not in rs]
        if len(reg) <= 24 and all(v in (1, 2, 3, 4, 5, 6) for v in around) and any(v in (2, 3, 4, 5, 6) for v in around):
            out += [dict(view=view, drawings=[f"pose-{name}*"], rect=[x, y, 1, 1], colors=to(SPOT, [14, 15])) for x, y in reg]
    return out


def barbels(name, view):
    """The barbels: the pixels her version whitens. Blue on his drawings, white on hers, each its own row (the art's)."""
    p = POSES[name]; fem = p["looks"]["female"].get(view)
    if not fem: return []
    a, b = _grid(p[view]), _grid(fem)
    pts = sorted(q for q in a if a[q] != b.get(q))
    his = [f"pose-{name}"] + [f"pose-{name}-{look}" for look in p["looks"] if look != "female"]
    return [dict(view=view, drawings=his, rect=[x, y, 1, 1], colors=to(MALE, [2, 3, 4, 5, 6])) for x, y in pts] + \
           [dict(view=view, drawings=[f"pose-{name}-female"], rect=[x, y, 1, 1], colors=to(FEMALE, [7, 8, 9])) for x, y in pts]


def lids(drawings, points):
    """A shut eye's lid line: a line inside the skin, as the art's closed eyes are."""
    return [dict(view="front", drawings=drawings, rect=[x, y, 1, 1], colors={1: INNER}) for x, y in points]


def mouth(name, view, jaw=None, teeth=(), eyes=()):
    """The cream rim of its jaws (jaw: a rect), its fangs and its eyes (rects)."""
    d = [f"pose-{name}*"]
    return ([dict(view=view, drawings=d, rect=jaw, colors=to(JAW, [13, 14, 15]))] if jaw else []) + \
           [dict(view=view, drawings=d, rect=r, colors=to(TEETH, [7, 8, 9])) for r in teeth] + \
           [dict(view=view, drawings=d, rect=r, colors=to(EYE, [8, 9, 10, 11, 12])) for r in eyes]


LIGHTING = dict(RULES=[
    # fin rays: gray lines wholly inside the white webbing; the dark inside of an open mouth
    dict(drawings=["pose-*"], interior={7: ([8, 9], INNER)}),
    dict(drawings=["pose-*"], interior={1: ([10, 11, 12], "mouth, dark inside")}),
    *[r for n in POSES for v in ("front", "back") for r in spots(n, v)],
    *[r for n in POSES for v in ("front", "back") for r in barbels(n, v)],
    *mouth("rear", "front", jaw=[7, 24, 18, 21], teeth=[[9, 27, 9, 2], [11, 40, 8, 2]], eyes=[[10, 20, 13, 3]]),
    *mouth("slump", "front", jaw=[16, 50, 19, 17], teeth=[[16, 53, 18, 12]]),
    *mouth("down", "front", jaw=[13, 36, 23, 22], teeth=[[16, 38, 18, 17]]),
    *mouth("sleep", "front", jaw=[13, 34, 17, 10], teeth=[[15, 38, 10, 2]]),
    # from behind: the rim of the jaws where the head shows it
    *mouth("rear", "back", jaw=[54, 25, 18, 20], teeth=[[64, 39, 5, 4]]),
    *mouth("slump", "back", jaw=[72, 59, 20, 7]),
    *mouth("down", "back", jaw=[83, 53, 21, 7], teeth=[[90, 56, 11, 3]]),
    *mouth("sleep", "back", jaw=[69, 32, 10, 14], teeth=[[71, 42, 3, 2]]),
    *lids(["pose-rear-eyes-closed"], [(20, 20), (21, 20), (18, 21), (19, 21), (11, 21)]),
    *lids(["pose-down*"], [(22, 32), (23, 32), (21, 33), (22, 33), (20, 34), (21, 34)]),
])

# ---------------------------------------------------------------- moves
CHAIN = ("s4", "s3", "s2", "s1", "head")
def body(*steps, turn=0, **more):
    """(f, d) for each joint from the tail end up to the head; `turn` tips the head."""
    steps = ((0, 0),) * (len(CHAIN) - len(steps)) + steps
    pose = {name: dict(f=f, d=d) for name, (f, d) in zip(CHAIN, steps) if f or d}
    if turn: pose.setdefault("head", {})["turn"] = turn
    pose.update(more); return pose
def jaw(d): return {"jaw": dict(d=d)}
def fins(a): return {"fin-near": dict(turn=a), "fin-far": dict(turn=a)}
def whisk(a): return {"wr": dict(turn=a), "wl": dict(turn=a)}
def tail(a): return {"tail": dict(turn=a)}
def whole(f=0, d=0): return {"all": dict(f=f, d=d)}
def drawn(name, f=0, d=0, sx=1.0, sy=1.0, back_share=0.6):
    """A drawn whole-body pose, moved along the line to the foe (the back view travels less) and squashed about the floor."""
    return {"body": name, "all": dict(front=dict(f=f, d=d, sx=sx, sy=sy), back=dict(f=round(f * back_share), d=d, sx=sx, sy=sy))}
REST = {}
SHUT = {"eyes": "closed"}
# the Special's reared-up drawing, leaning toward the foe by `turn` degrees about its base (negative: back), squashed
def rear(turn=0, x=0, sx=1.0, sy=1.0):
    return {**drawn("rear", sx=sx, sy=sy), "drawn": dict(turn=turn, x=x)}
# the lunge of the Special: the neck thrown out at the foe, the head tipped down to it, the jaws dropped wide
def lunge(f=2, head=0, jawd=3, d=0, **more):
    return {**body((1, 0), (2, 0), (3, 0), (3, 1), (5 + head, 2), turn=8, **jaw(jawd), **tail(-20), **fins(22), **whisk(32)),
            **whole(f, d), **more}

MOVES = {
    "Attack": dict(length=52, what="rears its head back, strikes forward and bites, draws back", poses=[
        (0, REST),
        (3, body((-1, -1), (-1, -1), (-1, -1), **jaw(-1), **tail(6))),
        (7, body((-1, -1), (-1, -2), (-2, -2), (-2, -2), turn=-8, **jaw(-2), **tail(14), **fins(-12), **whisk(-10))),
        (13, body((-1, 0), (-1, -1), (-2, -2), (-3, -3), (-3, -2), turn=-10, **jaw(-2), **tail(18), **fins(-16), **whisk(-14))),
        (17, body((1, 0), (2, 0), (3, 0), **jaw(1), **tail(-8), **fins(10), **whisk(15))),
        (20, body((1, 0), (2, 0), (3, 0), (3, 1), (5, 1), turn=8, **jaw(3), **tail(-22), **fins(20), **whisk(30))),
        (23, body((1, 0), (2, 0), (3, 0), (3, 1), (5, 2), turn=5, **jaw(-3), **tail(-12), **fins(8), **whisk(12))),
        (29, body((1, 0), (2, 0), (3, 0), (3, 1), (4, 1), turn=3, **jaw(-3), **tail(-6), **whisk(-6))),
        (33, body((1, 0), (2, 0), (2, 0), **jaw(-1), **tail(6), **whisk(-12))),
        (38, body((1, 0), (1, 0), **tail(3), **whisk(-5))),
        (42, body((-1, -1), turn=-3)),
        (46, REST)]),
    "Special": dict(length=70, what="Hyper Beam: draws its head back and springs up tall, jaws gaping; leans back gathering power and shudders; swings forward into a lunge, jaws wide open, holds it recoiling as long as a beam would play, and eases back", poses=[
        (0, REST),
        # draws back, coiling to spring up
        (3, body((-1, -1), (-1, -1), (-1, -2), (-2, -2), turn=-6, **jaw(-1), **tail(8), **fins(-10), **whisk(-8))),
        (6, body((-1, 0), (-1, -1), (-2, -2), (-3, -3), (-3, -2), turn=-10, **jaw(-2), **tail(16), **fins(-16), **whisk(-14))),
        # springs up: low and wide, stretched tall, then reared up
        (9, rear(sx=1.05, sy=0.88)),
        (11, rear(sx=0.98, sy=1.04)),
        (14, rear()),
        # gathers: leans back, swelling, and shudders
        (18, rear(-5)),
        (22, rear(-10, sy=1.02)),
        (26, rear(-10, x=1, sy=1.02)),
        (28, rear(-10, x=-1, sy=1.02)),
        (30, rear(-10, x=1, sy=1.02)),
        # swings forward and down, then lunges, jaws wide
        (32, rear(12)),
        (34, rear(24)),
        (36, lunge(f=3)),
        (38, lunge(f=2, head=-1)),
        (41, lunge(f=1, head=-1)),
        (44, lunge(f=2, head=-1, d=-1)),
        (47, lunge(f=1, head=-1)),
        (50, lunge(f=2, head=-1, d=-1)),
        (53, lunge(f=1, head=-1)),
        # eases back to rest
        (56, body((1, 0), (2, 0), (2, 0), (2, 0), (3, 1), turn=4, **jaw(1), **tail(-10), **fins(10), **whisk(12))),
        (60, body((1, 0), (1, 0), (1, 0), (1, 0), (1, 0), turn=2, **tail(-2), **fins(4))),
        (64, body((0, 0), (0, 0), (0, 0), (-1, 0), turn=-1, **tail(3), **whisk(-4))),
        (67, REST)]),
    "Hit": dict(length=30, what="head knocked back with its eyes shut, the shock running down its body", poses=[
        (0, REST),
        (2, body((-1, 0), (-1, 0), (-2, -1), (-3, -1), turn=-8, **SHUT, **jaw(-2), **tail(-14), **fins(18), **whisk(-25))),
        (5, body((-1, 0), (-2, 0), (-2, -1), (-3, -1), (-5, -2), turn=-12, **SHUT, **jaw(-3), **tail(-22), **fins(26), **whisk(-38))),
        (9, body((-1, 0), (-2, -1), (-3, -1), turn=-6, **SHUT, **jaw(-2), **tail(-8), **fins(10), **whisk(-15))),
        (13, body((-1, 0), (-2, 0), (-2, -1), (-3, -1), turn=-9, **SHUT, **jaw(-3), **tail(-14), **fins(16), **whisk(-24))),
        (18, body((-1, 0), (-2, 0), turn=-3, **SHUT, **jaw(-1), **tail(6), **whisk(8))),
        (22, body((-1, 0), **tail(2))),
        (26, REST)]),
    "Faint": dict(length=72, what="its eyes shut, it flinches and rears up with a last roar, sags, falls out of the air with its head on the ground, and lies limp along the ground, tongue lolling", poses=[
        (0, REST),
        (4, body((-1, 0), (-2, -1), (-2, -1), turn=-6, **SHUT, **jaw(-2), **tail(-10), **whisk(-15))),
        (9, body((0, -1), (-1, -2), (-1, -2), (-1, -3), turn=-10, **SHUT, **jaw(3), **tail(12), **fins(15), **whisk(-20))),
        (14, body((0, -1), (-1, -2), (-1, -3), (-2, -3), turn=-12, **SHUT, **jaw(3), **tail(16), **fins(20), **whisk(-25))),
        # the body gives way: the arch sags and the head drops
        (19, body((0, 1), (0, 1), (1, 1), (1, 2), (1, 2), turn=6, **SHUT, **jaw(1), **tail(-12), **fins(-16), **whisk(16), **whole(0, 1))),
        (23, drawn("slump", sx=1.02, sy=0.97)),
        (27, drawn("slump", d=2, sx=1.03, sy=0.94)),
        (31, drawn("down", sx=1.04, sy=0.86)),
        (34, drawn("down", d=-1)),
        (37, drawn("down", sx=1.02, sy=0.96)),
        (40, drawn("down"))]),
    "Sleep": dict(length=96, loop=True, what="coiled up asleep on the ground, its head resting on its coils, breathing slowly", poses=[
        (0, drawn("sleep")),
        (20, drawn("sleep", sy=0.985)),
        (34, drawn("sleep", sy=0.97)),
        (58, drawn("sleep", sy=0.985)),
        (74, drawn("sleep"))]),
}
