SPRITE = "black2-white2/0013-weedle.spu"
# Weedle: a hairy caterpillar, its head raised on an S of segments, a poison horn on its head and a stinger on its tail.
#   Attack (Poison Sting): it coils down, then lunges: its body stretches out low along the ground and its head bows
#                          so the horn on top spears at the foe; it holds the jab, then gathers itself back up.
#   Special (String Shot): it rears back with its nose to the sky, trembling as it draws in, then whips its head
#                          forward, mouth wide under its pink nose and its tail stinger raised for balance, and holds it
#                          while the silk flies, recoiling a little. No silk: the game draws that.
#   Hit:     knocked back on its coils, eyes squeezed shut and mouth open in a yelp, its tail flung.
#   Faint:   its eyes shut, it sways, its coils sag and it slumps with its head hanging, then it flops down flat and
#            lies knocked out, stretched out limp on the ground, its head on its side, mouth hanging open.
#   Sleep:   curled up on the ground, its head resting low on its coils, eyes peacefully shut, breathing slowly.
# The jab, the rearing back, the release, the slump, the knocked-out and the sleeping poses are whole-body drawings
# (POSES) made by tools/pose.py from the sprite itself and snapped to its pixels and colors. Small changes by hand (the
# prompts beside each drawing say which): horns the model drew too long shortened along their own axis to the art's
# length; the jab's and the release's eyes made the art's own; the sleeping heads (the art's own head, which the model
# kept) lowered onto the coils. Their versions for the eyes-closed look carry the art's own closed eyes. The moves into
# and out of the drawn poses use the art's own parts, slid and squashed, never turned (a turned head loses its pixels).
# The Hit keeps the filed one's knock-back, now slid instead of turned, with a pained face drawn by hand.
GROUPS = {
    # the raised front of the body, a chain of three joints: body2, then body1, then the head
    "upper": dict(front=["body2", "body1", "head"], back=["body2", "body1", "head"], pivot=dict(front=(2, -6), back=(-2, -5))),
    "neck": dict(front=["body1", "head"], back=["body1", "head"], pivot=dict(front=(1, -12), back=(1, -11)), parent="upper"),
    "head": dict(front=["head"], back=["head"], pivot=dict(front=(1, -18), back=(4, -17)), parent="neck"),
    "tail": dict(front=["tail"], back=["tail"], pivot=dict(front=(16, -8), back=(-18, -10))),
}
# a whole-body pose squashes about the middle of the feet
PIVOT = dict(front=(5, 0), back=(-2, 0))

P = "poses/0013-weedle/"


def drawn(name, front_at=(0, 0), back_at=(0, 0), closed=()):
    """A drawn pose, front and back; `closed` lists the views whose drawing shows open eyes and so has its own
    version for the eyes-closed look."""
    p = dict(front=f"{P}{name}-front.png", back=f"{P}{name}-back.png", at=dict(front=front_at, back=back_at))
    if closed:
        p["looks"] = {"eyes-closed": {v: f"{P}{name}-{v}-eyes-closed.png" for v in closed}}
    return p


POSES = {
    # Poison Sting: stretched out low, the head bowed so the horn spears at the foe
    "jab": drawn("jab", (-1, 0), (2, 0), closed=("front", "back")),
    # String Shot, gathering: reared back, nose to the sky (an edit of the art at rest: it stands where the art does)
    "rear": drawn("rear", (0, 0), (-1, 0), closed=("front", "back")),
    # String Shot, the release: the head whipped forward, mouth open under the nose, the tail raised
    "spit": drawn("spit", (0, 0), (0, 0), closed=("front",)),
    # fainting: sagging, the head hanging, eyes shut
    "slump": drawn("slump", (0, 0), (0, 0)),
    # knocked out: flat on the ground, stretched out limp, the head on its side, eyes shut, mouth hanging open
    "down": drawn("down", (5, 0), (1, 0)),
    # asleep: curled up, the head resting low on its coils, eyes shut
    "sleep": drawn("sleep", (0, 0), (0, 0)),
}

SWAPS = {
    "eyes": dict(front=("head-overlay", {"open": "head-eyes-open", "closed": "head-eyes-closed", "squeezed": "head-eyes-squeezed"}),
                 back=("head-overlay", {"open": "head-eyes-open", "closed": "head-eyes-closed", "squeezed": "head-eyes-squeezed"})),
    # a yelp: the mouth under the pink nose opened (front only: from behind it does not show)
    "mouth": dict(front=("head", {"shut": "head", "open": "head-ouch"})),
}

DRAWINGS = {
    # the eyes squeezed shut against a blow: the near eye a tight chevron, the far one a dark crease
    "head-eyes-squeezed": dict(
        front=dict(copy=("head-eyes-open", "front"), pixels=[
            [-13, -12, 5], [-12, -12, 5], [-13, -11, 7], [-12, -11, 5], [-11, -13, 5], [-11, -10, 5],
            [-21, -13, 7], [-20, -12, 7], [-20, -13, 5], [-21, -12, 5], [-22, -12, 5]]),
        back=dict(copy=("head-eyes-open", "back"), pixels=[[7, -4, 5], [6, -5, 5], [6, -3, 5]]),
    ),
    # the mouth under the nose opened in a yelp: dark, the tongue's red inside
    "head-ouch": dict(front=dict(copy=("head", "front"), pixels=[
        [-19, -6, 5], [-18, -6, 5], [-17, -6, 5], [-16, -6, 5],
        [-19, -5, 5], [-18, -5, 14], [-17, -5, 14], [-16, -5, 13], [-15, -5, 5],
        [-18, -4, 5], [-17, -4, 5], [-16, -4, 5], [-15, -4, 5]])),
}

def to(name, colors): return {c: name for c in colors}
EYE = to("eye (line art)", [5, 4, 1])
LIGHTING = dict(
    RULES=[
        dict(drawings=["head-eyes-squeezed"], colors=EYE),
        # the open eyes in the drawn poses (rects in each PNG's own pixels); shut, they are the outline's dark line
        dict(view="front", drawings=["pose-jab"], rect=[11, 11, 2, 2], colors=EYE),
        dict(view="back", drawings=["pose-jab"], rect=[42, 15, 2, 1], colors=EYE),
        dict(view="front", drawings=["pose-rear"], rect=[10, 10, 3, 3], colors=EYE),
        dict(view="front", drawings=["pose-rear"], rect=[5, 6, 2, 2], colors=EYE),
        dict(view="back", drawings=["pose-rear"], rect=[27, 6, 2, 2], colors=EYE),
        dict(view="front", drawings=["pose-spit"], rect=[10, 9, 2, 2], colors=EYE),
        dict(view="front", drawings=["pose-spit"], rect=[2, 9, 2, 2], colors=EYE),
        # the sleeping eyes' soft gray ends
        dict(view="front", drawings=["pose-sleep"], rect=[2, 11, 3, 2], colors=EYE),
        dict(view="front", drawings=["pose-sleep"], rect=[8, 12, 5, 2], colors=EYE),
    ],
)

REST = {}
SHUT = {"eyes": "closed"}
OUCH = {"eyes": "squeezed", "mouth": "open"}


def chain(upper=(0, 0), neck=(0, 0), head=(0, 0), sy=1.0, tail=0, all_=None, **more):
    """The art's own parts slid (f, d) joint by joint, never turned: the raised body squashed by `sy` (the head kept
    unsquashed), the tail stinger swung by `tail` degrees (positive: back, away from the foe)."""
    p = {"upper": dict(f=upper[0], d=upper[1], sy=sy), "neck": dict(f=neck[0], d=neck[1]),
         "head": dict(f=head[0], d=head[1], sy=round(1 / sy, 3)), "tail": dict(turn=-tail), **more}
    if all_: p["all"] = all_
    return p


def body(name, f=0, d=0, sx=1.0, sy=1.0, x=0, back_share=0.6):
    """A drawn whole-body pose, moved along the line to the foe (the back view travels less, to stay in its frame)
    and squashed about the feet; x shakes it sideways on screen."""
    return {"body": name, "all": dict(front=dict(f=f, d=d, sx=sx, sy=sy, x=x), back=dict(f=round(f * back_share), d=d, sx=sx, sy=sy, x=x))}


MOVES = {
    "Attack": dict(length=44, what="Poison Sting: coils down, lunges stretched out low with its head bowed so the horn spears the foe, holds, gathers itself back up", poses=[
        (0, REST),
        (3, chain((0, 1), (-1, 1), (-1, 1), sy=0.95, tail=8)),
        (6, chain((-1, 2), (-1, 1), (-2, 1), sy=0.9, tail=16)),
        (10, body("jab", f=0, sx=1.02, sy=0.97)),
        (13, body("jab", f=4)),
        (16, body("jab", f=6, sy=0.96)),
        (21, body("jab", f=6)),
        (25, body("jab", f=3)),
        (29, chain((1, 2), (1, 1), (1, 1), sy=0.92, tail=6, all_=dict(f=3))),
        (33, chain((0, 1), (0, 0), (0, 0), sy=0.96, tail=2, all_=dict(f=1))),
        (37, REST)]),
    "Special": dict(length=54, what="String Shot: rears back with its nose to the sky, trembling as it draws in, then whips its head forward and spits, mouth wide, tail raised, recoiling", poses=[
        (0, REST),
        (3, chain((0, -1), (-1, -1), (-1, -1), sy=1.02, tail=4)),
        (6, body("rear", f=-1)),
        (9, body("rear", f=-1, x=1)),
        (11, body("rear", f=-1)),
        (13, body("rear", f=-1, x=1)),
        (15, body("rear", f=-2)),
        (17, body("rear", f=-2, x=1)),
        (19, body("rear", f=-2)),
        # whipped forward through upright
        (22, chain((1, 0), (1, 0), (2, 1), sy=0.97, all_=dict(f=1))),
        (24, body("spit", f=2, sx=0.98, sy=1.03)),
        (26, body("spit", f=2)),
        (30, body("spit", f=1)),
        (34, body("spit", f=1, sy=0.98)),
        (38, body("spit", f=0)),
        (42, chain((0, 1), (0, 1), (1, 1), sy=0.94)),
        (46, chain((0, 0), (0, 0), (0, 0), sy=0.97)),
        (50, REST)]),
    "Hit": dict(length=28, what="knocked back on its coils, eyes squeezed shut and mouth open in a yelp, its tail flung", poses=[
        (0, REST),
        (2, chain((-1, 0), (-2, 0), (-3, -1), sy=0.96, tail=14, all_=dict(f=-3), **OUCH)),
        (5, chain((-2, 1), (-3, 0), (-5, 0), sy=0.92, tail=24, all_=dict(f=-5), **OUCH)),
        (9, chain((-1, 0), (-2, 0), (-3, -1), sy=0.97, tail=14, all_=dict(f=-4), **OUCH)),
        (13, chain((-2, 1), (-2, 0), (-4, 0), sy=0.94, tail=18, all_=dict(f=-4), **OUCH)),
        (17, chain((-1, 0), (-1, 0), (-1, 0), sy=0.98, tail=6, all_=dict(f=-2), **SHUT)),
        (21, chain((0, 0), (0, 0), (0, 0), tail=2, all_=dict(f=-1))),
        (24, REST)]),
    "Faint": dict(length=64, what="its eyes shut, it sways, its coils sag and it slumps with its head hanging, then flops down flat, knocked out", poses=[
        (0, REST),
        (4, chain((0, 0), (0, 0), (0, 1), **SHUT)),
        (9, chain((-1, 0), (-1, 0), (-2, 1), sy=0.98, tail=4, **SHUT)),
        (14, chain((1, 1), (1, 1), (2, 2), sy=0.96, tail=10, **SHUT)),
        (19, chain((0, 2), (0, 2), (1, 3), sy=0.92, tail=18, **SHUT)),
        # the drawn slump starts no taller than the sagging art, and sinks on
        (23, body("slump", sx=1.02, sy=0.97)),
        (29, body("slump", f=1, d=1, sx=1.04, sy=0.93)),
        (33, body("down", f=1, sx=1.02, sy=0.84)),
        (36, body("down", f=1, d=-1)),
        (39, body("down", f=1, sy=0.95)),
        (42, body("down", f=1))]),
    # breathing: the curled body sinks a pixel and rises again, in held steps
    "Sleep": dict(length=96, loop=True, what="curled up asleep, its head resting on its coils, eyes shut, breathing slowly", poses=[
        (0, body("sleep")),
        (20, body("sleep", sy=0.985)),
        (34, body("sleep", sx=1.01, sy=0.97)),
        (58, body("sleep", sy=0.985)),
        (74, body("sleep"))]),
}
