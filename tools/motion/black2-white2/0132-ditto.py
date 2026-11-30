SPRITE = "black2-white2/0132-ditto.spu"
# Ditto: a soft blob with no limbs to speak of. Everything it does is squash and stretch about the floor:
# it flattens, springs and splats. The face (two dots and a line, front view only) is never squashed: it
# rides the blob by hand so the dots stay dots.
GROUPS = {
    "blob": dict(front=["body", "hand", "head2"], back=["body01", "l-hand01", "parts01", "r-hand01"],
                 pivot=dict(front=(3, 0), back=(0, 0))),
    "face": dict(front=["eye2", "eye"], back=[], pivot=dict(front=(3, -16), back=(0, -16))),
}
SWAPS = {"eyes": dict(front=("eye2-overlay", {"open": "eye2-eyes-open", "closed": "eye2-eyes-closed"}))}

def blob(sy, sx=None, f=0, d=0, face=0, eyes="open", drop=0):
    """The blob squashed to sy (and spread to keep its bulk unless sx is given), moved f toward the foe and d down;
    the face follows the height of the blob, `face` pixels further toward the foe."""
    if sx is None: sx = round(1 + (1 - sy) * 0.55, 2)
    return {"all": dict(f=f, d=d), "blob": dict(sx=sx, sy=sy), "face": dict(d=round(21 * (1 - sy)) + drop, f=face), "eyes": eyes}
REST = {}

MOVES = {
    "Attack": dict(length=48, what="flattens, springs up and forward, and splats down on the foe", poses=[
        (0, REST),
        (3, blob(0.88)),
        (6, blob(0.74)),
        (12, blob(0.66, f=-2)),
        (16, blob(1.22, f=3, d=-5, face=1)),
        (19, blob(1.3, f=9, d=-9, face=2)),
        (22, blob(1.05, f=13, d=-3, face=2)),
        (24, blob(0.6, f=14, face=2, eyes="closed")),
        (29, blob(0.72, f=14, face=1, eyes="closed")),
        (33, blob(1.12, f=8, d=-4)),
        (37, blob(0.9, f=3)),
        (41, blob(1.05)),
        (44, REST)]),
    "Hit": dict(length=28, what="is knocked flat and back, eyes shut, and wobbles upright", poses=[
        (0, REST),
        (2, blob(0.8, f=-4, face=-2, eyes="closed")),
        (5, blob(0.66, f=-7, face=-3, eyes="closed")),
        (9, blob(0.78, f=-6, face=-2, eyes="closed")),
        (12, blob(1.14, f=-4, face=-1, eyes="closed")),
        (16, blob(0.9, f=-2, eyes="closed")),
        (20, blob(1.05, f=-1)),
        (23, REST)]),
    "Faint": dict(length=56, what="wobbles, sags and melts into a flat puddle", poses=[
        (0, REST),
        (5, blob(1.08, eyes="closed")),
        (10, blob(0.9, eyes="closed")),
        (15, blob(1.04, eyes="closed")),
        (20, blob(0.82, eyes="closed")),
        (25, blob(0.68, eyes="closed")),
        (29, blob(0.58, eyes="closed")),
        (33, blob(0.5, sx=1.3, eyes="closed")),
        (37, blob(0.44, sx=1.38, eyes="closed")),
        (41, blob(0.52, sx=1.34, eyes="closed")),
        (45, blob(0.48, sx=1.36, eyes="closed")),
        (49, blob(0.5, sx=1.36, eyes="closed"))]),
}
