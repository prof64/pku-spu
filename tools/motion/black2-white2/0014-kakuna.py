SPRITE = "black2-white2/0014-kakuna.spu"
# Kakuna: a hard cocoon standing on its pointed tip, "almost incapable of moving, this Pokémon can only harden its
# shell" (Pokédex). Everything it does is a rock, a tensing or a hardening of the whole rigid shell.
#   Attack:  it rocks back on its tip, tensing, its head sunk into its shell and its eyes narrowed, then springs
#            forward and rams the foe, bounces back and rocks to rest.
#   Special: Harden: it draws itself in, its head sunk into its shell, eyes squeezed shut, trembling with effort;
#            then the shell sets hard: it springs up tall, shudders once and stands rigid, glaring, before it
#            relaxes. The game draws the move's gleam.
#   Hit:     knocked back, it wobbles on its tip like a skittle, its eyes squeezed shut.
#   Faint:   its eyes squeeze shut and it wobbles on its tip, its head sinking, then topples over onto its side,
#            bounces once and lies still, knocked out.
#   Sleep:   dozing on its tip, leaning back a little, its head sunk into its shell, eyes peacefully shut; it
#            breathes slowly.
# A rigid shell needs no drawn whole-body pose: the art's own parts do every move (the fall is the whole sprite
# turned over in one go). The eyes are new small drawings: squeezed shut, peacefully shut, shut tight and narrowed
# into a glare (the sprite's own closed-eye drawing is the same picture as its open one, so it cannot show them shut).
# Every part is joined to "whole-sprite" (the Idle's rocking), so that one part is what moves: "all" is never posed.
GROUPS = {
    "whole": dict(front=["whole-sprite"], back=["whole-sprite"], pivot=dict(front=(3, -1), back=(-3, -1))),
    # the head sinks into the shell...
    "head": dict(front=["head"], back=["head"], pivot=dict(front=(2, -27), back=(-5, -25))),
    # ...and the plates under it (the folded arms in front, the rings of the neck from behind) half as far, as
    # in the Idle's breathing
    "collar": dict(front=["hand"], back=["neck"], pivot=dict(front=(0, -20), back=(-4, -20))),
    # the lower shell, squashed and stretched about its tip (the head and plates ride on it: the face is never
    # squashed)
    "shell": dict(front=["body"], back=["body"], pivot=dict(front=(2, 0), back=(-1, 0))),
}


def art(x, y, text):
    """A picture written as hex digits (0-f), "." empty, top-left at (x, y) in the part's coordinates."""
    rows = [r.strip() for r in text.strip("\n").split("\n")]
    return dict(rows=[" ".join("." if c == "." else str(int(c, 16)) for c in r) for r in rows], x=x, y=y)


# the eyes, drawn over the head (the head-overlay part's own box): the eye painted over with the shell around it
DRAWINGS = {
    # squeezed shut in pain or effort: the near eye a "<", the far one at the edge a ">", drawn bold so they keep
    # their shape while the shell is tipped
    "head-eyes-squeezed": dict(front=art(-7, -4, """
................
................
.54.........33cc
.7c........3ccc3
.7cc.......cc333
.7c3......33ccc3
.6444.....3333cc
................
"""), back=art(1, -34, """
........
..456...
..4c47..
..44c7..
..4c47..
..4457..
..4457..
........
""")),
    # peacefully shut, asleep: each eye a thin closed lid along the slant of the eye
    "head-eyes-shut": dict(front=art(-7, -4, """
................
................
.54.........3333
.73........333cc
.733.......3cc33
.7cc......cc3333
.6444.....33333.
................
"""), back=art(1, -34, """
........
..456...
..4447..
..4cc7..
..4447..
..4457..
..4457..
........
""")),
    # shut tight, knocked out: the closed lid with the creased lid under it
    "head-eyes-tight": dict(front=art(-7, -4, """
................
................
.54.........3333
.73........333cc
.733.......3cc73
.7cc......cc7333
.6744.....73333.
................
"""), back=art(1, -34, """
........
..456...
..4447..
..4ccc..
..4c47..
..4457..
..4457..
........
""")),
    # narrowed into a hard glare: the lid lowered over the top of each eye
    "head-eyes-glare": dict(front=art(-7, -4, """
................
................
.54.........3333
.73........333cc
.7cc.......3ccbc
.71b......4c1abc
.6bb4.....bbbb4.
................
"""), back=art(1, -34, """
........
..456...
..4447..
..4ccc..
..4b1c..
..45bc..
..4457..
........
""")),
}
EYES = {"open": "head-eyes-open", "squeezed": "head-eyes-squeezed", "shut": "head-eyes-shut", "tight": "head-eyes-tight",
        "glare": "head-eyes-glare"}
SWAPS = {"eyes": dict(front=("head-overlay", EYES), back=("head-overlay", EYES))}

REST = {}
SQUEEZED = {"eyes": "squeezed"}
SHUT = {"eyes": "shut"}
TIGHT = {"eyes": "tight"}
GLARE = {"eyes": "glare"}


def w(**kw): return {"whole": kw}


# how tall the lower shell stands from its tip, and where the plates under the head sit on it, per view
TOP = dict(front=31, back=21)
MID = dict(front=19, back=21)


def shell(sy=1.0, tuck=0):
    """The lower shell squashed (sy < 1) or stretched about its tip, the head and the plates under it riding on
    it; `tuck` sinks the head that many pixels further into the shell (the plates half as far)."""
    return {"shell": dict(sy=sy),
            "head": {v: dict(d=round(TOP[v] * (1 - sy)) + tuck) for v in ("front", "back")},
            "collar": {v: dict(d=round(MID[v] * (1 - sy)) + round(tuck / 2)) for v in ("front", "back")}}


def tuck(n): return shell(1.0, n)


def fall(turn, fx, fy, bx, by):
    """Toppling away from the foe about its tip; x, y per view keep it over its own spot and on the floor."""
    return {"whole": dict(front=dict(turn=turn, x=fx, y=fy), back=dict(turn=turn, x=bx, y=by)), **TIGHT, **tuck(2)}


def down(lift=0): return fall(-90, -12, -9 - lift, 14, -12 - lift)


def strain(sy, shake=0, n=2):
    """Drawn in, trembling: the shell squashed a little, the head sunk, eyes squeezed shut; shaken `shake` pixels."""
    return {**w(x=shake), **shell(sy, n), **SQUEEZED}


def doze(breath):
    """Asleep, leaning back a little, the shell slumped and the head sunk: breath 0 (in), 1, 2 (out: lowest)."""
    return {**w(turn=-4), **shell((0.98, 0.97, 0.96)[breath], (2, 2, 3)[breath]), **SHUT}


MOVES = {
    "Attack": dict(length=46, what="rocks back on its tip, tensing with its head sunk and eyes narrowed, then springs forward and rams the foe, bounces back and rocks to rest", poses=[
        (0, REST),
        (3, {**w(turn=-4), **shell(0.98, 1)}),
        (6, {**w(turn=-8, f=-1), **shell(0.96, 2), **GLARE}),
        (10, {**w(turn=-11, f=-2), **shell(0.94, 2), **GLARE}),
        (13, {**w(turn=-12, f=-2, x=1), **shell(0.94, 2), **GLARE}),
        (15, {**w(turn=-12, f=-2), **shell(0.94, 2), **GLARE}),
        # it springs, straightening up as it flies at the foe, and rams it
        (17, {**w(turn=-3, f=1, d=-2), **shell(1.02), **GLARE}),
        (19, {**w(turn=8, f=6, d=-5), **shell(1.04), **GLARE}),
        (21, {**w(turn=13, f=11, d=-4), **shell(1.02), **GLARE}),
        (23, {**w(turn=14, f=12, d=-3), **shell(0.95, 1), **GLARE}),
        (27, w(turn=9, f=11, d=-3)),
        (31, w(turn=2, f=6, d=-4)),
        (35, {**w(turn=-5, f=2), **shell(0.97, 1)}),
        (39, w(turn=3)),
        (43, REST)]),
    "Special": dict(length=56, what="Harden: draws itself in, head sunk and eyes squeezed shut, trembling with effort; then the shell sets hard: it rises, springs up tall and stands rigid, glaring; it relaxes", poses=[
        (0, REST),
        (3, shell(0.97, 1)),
        (6, strain(0.96)),
        (8, strain(0.96, 1)),
        (10, strain(0.95, 0, 3)),
        (12, strain(0.95, -1, 3)),
        (14, strain(0.94, 1, 3)),
        (16, strain(0.94, -1, 3)),
        (18, strain(0.94, 1, 3)),
        (20, strain(0.94, -1, 3)),
        # the shell sets: it rises out of its crouch, springs up tall, shudders once and holds rigid, glaring
        (22, {**shell(1.0), **GLARE}),
        (24, {**w(d=-2), **shell(1.06, -1), **GLARE}),
        (26, {**w(x=1), **shell(1.04, -1), **GLARE}),
        (28, {**shell(1.04, -1), **GLARE}),
        (40, shell(0.97, 1)),
        (44, w(turn=-3)),
        (48, w(turn=2)),
        (52, REST)]),
    "Hit": dict(length=30, what="is knocked back and wobbles on its tip like a skittle, its eyes squeezed shut", poses=[
        (0, REST),
        (2, {**w(turn=-12, f=-4), **SQUEEZED, **tuck(2)}),
        (5, {**w(turn=-20, f=-6), **SQUEEZED, **tuck(3)}),
        (9, {**w(turn=-8, f=-5), **SQUEEZED, **tuck(2)}),
        (13, {**w(turn=-15, f=-5), **SQUEEZED, **tuck(2)}),
        (17, {**w(turn=-3, f=-3), **SQUEEZED, **tuck(1)}),
        (21, w(turn=6, f=-1)),
        (24, w(turn=-3)),
        (27, REST)]),
    "Faint": dict(length=58, what="its eyes squeeze shut and it wobbles on its tip, its head sinking, then topples over onto its side, bounces once and lies still, knocked out", poses=[
        (0, REST),
        (5, {**w(turn=-8), **SQUEEZED}),
        (11, {**w(turn=8), **SQUEEZED, **tuck(1)}),
        (17, {**w(turn=-12), **SQUEEZED, **tuck(2)}),
        (23, {**w(turn=5), **SQUEEZED, **tuck(2)}),
        (28, fall(-25, -3, -1, 3, -2)),
        (31, fall(-55, -7, -4, 8, -6)),
        (34, down()), (37, down(3)), (40, down()), (44, down(1)), (47, down())]),
    # breathing: the shell sinks a little and rises again, the head with it, in held steps
    "Sleep": dict(length=120, loop=True, what="dozing on its tip, leaning back a little, head sunk into its shell, eyes shut, breathing slowly", poses=[
        (0, doze(0)),
        (22, doze(1)),
        (40, doze(2)),
        (66, doze(1)),
        (86, doze(0))]),
}
