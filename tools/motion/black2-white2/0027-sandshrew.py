SPRITE = "black2-white2/0027-sandshrew.spu"
# Sandshrew: a small armored shrew on two feet. It scratches with a hop, flinches back when struck,
# and topples over backward onto its shell.
GROUPS = {
    # everything above the legs: squashes as one about the hips
    "upper": dict(front=["body", "head", "handr", "handl", "tail"],
                  back=["body01", "head01", "r-arm01", "tail01"],
                  pivot=dict(front=(2, -6), back=(-3, -6))),
    "head": dict(front=["head"], back=["head01"], pivot=dict(front=(-2, -22), back=(3, -24)), parent="upper"),
    # the arm on the foe's side: the one that scratches
    "claw": dict(front=["handl"], back=["r-arm01"], pivot=dict(front=(-7, -24), back=(7, -23)), parent="upper"),
    "arm": dict(front=["handr"], back=[], pivot=dict(front=(8, -22), back=(0, 0)), parent="upper"),
    "tail": dict(front=["tail"], back=["tail01"], pivot=dict(front=(5, -9), back=(-7, -11)), parent="upper"),
}
SWAPS = {"eyes": dict(front=("head-overlay", {"open": "head-eyes-open", "closed": "head-eyes-closed"}),
                      back=("head01-overlay", {"open": "head01-eyes-open", "closed": "head01-eyes-closed"}))}

REST = {}
SHUT = {"eyes": "closed"}
def crouch(sy, back): return {"all": dict(f=-back), "upper": dict(sy=sy), "head": dict(f=-1, d=1),
                              "claw": dict(turn=140), "arm": dict(turn=25), "tail": dict(turn=18)}
# on its back: the whole body a quarter turn away from the foe, lifted so the shell rests on the floor
def down(lift, tail=-128, arms=-40):
    return {"all": dict(turn=-90, d=lift, f=-2), **SHUT, "tail": dict(front=dict(turn=tail), back=dict(turn=tail + 14)), "claw": dict(turn=arms), "arm": dict(turn=arms)}

MOVES = {
    "Attack": dict(length=46, what="crouches with a claw raised, hops in and scratches down, hops back", poses=[
        (0, REST), (3, {"upper": dict(sy=0.95), "claw": dict(turn=60), "tail": dict(turn=8)}),
        (6, crouch(0.87, 2)), (13, crouch(0.81, 4)),
        (16, {"all": dict(f=4, d=-3), "upper": dict(sy=1.05), "head": dict(f=1), "claw": dict(turn=-150), "tail": dict(turn=-12)}),
        (18, {"all": dict(f=9, d=-4), "upper": dict(sy=1.04), "head": dict(f=2), "claw": dict(turn=-100), "tail": dict(turn=-22)}),
        (21, {"all": dict(f=11), "upper": dict(sy=0.9), "head": dict(f=2, d=1), "claw": dict(turn=-40), "arm": dict(turn=-20), "tail": dict(turn=-10)}),
        (27, {"all": dict(f=11), "upper": dict(sy=0.95), "head": dict(f=1), "claw": dict(turn=-20), "tail": dict(turn=6)}),
        (31, {"all": dict(f=5, d=-3), "claw": dict(turn=-10), "tail": dict(turn=10)}),
        (35, {"upper": dict(sy=0.93), "tail": dict(turn=5)}), (39, REST)]),
    "Hit": dict(length=28, what="knocked back with its eyes shut and arms flung up, then steadies", poses=[
        (0, REST),
        (2, {"all": dict(f=-4), "upper": dict(sy=0.94), "head": dict(f=-2, d=-1), **SHUT, "claw": dict(turn=-70), "arm": dict(turn=-60), "tail": dict(turn=20)}),
        (5, {"all": dict(f=-7), "upper": dict(sy=0.9), "head": dict(f=-3), **SHUT, "claw": dict(turn=-95), "arm": dict(turn=-80), "tail": dict(turn=28)}),
        (9, {"all": dict(f=-5), "upper": dict(sy=0.96), "head": dict(f=-2), **SHUT, "claw": dict(turn=-60), "arm": dict(turn=-50), "tail": dict(turn=15)}),
        (13, {"all": dict(f=-6), "upper": dict(sy=0.92), "head": dict(f=-2, d=1), **SHUT, "claw": dict(turn=-70), "arm": dict(turn=-60), "tail": dict(turn=20)}),
        (17, {"all": dict(f=-3), "upper": dict(sy=0.97), "head": dict(f=-1), **SHUT, "claw": dict(turn=-30), "arm": dict(turn=-25), "tail": dict(turn=8)}),
        (21, {"all": dict(f=-1), "claw": dict(turn=-10)}), (24, REST)]),
    "Faint": dict(length=58, what="sways, buckles, then topples backward onto its shell and lies still", poses=[
        (0, REST),
        (5, {"upper": dict(sy=0.97), "head": dict(f=-1, d=1), **SHUT, "claw": dict(turn=-15), "arm": dict(turn=-10)}),
        (11, {"upper": dict(sy=0.94), "head": dict(f=2, d=2), **SHUT, "tail": dict(turn=-8)}),
        (17, {"all": dict(f=-1), "upper": dict(sy=0.96), "head": dict(f=-2, d=1), **SHUT, "claw": dict(turn=-25), "arm": dict(turn=-20), "tail": dict(turn=10)}),
        (23, {"all": dict(f=-2), "upper": dict(sy=0.88), "head": dict(f=-3, d=2), **SHUT, "claw": dict(turn=-40), "arm": dict(turn=-35), "tail": dict(turn=15)}),
        (27, {"all": dict(turn=-30, d=-2, f=-2), **SHUT, "claw": dict(turn=-60), "arm": dict(turn=-50), "tail": dict(turn=0)}),
        (30, {"all": dict(turn=-62, d=-9, f=-2), **SHUT, "claw": dict(turn=-70), "arm": dict(turn=-60), "tail": dict(front=dict(turn=32), back=dict(turn=20))}),
        (33, down(-12, arms=-70)), (36, down(-15, arms=-55)), (40, down(-12))]),
}
