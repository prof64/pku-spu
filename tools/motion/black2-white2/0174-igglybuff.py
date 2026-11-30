SPRITE = "black2-white2/0174-igglybuff.spu"
# Igglybuff: a soft bouncy ball, one drawing per view. It attacks with a bounce and a body slam,
# is knocked back squashed when struck, and tips over onto its back and sags flat.
GROUPS = {
    # the whole ball, squashing about its feet inside the "all" that slides and tips it
    "ball": dict(front=["body"], back=["atama"], pivot=dict(front=(0, 0), back=(0, 0))),
}
# the back view has no face
SWAPS = {"eyes": dict(front=("body-overlay", {"open": "body-eyes-open", "closed": "body-eyes-closed"}))}

REST = {}
SHUT = {"eyes": "closed"}
def sq(sx, sy): return {"ball": dict(sx=sx, sy=sy)}
# on its back: turned a quarter away from the foe, lifted so the flank rests on the floor; sx is its height now
def down(flat=1.0, hop=0, f=-4):
    # the flank on the floor is 11 pixels from the feet in front, 14 behind
    return {"all": dict(front=dict(turn=-90, d=-round(11 * flat) - hop, f=f), back=dict(turn=-90, d=-round(14 * flat) - hop, f=f)),
            "ball": dict(sx=flat), **SHUT}

MOVES = {
    "Attack": dict(length=50, what="squashes down, springs up and forward into a body slam, bounces back", poses=[
        (0, REST), (3, {"all": dict(f=-1), **sq(1.06, 0.92)}),
        (6, {"all": dict(f=-3), **sq(1.14, 0.80), **SHUT}),
        (14, {"all": dict(f=-3), **sq(1.16, 0.78), **SHUT}),
        (17, {"all": dict(f=3, d=-9), **sq(0.90, 1.14)}),
        (20, {"all": dict(f=9, d=-12), **sq(0.94, 1.08)}),
        (23, {"all": dict(f=13, d=-4), **sq(1.0, 1.0)}),
        (25, {"all": dict(f=13), **sq(1.16, 0.80)}),
        (30, {"all": dict(f=12), **sq(1.08, 0.90)}),
        (33, {"all": dict(f=7, d=-6), **sq(0.94, 1.08)}),
        (37, {"all": dict(f=2, d=-3)}),
        (40, sq(1.08, 0.90)), (44, REST)]),
    "Hit": dict(length=28, what="knocked back and squashed, eyes shut, wobbles upright", poses=[
        (0, REST), (2, {"all": dict(f=-5), **sq(0.90, 1.04), **SHUT}),
        (5, {"all": dict(f=-8), **sq(1.14, 0.84), **SHUT}),
        (9, {"all": dict(f=-7), **sq(0.94, 1.06), **SHUT}),
        (12, {"all": dict(f=-6), **sq(1.08, 0.92), **SHUT}),
        (16, {"all": dict(f=-3), **sq(0.97, 1.03), **SHUT}),
        (20, {"all": dict(f=-1), **sq(1.04, 0.96)}), (24, REST)]),
    "Faint": dict(length=58, what="wobbles, tips over onto its back, bounces once and sags flat", poses=[
        (0, REST), (5, {"all": dict(f=2), **sq(1.06, 0.94), **SHUT}),
        (11, {"all": dict(f=-2), **sq(0.96, 1.04), **SHUT}),
        (17, {"all": dict(f=1), **sq(1.10, 0.88), **SHUT}),
        (23, {"all": dict(turn=-30, d=-3, f=-2), **SHUT}),
        (26, {"all": dict(turn=-60, d=-8, f=-3), **SHUT}),
        (29, down(0.82)), (33, down(1.04, hop=4)), (37, down(0.80)),
        (42, down(0.68)), (47, down(0.74))]),
}
