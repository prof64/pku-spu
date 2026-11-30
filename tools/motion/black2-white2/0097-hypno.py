SPRITE = "black2-white2/0097-hypno.spu"
# Hypno: a tall tapir-man with a ruff of fur, a pendulum hanging from one raised fist, the other arm hanging free.
# It attacks by crouching back and lunging with a jab of the free hand, the pendulum swinging behind. Struck, it
# flinches back with the pendulum thrown forward. It faints by buckling at the knees and toppling onto its back.
GROUPS = {
    # everything above the legs: sinks and leans as one, about the hips
    "upper": dict(front=["karada", "kubige", "atama", "te1", "te2", "yubi", "kane"],
                  back=["body", "ke", "head", "r-arm1", "r-arm2", "l-arm1", "l-arm2", "kane"],
                  pivot=dict(front=(2, -18), back=(-1, -18))),
    # the thighs sink with the body in a crouch; shins and feet stay planted
    "thighs": dict(front=["hiza1", "hiza2"], back=["r-foot3", "l-foot3"], pivot=dict(front=(2, -12), back=(-2, -12))),
    "head": dict(front=["atama"], back=["head"], pivot=dict(front=(4, -39), back=(2, -42)), parent="upper"),
    # the free arm, on the foe's side
    "arm": dict(front=["te1"], back=["r-arm2", "r-arm1"], pivot=dict(front=(-8, -39), back=(14, -33)), parent="upper"),
    # the arm that holds the pendulum, and the pendulum hanging from its fist
    "hold": dict(front=["te2", "yubi", "kane"], back=["l-arm2", "l-arm1", "kane"],
                 pivot=dict(front=(15, -36), back=(-11, -36)), parent="upper"),
    "pendulum": dict(front=["kane"], back=["kane"], pivot=dict(front=(20, -44), back=(-18, -45)), parent="hold"),
}
# the back view shows no face
SWAPS = {"eyes": dict(front=("atama-overlay", {"open": "atama-eyes-open", "closed": "atama-eyes-closed"}))}

REST = {}
SHUT = {"eyes": "closed"}

def pose(sink=0, f=0, lean=0, head=(0, 0), arm=0, hold=0, swing=0, shut=False, lift=0):
    """sink: body and thighs drop that many pixels. head: (toward the foe, down). arm: the free arm, degrees
    (negative raises it toward the foe). swing: the pendulum, degrees (negative: its weight toward the foe)."""
    p = {"all": dict(f=f, d=lift), "upper": dict(d=sink, turn=lean), "thighs": dict(d=sink * 0.75),
         "head": dict(f=head[0], d=head[1]), "arm": dict(turn=arm), "hold": dict(turn=hold), "pendulum": dict(turn=swing)}
    if shut: p.update(SHUT)
    return p

# on its back: the whole body a quarter turn away from the foe, lifted so its back rests on the floor
# The arm with the pendulum ends underneath: it folds in along the body so the fist rests on the floor, and the
# pendulum lies flat beside it. The free arm flops down across the body.
def down(lift, f, arm=35, hold=42, swing=0):
    return {"all": dict(front=dict(turn=-90, d=lift - 11, f=f), back=dict(turn=-90, d=lift + 4, f=f)), **SHUT,
            "arm": dict(turn=arm), "hold": dict(turn=hold), "pendulum": dict(turn=swing - hold)}

MOVES = {
    "Attack": dict(length=52, what="crouches back, lunges and jabs its free hand, pendulum swinging behind", poses=[
        (0, REST),
        (3, pose(sink=1, f=-1, arm=8, swing=-12)),
        (7, pose(sink=3, f=-3, lean=-3, arm=18, head=(-1, 0), swing=-28)),
        (13, pose(sink=4, f=-4, lean=-5, arm=26, head=(-2, 0), swing=-38)),
        (18, pose(sink=1, f=3, lean=2, arm=-15, head=(1, 0), swing=0, lift=-2)),
        (21, pose(sink=0, f=8, lean=6, arm=-52, head=(3, 1), hold=-6, swing=35, lift=-3)),
        (24, pose(sink=2, f=10, lean=8, arm=-66, head=(3, 2), hold=-8, swing=50)),
        (30, pose(sink=2, f=9, lean=6, arm=-60, head=(3, 2), hold=-6, swing=30)),
        (35, pose(sink=1, f=6, lean=2, arm=-30, head=(1, 0), swing=-15)),
        (40, pose(sink=1, f=2, arm=-8, swing=-25)),
        (44, pose(swing=10)),
        (47, REST)]),
    "Hit": dict(length=30, what="flinches back with its eyes shut, pendulum thrown forward", poses=[
        (0, REST),
        (2, pose(f=-4, lean=-5, head=(-2, 0), arm=-18, hold=8, swing=-35, shut=True)),
        (5, pose(f=-7, lean=-8, sink=1, head=(-3, 1), arm=-30, hold=12, swing=-55, shut=True)),
        (9, pose(f=-5, lean=-4, head=(-2, 0), arm=-16, hold=6, swing=-20, shut=True)),
        (13, pose(f=-6, lean=-6, head=(-2, 1), arm=-22, hold=8, swing=25, shut=True)),
        (18, pose(f=-3, lean=-2, head=(-1, 0), arm=-8, swing=-12, shut=True)),
        (22, pose(f=-1, swing=8)),
        (25, REST)]),
    "Faint": dict(length=60, what="sways, buckles at the knees, then topples onto its back and lies still", poses=[
        (0, REST),
        (5, pose(lean=4, head=(1, 1), swing=-20, shut=True)),
        (11, pose(lean=-4, sink=1, head=(-1, 1), arm=8, swing=25, shut=True)),
        (17, pose(lean=5, sink=3, head=(1, 2), arm=12, swing=-25, shut=True)),
        (23, pose(lean=-7, sink=5, head=(-2, 3), arm=16, hold=10, swing=20, shut=True)),
        (27, {"all": dict(turn=-30, d=-3, f=3), **SHUT, "arm": dict(turn=10), "hold": dict(turn=14), "pendulum": dict(turn=16)}),
        (30, {"all": dict(turn=-62, d=-14, f=7), **SHUT, "arm": dict(turn=20), "hold": dict(turn=30), "pendulum": dict(turn=20)}),
        (33, down(-18, 10, arm=25, swing=10)),
        (36, down(-21, 10, arm=20, swing=14)),
        (40, down(-18, 10)),
    ]),
}
