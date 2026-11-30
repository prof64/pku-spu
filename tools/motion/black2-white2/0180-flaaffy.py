SPRITE = "black2-white2/0180-flaaffy.spu"
# Flaaffy: a pink two-legged sheep with a wool head and collar, stubby arms and a tail tipped with a blue orb.
# It hops in with a punch, is knocked back with its eyes shut and arms flung up, and topples over onto its side.
GROUPS = {
    # body, collar and head squash together about the hips; feet (and their toes) stay planted
    "upper": dict(front=["body-a", "body-kubi-a", "head-a"], back=["body", "ke", "atama", "kao"],
                  pivot=dict(front=(1, -8), back=(-1, -8))),
    # the head and collar slide over the body to lean (sliding keeps their pixels; turning would not)
    "head": dict(front=["head-a"], back=["atama", "kao"], pivot=dict(front=(-2, -30), back=(-3, -33)), parent="upper"),
    "collar": dict(front=["body-kubi-a"], back=["ke"], pivot=dict(front=(3, -22), back=(-3, -26)), parent="upper"),
    # arms and tail turn, so they never take the squash (a squashed part that turns goes jagged): `pose` moves them along
    "near": dict(front=["hand-r-a"], back=["hand"], pivot=dict(front=(-8, -25), back=(8, -24))),
    "far": dict(front=["hand-l-a"], back=[], pivot=dict(front=(5, -24), back=(0, 0))),
    "tail": dict(front=["tail-a"], back=["o"], pivot=dict(front=(8, -13), back=(-5, -9))),
    # the orb rides the tail's tip but turns back, so it stays round (a turned orb goes jagged)
    "orb": dict(front=["tail-ball-a"], back=["tama"], pivot=dict(front=(20, -27), back=(-23, -17)), parent="tail"),
}
# only the front view shows its eyes
SWAPS = {"eyes": dict(front=("head-a-overlay", {"open": "head-a-eyes-open", "closed": "head-a-eyes-closed"}))}

# how far each root sits above the hips, per view: a squash of the upper body carries it down by that much
UP = dict(near=dict(front=17, back=16), far=dict(front=16, back=16), tail=dict(front=5, back=1))
V = ("front", "back")

def pose(f=0, lift=0, sy=1.0, sx=1.0, lean=0, hd=0, near=0, nf=0, far=0, tail=0, shut=False, **more):
    """f, lift: the whole of it toward the foe and off the floor. sy, sx: the upper body squashing about the hips.
    lean: pixels the head slides toward the foe (the collar and arms half as far). hd: the head down.
    near, far, tail: degrees toward the foe for the near arm, the far arm and the tail; nf: the near arm's reach."""
    p = {"all": dict(f=f, d=-lift), "upper": dict(sy=sy, sx=sx), "head": dict(f=lean, d=hd), "collar": dict(f=lean / 2),
         "near": {v: dict(turn=near, f=nf + lean / 2, d=UP["near"][v] * (1 - sy)) for v in V},
         "far": {v: dict(turn=far, f=lean / 2, d=UP["far"][v] * (1 - sy)) for v in V},
         "tail": {v: dict(turn=tail, d=UP["tail"][v] * (1 - sy)) for v in V}, "orb": dict(turn=-tail)}
    if shut: p["eyes"] = "closed"
    p.update(more)
    return p

REST = {}

MOVES = {
    "Attack": dict(length=50, what="leans back winding up its near arm, hops in with a punch, hops back", poses=[
        (0, REST),
        (4, pose(f=-2, sy=0.97, lean=-2, near=-30, far=-10, tail=-8)),
        (8, pose(f=-4, sy=0.93, sx=1.03, lean=-3, hd=1, near=-70, far=-20, tail=-14)),
        (14, pose(f=-5, sy=0.9, sx=1.04, lean=-4, hd=1, near=-80, far=-25, tail=-16)),
        (17, pose(f=5, lift=3, sy=1.04, sx=0.98, lean=2, near=-20, nf=1, far=-30, tail=-24)),
        (20, pose(f=12, lift=1, lean=3, near=5, nf=1, far=-35, tail=-16)),
        (23, pose(f=12, sy=0.95, sx=1.03, lean=2, near=12, nf=1, far=-30, tail=10)),
        (29, pose(f=11, sy=0.97, lean=1, near=8, nf=1, far=-20, tail=16)),
        (33, pose(f=6, lift=2, sy=1.02, near=-5, far=-10, tail=6)),
        (37, pose(f=2, sy=0.95, sx=1.02, near=-5, tail=-6)),
        (42, pose(sy=0.98, tail=-2)),
        (46, REST)]),
    "Hit": dict(length=30, what="is knocked back with its eyes shut and arms flung up, then steadies", poses=[
        (0, REST),
        (2, pose(f=-6, lift=1, sy=0.95, sx=1.03, lean=-3, near=-40, far=40, tail=10, shut=True)),
        (5, pose(f=-8, lift=2, sy=0.97, lean=-4, near=-55, far=50, tail=14, shut=True)),
        (9, pose(f=-6, sy=0.94, sx=1.03, lean=-2, near=-30, far=30, tail=5, shut=True)),
        (13, pose(f=-7, sy=0.96, lean=-3, near=-40, far=35, tail=9, shut=True)),
        (17, pose(f=-4, sy=0.98, lean=-1, near=-15, far=10, tail=4)),
        (22, pose(f=-1, tail=-3)),
        (26, REST)]),
}

# Faint: it sways, its knees give, and it topples away from the foe onto its side. The whole of it turns a
# quarter about the feet; per view it is slid along the floor to stay in the frame and lifted so its flank
# rests on the floor. The tail is folded so it lies along the floor instead of through it.
def down(turn, x, lift, tail, near, far, sy=1.0):
    p = pose(sy=sy, tail=0, near=near, far=far, shut=True)
    p["all"] = {"front": dict(turn=turn, x=x["front"], d=-lift["front"]), "back": dict(turn=turn, x=x["back"], d=-lift["back"])}
    p["tail"] = {v: dict(turn=tail[v], d=UP["tail"][v] * (1 - sy)) for v in V}
    p["orb"] = {v: dict(turn=-tail[v]) for v in V}
    return p

LIE_X = dict(front=-10, back=8)
LIE_UP = dict(front=10, back=13)
# lying down, the tail lies along the floor past its feet (it flails up over its hips on the way down, so it
# never passes through the floor), and the arms flop across its body
TAIL_LIE = dict(front=225, back=246)
MOVES["Faint"] = dict(length=60, what="sways with its eyes shut, its knees give, topples onto its side and lies still", poses=[
    (0, REST),
    (5, pose(sy=0.98, hd=1, shut=True)),
    (10, pose(f=-1, sy=0.97, lean=-2, hd=1, near=10, far=-10, shut=True)),
    (15, pose(f=1, sy=0.97, lean=2, hd=1, near=15, far=-15, tail=-6, shut=True)),
    (20, pose(sy=0.92, sx=1.03, lean=-1, hd=1, near=20, far=-20, tail=-10, shut=True)),
    (24, down(-30, dict(front=-2, back=2), dict(front=2, back=2), dict(front=40, back=50), 40, -40, sy=0.95)),
    (27, down(-60, dict(front=-6, back=5), dict(front=6, back=8), dict(front=105, back=130), 90, -90)),
    (30, down(-90, LIE_X, dict(front=LIE_UP["front"] + 3, back=LIE_UP["back"] + 3), TAIL_LIE, 140, -140)),
    (33, down(-90, LIE_X, LIE_UP, TAIL_LIE, 150, -150)),
    (36, down(-90, LIE_X, dict(front=LIE_UP["front"] + 1, back=LIE_UP["back"] + 1), TAIL_LIE, 150, -150)),
    (39, down(-90, LIE_X, LIE_UP, TAIL_LIE, 150, -150))])
