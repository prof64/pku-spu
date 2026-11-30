SPRITE = "black2-white2/0096-drowzee.spu"
# Drowzee: a squat tapir on two legs, one arm raised and pointing at the foe. It attacks with a Pound:
# rears back with the arm cocked, lunges and chops it down. Struck, it flinches back. It faints onto its back.
GROUPS = {
    # everything above the legs: sinks, squashes and leans as one, about the hips
    "upper": dict(front=["karada", "atama", "te1", "te2"], back=["body01", "head01", "r-arm01", "l-arm01"],
                  pivot=dict(front=(5, -12), back=(-7, -10))),
    # the thighs sink with the body in a crouch; the feet stay planted
    "thighs": dict(front=["asi1", "asi3"], back=["r-leg01", "l-leg01"], pivot=dict(front=(5, -8), back=(-7, -8))),
    "head": dict(front=["atama"], back=["head01"], pivot=dict(front=(5, -34), back=(0, -37)), parent="upper"),
    # the raised, pointing arm (the one nearer the foe)
    "arm": dict(front=["te2"], back=["r-arm01"], pivot=dict(front=(-8, -39), back=(5, -32)), parent="upper"),
    # the other hand, held at the belly
    "hand": dict(front=["te1"], back=["l-arm01"], pivot=dict(front=(12, -29), back=(-11, -33)), parent="upper"),
}
SWAPS = {"eyes": dict(front=("atama-overlay", {"open": "atama-eyes-open", "closed": "atama-eyes-closed"}),
                      back=("head01-overlay", {"open": "head01-eyes-open", "closed": "head01-eyes-closed"}))}

REST = {}
SHUT = {"eyes": "closed"}

def pose(sink=0, f=0, lean=0, sy=1.0, head=(0, 0), arm=0, hand=0, shut=False, lift=0):
    """sink: the body and thighs drop that many pixels. head: (toward the foe, down). arm, hand: degrees toward the foe."""
    p = {"all": dict(f=f, d=lift), "upper": dict(d=sink, turn=lean, sy=sy), "thighs": dict(d=sink * 0.7),
         "head": dict(f=head[0], d=head[1]), "arm": dict(turn=arm), "hand": dict(turn=hand)}
    if shut: p.update(SHUT)
    return p

# on its back: the whole body a quarter turn away from the foe, lifted so its back rests on the floor
def down(lift, f, arm=-20, hand=20):
    # toward the foe is down the screen in the front view and up it in the back view: the front needs more lift
    return {"all": dict(front=dict(turn=-90, d=lift - 7, f=f), back=dict(turn=-90, d=lift + 3, f=f)), **SHUT, "arm": dict(turn=arm), "hand": dict(turn=hand)}

MOVES = {
    "Attack": dict(length=50, what="rears back with its arm cocked, lunges and chops it down", poses=[
        (0, REST),
        (3, pose(sink=1, f=-1, arm=-12, head=(-1, 0))),
        (7, pose(sink=3, f=-3, lean=-4, arm=-28, head=(-2, 0), hand=-10)),
        (13, pose(sink=4, f=-4, lean=-6, arm=-40, head=(-2, 1), hand=-14)),
        (18, pose(sink=1, f=4, lean=2, arm=-10, head=(1, 0), lift=-2)),
        (21, pose(sink=0, f=11, lean=6, arm=45, head=(3, 1), hand=12, lift=-3)),
        (24, pose(sink=3, f=12, lean=8, arm=75, head=(3, 2), hand=16)),
        (30, pose(sink=3, f=11, lean=6, arm=68, head=(3, 2), hand=14)),
        (35, pose(sink=1, f=6, lean=2, arm=35, head=(1, 0), hand=6)),
        (40, pose(sink=1, f=2, arm=12)),
        (44, REST)]),
    "Hit": dict(length=30, what="flinches back with its eyes shut, arm flung up", poses=[
        (0, REST),
        (2, pose(f=-4, lean=-5, sy=0.96, head=(-2, 0), arm=-22, hand=-12, shut=True)),
        (5, pose(f=-7, lean=-8, sy=0.94, head=(-3, 1), arm=-34, hand=-18, shut=True)),
        (9, pose(f=-5, lean=-4, head=(-2, 0), arm=-20, hand=-10, shut=True)),
        (13, pose(f=-6, lean=-6, head=(-2, 1), arm=-26, hand=-14, shut=True)),
        (18, pose(f=-3, lean=-2, head=(-1, 0), arm=-10, hand=-5, shut=True)),
        (22, pose(f=-1, arm=-4)),
        (25, REST)]),
    "Faint": dict(length=58, what="sways, its arm drops, then it topples onto its back and lies still", poses=[
        (0, REST),
        (5, pose(lean=4, head=(1, 1), arm=20, shut=True)),
        (11, pose(lean=-4, sink=1, head=(-1, 1), arm=45, shut=True)),
        (17, pose(lean=5, sink=2, head=(1, 2), arm=70, hand=10, shut=True)),
        (23, pose(lean=-7, sink=3, head=(-2, 2), arm=60, hand=10, shut=True)),
        (27, {"all": dict(turn=-30, d=-3, f=4), **SHUT, "arm": dict(turn=30), "hand": dict(turn=10)}),
        (30, {"all": dict(turn=-62, d=-12, f=9), **SHUT, "arm": dict(turn=0), "hand": dict(turn=15)}),
        (33, down(-22, 12)),
        (36, down(-25, 12, arm=-28, hand=26)),
        (40, down(-22, 12)),
    ]),
}
