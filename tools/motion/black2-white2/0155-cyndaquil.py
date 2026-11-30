SPRITE = "black2-white2/0155-cyndaquil.spu"
# Cyndaquil: a small hunched fire mouse, the flame on its back. It tackles (crouches, the flame flares, it
# springs at the foe snout first), is knocked back with the flame flaring in fright, and faints by
# dropping flat on its belly, snout on the floor, as the flame goes out.
PIVOT = dict(front=(-2, -1), back=(1, -1))
GROUPS = {
    # everything above the feet: slides and squashes as one, about the feet
    "upper": dict(front=["body01", "head01", "l-hand01", "r-hand01", "ef01", "r-leg01", "l-leg01"],
                  back=["body01", "body02", "head01", "r-hand01", "ef01", "l-leg01", "r-leg01"],
                  pivot=dict(front=(-2, -3), back=(1, -3))),
    "head": dict(front=["head01"], back=["head01"], pivot=dict(front=(-6, -17), back=(6, -18)), parent="upper"),
    "hands": dict(front=["l-hand01", "r-hand01"], back=["r-hand01"], pivot=dict(front=(-5, -13), back=(9, -13)), parent="upper"),
    # the flame grows and shrinks about where it leaves the back; seen from behind it is drawn over the
    # head, so there it grows back and up, away from the head
    "flame": dict(front=["ef01"], back=["ef01"], pivot=dict(front=(4, -18), back=(7, -15)), parent="upper"),
}
# its eyes are slits in both states; only the front view shows the face
SWAPS = {"eyes": dict(front=("head01-overlay", {"open": "head01-eyes-open", "closed": "head01-eyes-closed"}))}

REST = {}
SHUT = {"eyes": "closed"}
def flame(s):
    """The flame's size. Seen from behind it lies over the head, so a flare grows it less there."""
    b = s if s <= 1 else round(1 + (s - 1) * 0.45, 3)
    return {"flame": dict(front=dict(sx=s, sy=s), back=dict(sx=b, sy=b))}
def flinch(f, d):
    """The head jerked back from the foe; from behind only up or down, or it would duck under the flame."""
    return {"head": dict(front=dict(f=f, d=d), back=dict(d=d))}

# flat on its belly: the body spread on the floor, the snout laid down in front of it, the flame gone
def down(squash, head, s=0.0, wide=1.12, keep=0.88):
    # the head keeps its own shape (the body's squash undone on it) and is slid down to the floor
    hs = dict(sy=keep / squash, sx=1 / wide)
    return {"upper": dict(sy=squash, sx=wide), "head": dict(front=dict(x=-head[0], y=head[1], **hs), back=dict(x=head[0], y=head[1], **hs)),
            "hands": dict(front=dict(x=-2, y=3), back=dict(x=2, y=3)), **flame(s), **SHUT}

MOVES = {
    "Attack": dict(length=46, what="crouches as its flame flares, springs at the foe snout first, hops back", poses=[
        (0, REST),
        (3, {"upper": dict(sy=0.93, f=-1), **flame(0.9)}),
        (6, {"all": dict(f=-2), "upper": dict(sy=0.86, f=-1), "head": dict(d=1), **flame(1.15)}),
        (13, {"all": dict(f=-3), "upper": dict(sy=0.83, f=-1), "head": dict(d=1), **flame(1.3)}),
        (16, {"all": dict(f=4, d=-3), "upper": dict(sy=1.06), "head": dict(f=2), **flame(1.3)}),
        (19, {"all": dict(f=11, d=-4), "upper": dict(sy=1.04), "head": dict(f=3), "hands": dict(turn=25), **flame(1.2)}),
        (22, {"all": dict(f=12), "upper": dict(sy=0.9), "head": dict(f=3, d=1), "hands": dict(turn=25), **flame(1.1)}),
        (28, {"all": dict(f=9), "upper": dict(sy=0.95), "head": dict(f=1)}),
        (32, {"all": dict(f=4, d=-3)}),
        (36, {"upper": dict(sy=0.93), **flame(0.92)}),
        (40, REST)]),
    "Hit": dict(length=28, what="knocked back, its flame flaring in fright, shakes, recovers", poses=[
        (0, REST),
        (2, {"all": dict(f=-4), "upper": dict(f=-1, sy=0.94), **flinch(-2, -1), "hands": dict(turn=-25), **flame(1.25), **SHUT}),
        (5, {"all": dict(f=-7), "upper": dict(f=-2, sy=0.92), **flinch(-3, -2), "hands": dict(turn=-35), **flame(1.35), **SHUT}),
        (8, {"all": dict(f=-5), "upper": dict(f=-1, sy=0.96), **flinch(-1, 0), "hands": dict(turn=-20), **flame(1.15), **SHUT}),
        (11, {"all": dict(f=-7), "upper": dict(f=-2, sy=0.93), **flinch(-2, -1), "hands": dict(turn=-30), **flame(1.25), **SHUT}),
        (15, {"all": dict(f=-4), "upper": dict(f=-1), **flinch(-1, 0), **flame(0.85), **SHUT}),
        (19, {"all": dict(f=-2), "upper": dict(sy=0.96), **flame(0.92)}),
        (23, REST)]),
    "Faint": dict(length=56, what="sways as its flame gutters, drops onto its belly with its snout on the floor, the flame out", poses=[
        (0, REST),
        (4, {"upper": dict(f=-2, sy=0.97), "head": dict(f=-1), **flame(0.85), **SHUT}),
        (10, {"upper": dict(f=1, sy=0.95), "head": dict(f=1, d=1), **flame(0.6), **SHUT}),
        (16, {"upper": dict(f=-3, sy=0.94), "head": dict(f=-2, d=-1), "hands": dict(turn=-20), **flame(0.75), **SHUT}),
        (21, {"upper": dict(sy=0.9), "head": dict(d=2), **flame(0.5), **SHUT}),
        (24, down(0.8, (1, 3), 0.3, 1.05, keep=1.0)),
        (27, down(0.6, (3, 7), 0.15)),
        (30, down(0.7, (3, 5), keep=0.95)),
        (34, down(0.64, (3, 6))),
    ]),
}
