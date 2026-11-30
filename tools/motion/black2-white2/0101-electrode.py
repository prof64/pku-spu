SPRITE = "black2-white2/0101-electrode.spu"
# Electrode: a big grinning ball. It attacks by squashing down, bouncing up and slamming onto the foe,
# is knocked back squashed when struck, and faints by rolling over onto its side, face up, and sagging flat.
GROUPS = {
    # the whole ball with its brows and mouth, turning about its own middle (so a roll stays on the floor)
    "ball": dict(front=["kao", "kuti", "mayu1", "mayu2"], back=["body", "mouth", "eyebrow"],
                 pivot=dict(front=(2, -23), back=(0, -23))),
}
SWAPS = {"eyes": dict(front=("kao-overlay", {"open": "kao-eyes-open", "closed": "kao-eyes-closed"}),
                      back=("body-overlay", {"open": "body-eyes-open", "closed": "body-eyes-closed"}))}
R = 23

def ball(turn=0, s=1.0, w=None, f=0, d=0, shut=False):
    """The ball turned (quarter turns are exact), squashed to height s and width w on screen, its underside kept on the floor."""
    if w is None: w = 1 + (1 - s) * 0.6
    sx, sy = (w, s) if turn % 180 == 0 else (s, w)
    pose = {"ball": dict(turn=turn, sx=round(sx, 3), sy=round(sy, 3), f=f, d=round(d + R * (1 - s)))}
    if shut: pose["eyes"] = "closed"
    return pose

REST = {}
MOVES = {
    "Attack": dict(length=54, what="squashes down, bounces up and slams onto the foe, bounces back", poses=[
        (0, REST), (3, ball(s=0.94)), (6, ball(s=0.86, f=-2)), (12, ball(s=0.8, f=-3)),
        (17, ball(s=1.1, w=0.94, f=1, d=-5)), (19, ball(s=1.06, w=0.96, f=5, d=-13)),
        (21, ball(f=9, d=-16)), (23, ball(s=1.08, w=0.95, f=12, d=-8)),
        (25, ball(s=0.78, w=1.14, f=13)), (29, ball(s=0.86, f=13)),
        (33, ball(s=1.04, w=0.98, f=9, d=-6)), (37, ball(f=4, d=-4)),
        (41, ball(s=0.88)), (45, ball(s=1.03, w=0.98)), (48, REST)]),
    "Hit": dict(length=32, what="knocked back squashed, eyes shut, rocks and settles", poses=[
        (0, REST), (2, ball(s=1.07, w=0.85, f=-3, shut=True)), (4, ball(s=1.03, w=0.93, f=-8, d=-4, shut=True)),
        (7, ball(s=0.84, f=-11, shut=True)), (11, ball(s=0.94, f=-10, shut=True)),
        (14, ball(f=-11, shut=True)), (17, ball(f=-9, shut=True)), (20, ball(f=-10, shut=True)),
        (23, ball(f=-5, d=-2)), (26, ball(s=0.93, f=-2)), (29, REST)]),
    "Faint": dict(length=62, what="sags, wobbles, rolls over onto its side face up and flattens", poses=[
        (0, REST), (5, ball(s=0.93, shut=True)), (10, ball(s=0.97, f=2, shut=True)),
        (15, ball(s=0.91, f=-2, shut=True)), (20, ball(s=0.96, f=1, shut=True)),
        (25, ball(turn=-45, f=-2, shut=True)), (28, ball(turn=-90, f=-5, shut=True)),
        (31, ball(turn=-90, s=0.84, f=-6, shut=True)), (35, ball(turn=-90, s=0.95, f=-6, d=-3, shut=True)),
        (39, ball(turn=-90, s=0.82, f=-6, shut=True)), (44, ball(turn=-90, s=0.88, f=-6, shut=True)),
        (50, ball(turn=-90, s=0.8, w=1.13, f=-6, shut=True))]),
}
