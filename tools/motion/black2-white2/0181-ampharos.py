SPRITE = "black2-white2/0181-ampharos.spu"
# Ampharos: a tall yellow biped with a long striped neck, short arms and a tail tipped with a red orb.
# It raises its near arm and chops down with it as it lunges (a Thunder Punch), is knocked back with its eyes
# shut and arms flung up, and topples over onto its side.
V = ("front", "back")
GROUPS = {
    "body": dict(front=["body01"], back=["body01"], pivot=dict(front=(2, -12), back=(0, -12))),
    # the neck leans (it is thin enough to turn); the head rides on its tip but turns back, so it stays upright
    "neck": dict(front=["neck01"], back=["neck01"], pivot=dict(front=(0, -41), back=(2, -35))),
    "head": dict(front=["head01"], back=["head01"], pivot=dict(front=(0, -48), back=(5, -47)), parent="neck"),
    # the arm toward the foe, and the other one
    "near": dict(front=["r-arm01"], back=["r-arm01"], pivot=dict(front=(-4, -35), back=(6, -30))),
    "far": dict(front=["l-arm01"], back=["l-arm01"], pivot=dict(front=(4, -36), back=(-3, -31))),
    "tail": dict(front=["tail01"], back=["tail01"], pivot=dict(front=(11, -13), back=(-5, -10))),
    "legs": dict(front=["l-leg01"], back=["l-leg01", "l-foot01"], pivot=dict(front=(2, 0), back=(0, 0))),
    # the leg that ends on top when it falls, so it can rest on the other one
    "top-leg": dict(front=["r-leg01"], back=["r-leg01", "r-foot01"], pivot=dict(front=(-5, -24), back=(6, -18)), parent="legs"),
}
SWAPS = {"eyes": dict(front=("head01-overlay", {"open": "head01-eyes-open", "closed": "head01-eyes-closed"}),
                      back=("head01-overlay", {"open": "head01-eyes-open", "closed": "head01-eyes-closed"}))}

# Parts that ride on the body never take its squash (a squashed part that turns goes jagged): `amp` carries
# their roots down by hand. HIP: how high the hips sit (bent legs lower them); UP: each root above the hips.
HIP = dict(front=12, back=12)
UP = dict(neck=dict(front=29, back=23), near=dict(front=23, back=18), far=dict(front=24, back=19), tail=dict(front=1, back=0))

def amp(f=0, lift=0, sy=1.0, sx=1.0, legs=1.0, lean=0, near=0, far=0, tail=0, shut=False):
    """f, lift: the whole of it toward the foe and off the floor. sy, sx: the body squashing about the hips;
    legs: the legs bending (squashed about the floor). lean: degrees the neck leans toward the foe.
    near, far, tail: degrees toward the foe for the near arm, the far arm and the tail."""
    hip = {v: HIP[v] * (1 - legs) for v in V}
    p = {"all": dict(f=f, d=-lift), "legs": dict(sy=legs), "body": {v: dict(sy=sy, sx=sx, d=hip[v]) for v in V},
         "head": dict(turn=-lean)}
    for g, turn in (("neck", lean), ("near", near), ("far", far), ("tail", tail)):
        p[g] = {v: dict(turn=turn, d=hip[v] + UP[g][v] * (1 - sy)) for v in V}
    if shut: p["eyes"] = "closed"
    return p

REST = {}

MOVES = {
    "Attack": dict(length=50, what="rears back with its near arm raised, lunges and chops down with it, steps back", poses=[
        (0, REST),
        (4, amp(f=-2, sy=0.97, legs=0.97, lean=-8, near=-30, far=-8, tail=-8)),
        (8, amp(f=-4, sy=0.94, sx=1.02, legs=0.94, lean=-15, near=-70, far=-15, tail=-14)),
        (14, amp(f=-5, sy=0.93, sx=1.03, legs=0.92, lean=-18, near=-80, far=-18, tail=-16)),
        (17, amp(f=5, lift=2, sy=1.03, sx=0.98, lean=10, near=-20, far=10, tail=-22)),
        (20, amp(f=11, lean=18, near=30, far=25, tail=-14)),
        (23, amp(f=11, sy=0.96, sx=1.02, legs=0.95, lean=20, near=38, far=25, tail=10)),
        (29, amp(f=10, sy=0.97, legs=0.97, lean=14, near=32, far=18, tail=16)),
        (33, amp(f=5, lift=1, lean=5, near=5, far=5, tail=6)),
        (38, amp(f=1, sy=0.97, legs=0.96, lean=-3, near=-6, tail=-6)),
        (43, amp(sy=0.99, tail=-2)),
        (46, REST)]),
    "Hit": dict(length=30, what="is knocked back with its eyes shut and arms flung up, then steadies", poses=[
        (0, REST),
        (2, amp(f=-6, lift=1, sy=0.96, sx=1.03, lean=-18, near=-40, far=40, tail=8, shut=True)),
        (5, amp(f=-8, lift=2, sy=0.97, lean=-24, near=-55, far=50, tail=12, shut=True)),
        (9, amp(f=-6, sy=0.95, sx=1.02, legs=0.95, lean=-12, near=-30, far=30, tail=4, shut=True)),
        (13, amp(f=-7, sy=0.97, lean=-18, near=-40, far=35, tail=8, shut=True)),
        (17, amp(f=-4, sy=0.98, lean=-6, near=-15, far=10, tail=4)),
        (22, amp(f=-1, tail=-3)),
        (26, REST)]),
}

# Faint: it sways, its knees give, and it topples away from the foe onto its side. The whole of it turns a
# quarter about the feet; per view it is slid along the floor to stay in the frame and lifted so its flank
# rests on the floor. Its arms flop along its body and its tail along the floor past its feet; each swings
# up and over on the way down, never through the floor.
def down(turn, x, lift, near, far, tail, legs=1.0, leg=0):
    p = amp(legs=legs, shut=True)
    p["top-leg"] = dict(turn=leg)
    p["all"] = {v: dict(turn=turn, x=x[v], d=-lift[v]) for v in V}
    hip = {v: HIP[v] * (1 - legs) for v in V}
    for g, t in (("near", near), ("far", far), ("tail", tail)):
        p[g] = {v: dict(turn=t[v], d=hip[v]) for v in V}
    return p

LIE_X = dict(front=-12, back=6)
LIE_UP = dict(front=15, back=12)
NEAR_LIE = dict(front=-103, back=-115)
FAR_LIE = dict(front=112, back=95)
TAIL_LIE = dict(front=225, back=266)
def up(n): return {v: LIE_UP[v] + n for v in V}

MOVES["Faint"] = dict(length=62, what="sways with its eyes shut, its knees give, topples onto its side and lies still", poses=[
    (0, REST),
    (5, amp(sy=0.98, lean=-6, near=8, far=-8, shut=True)),
    (10, amp(f=-1, sy=0.97, lean=-12, near=12, far=-12, tail=-6, shut=True)),
    (15, amp(f=1, sy=0.97, lean=6, near=15, far=-15, tail=-10, shut=True)),
    (20, amp(sy=0.95, sx=1.02, legs=0.85, lean=-4, near=20, far=-20, tail=-12, shut=True)),
    (24, down(-30, dict(front=-3, back=2), dict(front=3, back=3),
              dict(front=-35, back=-38), dict(front=40, back=30), dict(front=40, back=60), legs=0.9)),
    (27, down(-60, dict(front=-8, back=4), dict(front=9, back=8),
              dict(front=-70, back=-77), dict(front=80, back=60), dict(front=105, back=150))),
    (30, down(-90, LIE_X, up(3), NEAR_LIE, FAR_LIE, TAIL_LIE, leg=10)),
    (33, down(-90, LIE_X, LIE_UP, NEAR_LIE, FAR_LIE, TAIL_LIE, leg=20)),
    (36, down(-90, LIE_X, up(1), NEAR_LIE, FAR_LIE, TAIL_LIE, leg=20)),
    (39, down(-90, LIE_X, LIE_UP, NEAR_LIE, FAR_LIE, TAIL_LIE, leg=22))])
