SPRITE = "black2-white2/0202-wobbuffet.spu"
# Wobbuffet: the patient punching bag. It attacks with a Counter: squashes down and leans back, then
# springs forward and slams the foe with a chop of its raised arm, and hops back. Struck, it rocks
# back with its arm flung up. It faints by wobbling, then toppling onto its side.
GROUPS = {
    # head, mouth, body and arms rock and squash as one, about where the body meets the feet
    "upper": dict(front=["head", "mouth", "body", "hand-l", "hand-r"], back=["head", "body", "hand-l", "hand-r"],
                  pivot=dict(front=(-1, -8), back=(2, -12))),
    # the raised arm (on the foe's side in both views), from the shoulder
    "arm": dict(front=["hand-l"], back=["hand-r"], pivot=dict(front=(-14, -32), back=(11, -38)), parent="upper"),
    # the hand on its hip, from the shoulder
    "hip": dict(front=["hand-r"], back=["hand-l"], pivot=dict(front=(8, -28), back=(-9, -33)), parent="upper"),
    # the black tail lying behind it, from its base
    "tail": dict(front=["tail"], back=["tail"], pivot=dict(front=(6, -10), back=(0, -13))),
}
# its eyes are always drawn shut; the mouth has three drawings: wide open (rest), half open, shut
SWAPS = {
    "eyes": dict(front=("head-overlay", {"open": "head-eyes-open", "closed": "head-eyes-closed"})),
    "mouth": dict(front=("mouth", {"open": "mouth", "half": "mouth-2", "shut": "mouth-3"})),
}
SHUT = {"eyes": "closed", "mouth": "shut"}


def arm(a, hip=0, tail=0):
    """The raised arm turned toward the foe by a (90: straight out at it), the hip arm and the tail."""
    return {"arm": dict(turn=a), "hip": dict(turn=hip), "tail": dict(turn=tail)}


def fallen(turn, front, back, **kw):
    """The whole of it turned about the feet; per view, how far it slides (x) and lifts (d) to stay framed."""
    return {"all": dict(front=dict(turn=turn, x=front[0], d=front[1]), back=dict(turn=turn, x=back[0], d=back[1]))}


# lying on its side, the tail flops down to the floor past its feet (its rest angle differs per view)
LIMP_TAIL = {"tail": dict(front=dict(turn=-40), back=dict(turn=0))}
REST = {}
MOVES = {
    "Attack": dict(length=46, what="squashes down, springs at the foe and chops with its raised arm, hops back", poses=[
        (0, REST),
        (4, {"upper": dict(sy=0.94, sx=1.03, turn=-3), **arm(-12, 4, 6), "mouth": "half"}),
        (8, {"upper": dict(sy=0.88, sx=1.06, turn=-5), **arm(-25, 8, 10), "mouth": "shut"}),
        (12, {"upper": dict(sy=0.84, sx=1.08, turn=-4), **arm(-30, 10, 14), "mouth": "shut"}),
        (16, {"all": dict(f=4, d=-5), "upper": dict(sy=1.08, sx=0.95, turn=4), **arm(-10, 0, -10)}),
        (18, {"all": dict(f=10, d=-4), "upper": dict(sy=1.04, sx=0.97, turn=7), **arm(45, -5, -15)}),
        (20, {"all": dict(f=13), "upper": dict(sy=0.9, sx=1.08, turn=4), **arm(110, -10, -5)}),
        (23, {"all": dict(f=12), "upper": dict(sy=0.96, sx=1.03), **arm(90, -5)}),
        (29, {"all": dict(f=7, d=-3), "upper": dict(sy=1.03, turn=-2), **arm(40), "mouth": "half"}),
        (33, {"all": dict(f=2), "upper": dict(sy=0.92, sx=1.04), **arm(10, 0, 6)}),
        (37, {"upper": dict(sy=1.03, sx=0.98), **arm(-5)}),
        (41, REST)]),
    "Hit": dict(length=28, what="rocks back with its arm flung up, then wobbles upright", poses=[
        (0, REST),
        (2, {"all": dict(f=-4), "upper": dict(turn=-8, sx=1.05, sy=0.93), **arm(25, 15, 20), **SHUT}),
        (5, {"all": dict(f=-6), "upper": dict(turn=-10, sx=1.03, sy=0.96), **arm(35, 20, 25), **SHUT}),
        (9, {"all": dict(f=-6), "upper": dict(turn=-4), **arm(12, 8, 10), **SHUT}),
        (13, {"all": dict(f=-5), "upper": dict(turn=-7), **arm(22, 10, 15), "eyes": "closed", "mouth": "half"}),
        (17, {"all": dict(f=-3), "upper": dict(turn=3), **arm(-5), "mouth": "half"}),
        (21, {"all": dict(f=-1), "upper": dict(turn=-2), **arm(5)}),
        (25, REST)]),
    "Faint": dict(length=60, what="wobbles, then topples onto its side and lies still", poses=[
        (0, REST),
        (4, {"upper": dict(turn=-6, sy=0.96), **arm(15, 5), "eyes": "closed", "mouth": "half"}),
        (9, {"upper": dict(turn=6), **arm(-15), "eyes": "closed", "mouth": "half"}),
        (14, {"upper": dict(turn=-8, sy=0.95), **arm(25, 10, 10), **SHUT}),
        (19, {"upper": dict(turn=4), **arm(5, 0, 5), **SHUT}),
        (23, {**fallen(-30, (-2, 0), (6, 0)), **arm(20, 10, 20), **SHUT}),
        (26, {**fallen(-60, (-6, -4), (14, -6)), **arm(30, 15, 50), **SHUT}),
        (29, {**fallen(-90, (-12, -17), (25, -20)), **arm(-10, 20), **LIMP_TAIL, **SHUT}),
        (32, {**fallen(-90, (-12, -20), (25, -23)), **arm(5, 15), **LIMP_TAIL, **SHUT}),
        (35, {**fallen(-90, (-12, -17), (25, -20)), **arm(-15, 20), **LIMP_TAIL, **SHUT})]),
}
