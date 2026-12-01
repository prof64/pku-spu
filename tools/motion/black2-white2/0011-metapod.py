SPRITE = "black2-white2/0011-metapod.spu"
# Metapod: a hard green cocoon, one rigid shell with no limbs; it can only rock, tense and throw itself. Its moves are
# Harden and Tackle. Its eye looks out from a slit near the top; in both views it faces right, so the foe is behind it
# in the front view and ahead of it in the back view.
#   Attack (Tackle): sinks down tensing, throws itself at the foe top first, lands and hops back.
#   Special (Harden): tenses up, squashed tight and leaning back with its eye squeezed shut, trembling; then it snaps
#                     up tall and hard, leaning in, and holds it while it is pushed back a pixel; then it settles.
#                     The game draws the move's shine.
#   Hit:     knocked back and rocking, its eye squeezed shut.
#   Faint:   its eye squeezes shut, it rocks to and fro, harder each time, then tips over toward the foe and lands
#            on its side, rocks once on its curved shell and lies still: in front on its plated back with its belly
#            up, from behind on its side.
#   Sleep:   dozing where it stands, nodded forward a little, its eye shut (a calm line), breathing slowly.
# The shell does not bend, so every pose is the art itself, turned, slid and squashed. The one drawing is the shell
# lying on its side (POSES "down"): the art turned a quarter turn, pixel for pixel, then shaded again by
# tools/pose.py edit for light from above (the art turned over is lit from below) and its creases softened by hand.
# The squeezed and sleeping eyes are small hand edits of the art's own eye (DRAWINGS).
# the whole shell squashes and turns about the middle of its base, on the ground
PIVOT = dict(front=(5, 0), back=(-3, 0))
# the shell lying on its side rocks about where it touches the ground
GROUPS = {"lying": dict(front=["pose"], back=["pose"], pivot=dict(front=(-10, -1), back=(14, -1)))}


def art(x, y, text):
    """A picture written as hex digits (0-f), "." empty, top-left at (x, y) in the part's coordinates."""
    rows = [r.strip() for r in text.strip("\n").split("\n")]
    w = max(len(r) for r in rows)
    return dict(rows=[" ".join("." if c == "." else str(int(c, 16)) for c in r.ljust(w, ".")) for r in rows], x=x, y=y)


DRAWINGS = {
    # the eye squeezed shut in pain: the lid clamped down into a dark ">" pointing to its face (front view)...
    "part-0-eyes-squeezed": dict(front=art(-4, -9, """
555333f.
55255531
5135555f
13ff555f
5233ff41
55ff3542
55522114
55555555
""")),
    # ...and from behind, where the eye peeks out at the shell's edge
    "head-eyes-squeezed": dict(back=art(6, -25, """
.355f...
.33251..
.325552.
.3ff551.
.3123f1.
.3ff551.
.331421.
.333115.
""")),
    # asleep: the lid shut, a calm dark line where the eye's lower rim was
    "part-0-eyes-asleep": dict(front=art(-4, -9, """
555333f.
55255531
5135555f
1455555f
52555551
55fffff2
55522114
55555555
""")),
    "head-eyes-asleep": dict(back=art(6, -25, """
.355f...
.33251..
.325552.
.315551.
.315551.
.3fff51.
.331421.
.333115.
""")),
}
SWAPS = {"eyes": dict(front=("part-0-overlay", {"open": "part-0-eyes-open", "closed": "part-0-eyes-closed",
                                                "squeezed": "part-0-eyes-squeezed", "asleep": "part-0-eyes-asleep"}),
                      back=("head-overlay", {"open": "head-eyes-open", "closed": "head-eyes-closed",
                                             "squeezed": "head-eyes-squeezed", "asleep": "head-eyes-asleep"}))}

P = "poses/0011-metapod/"
# lying on its side: placed where the art lands when it is turned a quarter turn toward the foe about its feet
POSES = {"down": dict(front=f"{P}down-front.png", back=f"{P}down-back.png", at=dict(front=(-15, 0), back=(16, 0)))}

REST = {}
OUCH = {"eyes": "squeezed"}
ASLEEP = {"eyes": "asleep"}


def rock(turn, lift=(0, 0), **more):
    """The whole shell turned about its feet (positive: its top toward the foe), lifted per view (front, back) so it
    stays on the ground."""
    return {"all": dict(front=dict(turn=turn, y=lift[0], **more), back=dict(turn=turn, y=lift[1], **more))}


def down(turn=0, front=(0, 0), back=(0, 0)):
    """Lying on its side (the drawn pose), rocked on its curved shell about where it touches the ground (negative: back
    up toward standing), moved by screen pixels per view."""
    pose = {"body": "down", **({"lying": dict(turn=turn)} if turn else {})}
    if front != (0, 0) or back != (0, 0):
        pose["all"] = dict(front=dict(x=front[0], y=front[1]), back=dict(x=back[0], y=back[1]))
    return pose


def doze(sy, front_y, back_y):
    """Asleep: nodded forward 7 degrees on screen (its face is on the right in both views), breathing (sy), kept on the
    ground (y per view)."""
    return {**ASLEEP, "all": dict(front=dict(rot=7, y=front_y, sy=sy), back=dict(rot=7, y=back_y, sy=sy))}


MOVES = {
    "Attack": dict(length=46, what="Tackle: sinks down tensing, throws itself forward top first, hops back", poses=[
        (0, REST),
        (3, {"all": dict(sy=0.95)}),
        (6, {"all": dict(sy=0.88, sx=1.05, f=-2)}),
        (13, {"all": dict(sy=0.84, sx=1.07, f=-3)}),
        (16, {"all": dict(f=3, d=-5, sy=1.08, sx=0.96, turn=8)}),
        (19, {"all": dict(f=11, d=-4, turn=14)}),
        (22, {"all": dict(f=12, sy=0.9, sx=1.05)}),
        (26, {"all": dict(f=12)}),
        (30, {"all": dict(f=6, d=-3)}),
        (34, {"all": dict(f=1, sy=0.94)}),
        (38, REST)]),
    "Special": dict(length=48, what="Harden: tenses up squashed tight, eye squeezed shut and trembling, then draws itself up tall and hard and holds it; settles", poses=[
        (0, REST),
        (3, {**rock(-3, (0, -1), sy=0.95, f=-1), **OUCH}),
        (6, {**rock(-5, (0, -1), sy=0.9, sx=1.03, f=-1), **OUCH}),
        (8, {**rock(-5, (0, -1), sy=0.9, sx=1.03, f=-1, x=1), **OUCH}),
        (10, {**rock(-5, (0, -1), sy=0.9, sx=1.03, f=-1), **OUCH}),
        (12, {**rock(-5, (0, -1), sy=0.9, sx=1.03, f=-1, x=1), **OUCH}),
        (14, {**rock(-5, (0, -1), sy=0.88, sx=1.04, f=-1), **OUCH}),
        (16, {**rock(-5, (0, -1), sy=0.88, sx=1.04, f=-1, x=1), **OUCH}),
        (18, {**rock(-5, (0, -1), sy=0.88, sx=1.04, f=-1), **OUCH}),
        (20, rock(4, (0, 0), sy=1.06, sx=0.97)),
        (23, rock(4, (0, 0), sy=1.05, sx=0.98, f=-1)),
        (27, rock(3, (0, 0), sy=1.04, sx=0.98, f=-1)),
        (31, rock(3, (0, 0), sy=1.04, sx=0.98)),
        (35, rock(2, (-1, 0), sy=1.03)),
        (38, {"all": dict(sy=0.96)}),
        (42, REST)]),
    "Hit": dict(length=28, what="is knocked back and rocks, its eye squeezed shut", poses=[
        (0, REST),
        (2, {"all": dict(f=-4, turn=-10), **OUCH}),
        (5, {"all": dict(f=-7, turn=-16), **OUCH}),
        (8, {"all": dict(f=-6, turn=-6), **OUCH}),
        (11, {"all": dict(f=-6, turn=5), **OUCH}),
        (14, {"all": dict(f=-4, turn=-5), **OUCH}),
        (18, {"all": dict(f=-2)}),
        (22, REST)]),
    "Faint": dict(length=66, what="its eye squeezes shut, it rocks to and fro, harder each time, tips over toward the foe, rocks once on its shell and lies still", poses=[
        (0, REST),
        (4, {"all": dict(sy=0.97), **OUCH}),
        (8, {**rock(-6, (-1, -1)), **OUCH}),
        (13, {**rock(8, (0, 0)), **OUCH}),
        (18, {**rock(-10, (-1, -2)), **OUCH}),
        (23, {**rock(14, (-1, 0)), **OUCH}),
        (27, {**rock(34, (-2, -2)), **OUCH}),
        # falling the rest of the way: already the shell lying down (lit from above), not yet flat
        (30, down(-28, front=(-4, -1), back=(4, 0))),
        (33, down()),
        (36, down(-7)),
        (39, down()),
        (42, down(3)),
        (45, down())]),
    # dozing where it stands: the shell nodded forward a little (toward its face, which is on the right in both views),
    # breathing in held steps
    "Sleep": dict(length=96, loop=True, what="dozing where it stands, nodded forward, its eye shut, breathing slowly", poses=[
        (0, doze(1.0, -1, 0)),
        (20, doze(0.985, -1, -1)),
        (34, doze(0.97, 0, 0)),
        (58, doze(0.985, -1, -1)),
        (74, doze(1.0, -1, 0))]),
}
