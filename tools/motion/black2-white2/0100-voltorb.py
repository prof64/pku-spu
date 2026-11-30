SPRITE = "black2-white2/0100-voltorb.spu"
# Voltorb: a ball with a glare. It attacks by rolling back a quarter turn and spinning into the foe,
# is knocked back squashed when struck, and faints by rolling over onto its side, face up, and sagging flat.
GROUPS = {
    # the whole ball, turning about its own middle (so a roll stays on the floor)
    "ball": dict(front=["part-0", "part-1"], back=["eye1", "body"], pivot=dict(front=(1, -15), back=(0, -15))),
}
SWAPS = {"eyes": dict(front=("part-0-overlay", {"open": "part-0-eyes-open", "closed": "part-0-eyes-closed"}),
                      back=("eye1-overlay", {"open": "eye1-eyes-open", "closed": "eye1-eyes-closed"}))}
R = 15

def ball(turn=0, s=1.0, w=None, f=0, d=0, shut=False):
    """The ball turned (quarter turns are exact), squashed to height s and width w on screen, its underside kept on the floor."""
    if w is None: w = 1 + (1 - s) * 0.6
    sx, sy = (w, s) if turn % 180 == 0 else (s, w)
    pose = {"ball": dict(turn=turn, sx=round(sx, 3), sy=round(sy, 3), f=f, d=round(d + R * (1 - s)))}
    if shut: pose["eyes"] = "closed"
    return pose

REST = {}
MOVES = {
    "Attack": dict(length=50, what="rocks back a quarter turn, spins forward into the foe, bounces back", poses=[
        (0, REST), (3, ball(s=0.93)), (6, ball(s=0.86, f=-2)),
        (10, ball(turn=-90, s=0.9, f=-6)), (15, ball(turn=-90, s=0.86, f=-7)),
        (19, ball(turn=0, s=1.04, w=1.0, f=-2)), (21, ball(turn=90, f=3)), (23, ball(turn=180, f=8)),
        (25, ball(turn=270, f=12)), (27, ball(turn=0, s=1.08, w=0.84, f=14)),
        (30, ball(s=1.03, w=0.92, f=13)), (33, ball(f=9, d=-4)), (37, ball(f=4, d=-3)),
        (41, ball(s=0.9)), (44, ball(s=1.03, w=0.98)), (46, REST)]),
    "Hit": dict(length=30, what="knocked back squashed, eyes shut, hops and settles", poses=[
        (0, REST), (2, ball(s=1.08, w=0.84, f=-3, shut=True)), (4, ball(s=1.03, w=0.94, f=-8, d=-3, shut=True)),
        (7, ball(s=0.86, f=-10, shut=True)), (11, ball(s=0.95, f=-9, shut=True)),
        (14, ball(f=-10, shut=True)), (17, ball(f=-8, shut=True)), (20, ball(f=-5, d=-2)),
        (23, ball(s=0.93, f=-2)), (26, REST)]),
    "Faint": dict(length=60, what="sags, wobbles, rolls over onto its side face up and flattens", poses=[
        (0, REST), (5, ball(s=0.93, shut=True)), (10, ball(s=0.97, f=2, shut=True)),
        (15, ball(s=0.92, f=-2, shut=True)), (20, ball(s=0.96, f=1, shut=True)),
        (25, ball(turn=-45, f=-2, shut=True)), (28, ball(turn=-90, f=-4, shut=True)),
        (31, ball(turn=-90, s=0.84, f=-5, shut=True)), (35, ball(turn=-90, s=0.95, f=-5, d=-2, shut=True)),
        (39, ball(turn=-90, s=0.82, f=-5, shut=True)), (44, ball(turn=-90, s=0.88, f=-5, shut=True)),
        (49, ball(turn=-90, s=0.8, w=1.14, f=-5, shut=True))]),
}
