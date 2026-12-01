SPRITE = "black2-white2/0012-butterfree.spu"
# Butterfree: a butterfly that hovers on two pairs of white wings.
#   Attack (Tackle):  it rises back with its wings drawn up, then dives head first into the foe, its wings swept back,
#                     and flutters back.
#   Special:          it draws back and its wings beat fast, trembling as the power gathers, then it flings it at the foe
#                     with one great beat, a wing swept out at the foe and its mouth open, and holds it, pushed back a
#                     little. Pokédex (Red/Blue): "In battle, it flaps its wings at high speed to release highly toxic
#                     dust into the air." The game draws the dust, the beam or the wind.
#   Hit:              knocked back with its wings crumpled and its mouth open, then flaps upright (the art's own parts,
#                     kept from the filed motion; the open mouth is new).
#   Faint:            its wings falter and it sinks; they sag, give out and droop limp, it drops, and it lies knocked
#                     out on the ground, its wings flopped open, its mouth open.
#   Sleep:            settled on the ground, its wings folded together over its back like a resting butterfly's, its
#                     head bowed and its antennae drooping, breathing slowly.
# Its compound eyes have no lids: the sprite's own "eyes closed" look draws them open, so they stay open here too.
# The dive, the beat, the drooping, the knocked-out and the resting poses are whole-body drawings (POSES), drawn by
# tools/pose.py from the sprite itself and snapped to its pixels and colors; the female look has its own version of
# each, with the dark patches on its lower wings. The moves into and out of them use the art's own parts.
import os
from PIL import Image

PIVOT = dict(front=(0, -40), back=(1, -38))
GROUPS = {
    # the back view hangs every part on "whole-sprite": moving that one part moves the body there
    "whole": dict(front=[], back=["whole-sprite"], pivot=dict(front=(0, -40), back=(1, -38))),
    # each wing closes toward the body about its root, as the Idle's flap does
    "wl": dict(front=["hane"], back=["l-wings01", "l-wings012"], pivot=dict(front=(-2, -41), back=(-2, -37))),
    "wr": dict(front=["hane02"], back=["r-wings01", "r-wings012"], pivot=dict(front=(2, -37), back=(3, -39))),
    "ant-l": dict(front=["tuno01"], back=["parts01"], pivot=dict(front=(1, -49), back=(-1, -48))),
    "ant-r": dict(front=["tuno02"], back=["parts02"], pivot=dict(front=(3, -47), back=(3, -48))),
    # a drawn pose on the ground squashes about the floor (the art's own squash is about the body, in the air)
    "ground": dict(front=["pose"], back=["pose"], pivot=dict(front=(-2, 0), back=(2, 0))),
}
SWAPS = {"eyes": dict(front=("atama-overlay", {"open": "atama-eyes-open", "closed": "atama-eyes-closed"})),
         "mouth": dict(front=("kuti", {"shut": "kuti", "open": "kuti-ouch"}))}

P = "poses/0012-butterfree/"
def pose(name, front_at, back_at):
    return dict(front=f"{P}{name}-front.png", back=f"{P}{name}-back.png", at=dict(front=front_at, back=back_at),
                looks={"female": dict(front=f"{P}{name}-front-female.png", back=f"{P}{name}-back-female.png")})
# `at`: the dive and the drooping body sit where the body is at rest, the beat keeps the head exactly where it is;
# the knocked-out and the resting poses lie on the floor
POSES = {
    "dive": pose("dive", (0, -1), (-1, 1)),            # head first at the foe, wings swept back
    "release": pose("release", (1, 2), (2, 1)),        # the great beat: a wing swept out at the foe, mouth open
    "slump": pose("slump", (3, 0), (-5, 2)),           # fainting in the air: wings limp and drooping
    "down": pose("down", (8, 18), (0, 16)),            # knocked out on the ground, wings flopped open
    "sleep": pose("sleep", (0, 18), (2, 16)),          # resting on the ground, wings folded over its back
}

def pic(text, x, y):
    """A picture written one character per pixel: '.' empty, 1-9, and a-f for colors 10-15."""
    rows = [" ".join("." if c == "." else str(int(c, 16)) for c in line.strip()) for line in text.strip().split("\n")]
    return dict(rows=rows, x=x, y=y)
DRAWINGS = {
    # the snout with its mouth open in a cry (the Hit): the navy mouth line under the snout opens into a dark mouth
    # between the two fangs (dark in every look: the eyes' reds turn green in the shiny one)
    "kuti-ouch": dict(front=pic("""
    ........
    .5652...
    .66661..
    .166651.
    .eff551.
    .1ffe1..
    ..11....
    """, -3, -3)),
}

# ---------------------------------------------------------------------------------------------------------------
# Lighting the drawn poses as the lighting file lights the art (tools/lighting/black2-white2/0012-butterfree.py):
# on a wing, navy is its black markings and the purples are lines on it; on the body they are the body's shades; on
# the hands and feet navy is their shell and dark purple their outline; an antenna is outline. Which is which is
# worked out from each drawing (the colors around every pixel) and written as rules for rows of pixels.
PAL = ['#638c6b', '#313152', '#5a4a73', '#7363ad', '#8484bd', '#527bc5', '#6bbdce', '#63313a', '#de3131', '#e66384',
       '#ff9cb5', '#8c84ad', '#9c9cb5', '#bdbde6', '#efefff', '#000000']
_IDX = {tuple(int(c[i:i + 2], 16) for i in (1, 3, 5)): n for n, c in enumerate(PAL) if n}
HERE = os.path.dirname(os.path.abspath(__file__))
WINGC, LIMB, EYE = {12, 13, 14}, {5, 6}, {7, 8, 9, 10}
INNER, MARK, BODY, SHELL = "seams and wrinkles", "butterfly wing, black markings", "insect body", "insect shell, hands and feet"
KINDS = {"wing": {1: MARK, 2: INNER, 3: INNER, 4: INNER}, "body": {1: BODY, 2: BODY, 3: BODY, 4: BODY},
         "limb": {1: SHELL, 2: "outline"}, "antenna": {1: "outline", 2: "outline", 3: "outline", 4: "outline"},
         "fang": {13: "claws and teeth", 14: "claws and teeth"}, "spot": {2: "butterfly wing, female spots"}}


def _grid(png):
    im = Image.open(os.path.join(HERE, png)).convert("RGBA")
    return [[_IDX.get(im.getpixel((x, y))[:3]) if im.getpixel((x, y))[3] > 127 else None for x in range(im.width)]
            for y in range(im.height)]


def _kinds(g):
    """{(x, y): kind} for every navy or purple pixel (and the fangs), by the colors around it."""
    h, w = len(g), len(g[0])
    def n(x, y, r, colors):
        return sum(1 for q in range(max(0, y - r), min(h, y + r + 1)) for p in range(max(0, x - r), min(w, x + r + 1)) if g[q][p] in colors)
    def solid3(x, y):      # body purple: a 3 touching no wing color (a wing's purple rim touches its white)
        return sum(1 for q in range(max(0, y - 2), min(h, y + 3)) for p in range(max(0, x - 2), min(w, x + 3))
                   if g[q][p] == 3 and not n(p, q, 1, WINGC))
    kind = {}
    for y in range(h):
        for x in range(w):
            c = g[y][x]
            if c in (13, 14) and n(x, y, 1, LIMB) and n(x, y, 1, WINGC) <= 1:
                kind[(x, y)] = "fang"; continue
            if c not in (1, 2, 3, 4): continue
            nw, nb = n(x, y, 2, WINGC), solid3(x, y) + n(x, y, 2, LIMB | EYE)
            if n(x, y, 1, LIMB) and c in (1, 2) and not n(x, y, 1, WINGC): kind[(x, y)] = "limb"
            elif n(x, y, 2, set(range(1, 15))) <= 6 and not nw: kind[(x, y)] = "antenna"
            else: kind[(x, y)] = "wing" if nw > nb else "body"
    for _ in range(2):     # a pixel most of whose neighbours are the other kind takes it
        new = dict(kind)
        for (x, y), k in kind.items():
            if k not in ("wing", "body"): continue
            votes = [kind.get((x + dx, y + dy)) for dy in (-1, 0, 1) for dx in (-1, 0, 1) if dx or dy]
            other = "body" if k == "wing" else "wing"
            if votes.count(other) >= 6: new[(x, y)] = other
        kind = new
    seen = set()           # the body is one or two big blobs: a small patch called body elsewhere is a wing's rim
    for start, k in list(kind.items()):
        if k != "body" or start in seen: continue
        comp, st = [], [start]; seen.add(start)
        while st:
            x, y = st.pop(); comp.append((x, y))
            for q in [(x + dx, y + dy) for dy in (-1, 0, 1) for dx in (-1, 0, 1)]:
                if q not in seen and kind.get(q) == "body": seen.add(q); st.append(q)
        if len(comp) < 25:
            for q in comp: kind[q] = "wing"
    return kind


def _rects(points):
    """Pixels as rectangles: runs along each row, stacked where the next row has the same run."""
    rows = {}
    for x, y in sorted(points, key=lambda p: (p[1], p[0])):
        r = rows.setdefault(y, [])
        if r and r[-1][1] == x: r[-1][1] = x + 1
        else: r.append([x, x + 1])
    out, open_ = [], {}
    for y in sorted(rows):
        now = {}
        for a, b in rows[y]:
            if (a, b) in open_ and open_[(a, b)][1] + open_[(a, b)][3] == y: open_[(a, b)][3] += 1; now[(a, b)] = open_[(a, b)]
            else: now[(a, b)] = [a, y, b - a, 1]; out.append(now[(a, b)])
        open_ = now
    return out


def _pose_rules():
    rules = []
    for name, p in POSES.items():
        for view in ("front", "back"):
            base = _grid(p[view]); kind = _kinds(base)
            both = [f"pose-{name}", f"pose-{name}-female"]
            for k in ("wing", "body", "limb", "antenna", "fang"):
                for r in _rects([q for q, kd in kind.items() if kd == k]):
                    rules.append(dict(view=view, drawings=both, rect=r, colors=KINDS[k]))
            female = _grid(p["looks"]["female"][view])
            spot = [(x, y) for y, row in enumerate(female) for x, c in enumerate(row) if c != base[y][x]]
            for r in _rects(spot):
                rules.append(dict(view=view, drawings=[f"pose-{name}-female"], rect=r, colors=KINDS["spot"]))
    # the open mouth of the beat, drawn dark (black and navy) between its two fangs: line, as a mouth drawn black is
    rules.append(dict(view="front", drawings=["pose-release*"], rect=[33, 29, 6, 3], colors={15: "outline", 1: "outline", 14: "claws and teeth"}))
    return rules


LIGHTING = dict(
    RULES=[*_pose_rules(),
           # the open mouth of the Hit: the snout's navy is its shell, the dark mouth line, the fangs
           dict(drawings=["kuti-ouch"], colors={1: SHELL, 2: "outline", 14: "claws and teeth"})],
)

REST = {}
SHUT = {"eyes": "closed"}       # the art's own closed eyes (drawn open: compound eyes)
OUCH = {"mouth": "open"}
def body(**kw): return {"all": dict(front=kw, back={}), "whole": dict(front={}, back=kw)}
def wings(s): return {"wl": dict(sx=s), "wr": dict(sx=s)}
def ant(a): return {"ant-l": dict(turn=a), "ant-r": dict(turn=a)}
def sag(a, back):
    """Both wings open and sagging: each turned about its root so its tip drops `a` degrees (`back` in the back
    view, where the wings stand farther from the body)."""
    return {"wl": dict(front=dict(rot=-a), back=dict(rot=-back)), "wr": dict(front=dict(rot=a), back=dict(rot=back))}
def drawn(name, f=0, d=0, sx=1.0, sy=1.0, x=0, back_share=0.6):
    """A drawn pose in the air, moved along the line to the foe (the back view travels less) and squashed about
    the body."""
    return {"body": name, "all": dict(front=dict(f=f, d=d, sx=sx, sy=sy, x=x), back=dict(f=round(f * back_share), d=d, sx=sx, sy=sy, x=x))}
def ground(name, x=0, sx=1.0, sy=1.0, d=0):
    """A drawn pose on the floor, squashed about the floor; x pixels toward the foe (level, so it stays on the floor)."""
    return {"body": name, "all": dict(front=dict(x=-x, d=d), back=dict(x=x, d=d)), "ground": dict(sx=sx, sy=sy)}

MOVES = {
    "Attack": dict(length=46, what="Tackle: rises back with its wings drawn up, dives head first into the foe, flutters back", poses=[
        (0, REST),
        (3, {**body(f=-2, d=-2), **wings(0.75)}),
        (6, {**body(f=-5, d=-5), **wings(0.5), **ant(-10)}),
        (10, {**body(f=-6, d=-7), **wings(0.85), **ant(-15)}),
        (13, {**body(f=-6, d=-6), **wings(0.45), **ant(-20)}),
        (16, drawn("dive", f=1, d=-3)),
        (19, drawn("dive", f=8, d=0)),
        (22, drawn("dive", f=13, d=2, sx=0.96, sy=1.03)),
        (25, drawn("dive", f=12, d=2)),
        (28, {**body(f=10, d=1), **wings(0.55), **ant(10)}),
        (31, {**body(f=7, d=-1), **wings(1.0)}),
        (34, {**body(f=4, d=-2), **wings(0.7)}),
        (37, {**body(f=2, d=-1), **wings(1.0)}),
        (40, {**body(f=1), **wings(0.75)}),
        (43, REST)]),
    "Special": dict(length=50, what="its wings beat fast as it gathers power, trembling, then it flings it at the foe with one great beat and holds it", poses=[
        (0, REST),
        (3, {**body(f=-1, d=-1), **wings(0.7), **ant(-10)}),
        (5, {**body(f=-2, d=-3), **wings(0.45), **ant(-18)}),
        (7, {**body(f=-2, d=-3, x=1), **wings(0.75), **ant(-18)}),
        (9, {**body(f=-2, d=-3), **wings(0.45), **ant(-20)}),
        (11, {**body(f=-2, d=-4, x=1), **wings(0.75), **ant(-20)}),
        (13, {**body(f=-3, d=-4), **wings(0.45), **ant(-22)}),
        (15, {**body(f=-3, d=-4, x=1), **wings(0.75), **ant(-22)}),
        (17, {**body(f=-3, d=-4), **wings(0.4), **ant(-25)}),
        (20, {**body(f=-3, d=-5), **wings(0.35), **ant(-25)}),
        (22, {**body(f=-1, d=-2), **wings(0.85), **ant(-10)}),
        (24, drawn("release", f=2)),
        (27, drawn("release", f=1)),
        (31, drawn("release", f=0)),
        (35, drawn("release", f=-1)),
        (40, {**body(f=-1), **wings(0.7), **ant(5)}),
        (43, {**body(f=0, d=-1), **wings(0.95)}),
        (46, REST)]),
    # kept from the filed motion, with the mouth opened in a cry (its compound eyes cannot shut)
    "Hit": dict(length=30, what="is knocked back with its wings crumpled and its mouth open, then flaps upright", poses=[
        (0, REST),
        (2, {**body(f=-5, d=-2), **wings(0.6), **ant(-25), **SHUT, **OUCH}),
        (5, {**body(f=-8, d=-3), **wings(0.5), **ant(-35), **SHUT, **OUCH}),
        (9, {**body(f=-7, d=-1), **wings(0.8), **ant(-20), **SHUT, **OUCH}),
        (13, {**body(f=-6, d=1), **wings(0.55), **ant(-28), **SHUT, **OUCH}),
        (17, {**body(f=-4, d=0), **wings(0.9), **ant(-12)}),
        (21, {**body(f=-2, d=-1), **wings(0.65)}),
        (25, REST)]),
    "Faint": dict(length=72, what="its wings falter and it sinks, they sag and give out, it drops and lies knocked out on the ground", poses=[
        (0, REST),
        (4, {**body(d=1), **wings(0.7), **ant(-8)}),
        (9, {**body(d=-1), **wings(0.95), **ant(-12)}),
        (14, {**body(d=3), **wings(0.6), **ant(-16)}),
        (19, {**body(d=2), **wings(0.85), **ant(-20)}),
        (24, {**body(d=6), **wings(0.55), **ant(-24)}),
        (26, {**body(d=6), **sag(12, 8), **ant(-24)}),
        (29, drawn("slump", d=5)),
        (32, drawn("slump", f=1, d=7)),
        (35, drawn("slump", f=1, d=11)),
        (37, drawn("slump", f=2, d=14)),
        (39, ground("down", x=2, sx=1.05, sy=0.84)),
        (42, ground("down", x=2, d=-1)),
        (45, ground("down", x=2, sx=1.02, sy=0.95)),
        (48, ground("down", x=2))]),
    # breathing: the resting body sinks a pixel and rises again, in held steps
    "Sleep": dict(length=96, loop=True, what="resting on the ground with its wings folded over its back, breathing slowly", poses=[
        (0, ground("sleep")),
        (24, ground("sleep", sy=0.99)),
        (34, ground("sleep", sy=0.98)),
        (44, ground("sleep", sy=0.97)),
        (64, ground("sleep", sy=0.98)),
        (74, ground("sleep", sy=0.99))]),
}
