SPRITE = "black2-white2/0061-poliwhirl.spu"
# Poliwhirl: a ball of a body on short legs, a gloved fist on each side. It throws both fists up, jumps at
# the foe and brings them down; is knocked back with its arms flung out; and falls flat on its back.
GROUPS = {
    # everything above the legs: slides and squashes as one
    "upper": dict(front=["hand", "body2", "body", "hand-l"], back=["r-hand", "body1", "body2", "r-eye", "l-eye", "l-hand"],
                  pivot=dict(front=(1, -10), back=(0, -10))),
    # the fist on the foe's side, and the other one: each turns about its shoulder
    "near": dict(front=["hand-l"], back=["r-hand"], pivot=dict(front=(-13, -34), back=(14, -33)), parent="upper"),
    "far": dict(front=["hand"], back=["l-hand"], pivot=dict(front=(17, -32), back=(-16, -34)), parent="upper"),
}
SWAPS = {
    "eyes": dict(front=("body2-overlay", {"open": "body2-eyes-open", "closed": "body2-eyes-closed"})),
    # the Idle's own raised-fist drawings
    "nearfist": dict(front=("hand-l", {"down": "hand-l", "up": "hand-l-2"}), back=("r-hand", {"down": "r-hand", "up": "r-hand-2"})),
    "farfist": dict(front=("hand", {"down": "hand", "up": "hand-2"}), back=("l-hand", {"down": "l-hand", "up": "l-foot1-2"})),
}
REST = {}
SHUT = {"eyes": "closed"}
UP = {"nearfist": "up", "farfist": "up"}
def arms(a, b=None): return {"near": dict(turn=-a), "far": dict(turn=a if b is None else b)}   # positive: both lift outward

# flat on its back: the whole body a quarter turn away from the foe, lifted so its back rests on the floor;
# the arm underneath is thrown out past its head instead of through the floor
def down(lift, a): return {"all": dict(turn=-90, d=lift, f=-3), **SHUT, "near": dict(turn=-a), "far": dict(turn=180)}

MOVES = {
    "Attack": dict(length=46, what="throws both fists up, jumps at the foe and brings them down", poses=[
        (0, REST), (3, {"upper": dict(sy=0.93), **arms(-8)}),
        (7, {"all": dict(f=-2), "upper": dict(sy=1.03), **UP, **arms(-20)}),
        (10, {"all": dict(f=-3), "upper": dict(sy=1.05), **UP}),
        (15, {"all": dict(f=-4), "upper": dict(sy=1.06, d=-1), **UP, **arms(10)}),
        (18, {"all": dict(f=4, d=-5), "upper": dict(sy=1.04), **UP}),
        (21, {"all": dict(f=11, d=-4), **arms(45)}),
        (24, {"all": dict(f=12), "upper": dict(sy=0.88, sx=1.04), **arms(-10)}),
        (30, {"all": dict(f=11), "upper": dict(sy=0.94), **arms(4)}),
        (34, {"all": dict(f=5, d=-3), **arms(12)}),
        (38, {"all": dict(f=1), "upper": dict(sy=0.95), **arms(-5)}), (42, REST)]),
    "Hit": dict(length=28, what="knocked back, eyes shut, arms flung out", poses=[
        (0, REST), (2, {"all": dict(f=-4), "upper": dict(sy=0.93, sx=1.03), **SHUT, **arms(30)}),
        (5, {"all": dict(f=-7, d=-2), "upper": dict(sy=0.9, sx=1.04, f=-1), **SHUT, **arms(50)}),
        (8, {"all": dict(f=-6), "upper": dict(sy=0.95, f=-1), **SHUT, **arms(35)}),
        (12, {"all": dict(f=-6), "upper": dict(sy=0.92, sx=1.02), **SHUT, **arms(42)}),
        (16, {"all": dict(f=-4), **SHUT, **arms(20)}), (20, {"all": dict(f=-2), "upper": dict(sy=0.97), **arms(8)}),
        (24, REST)]),
    "Faint": dict(length=58, what="sways, falls flat on its back and lies still", poses=[
        (0, REST), (5, {"upper": dict(f=-2, sy=0.96), **SHUT, **arms(-8)}),
        (11, {"upper": dict(f=1, sy=1.01), **SHUT, **arms(10)}),
        (17, {"upper": dict(f=-3, sy=0.92, sx=1.03), **SHUT, **arms(-12)}),
        (23, {"all": dict(turn=-30, d=-3), **SHUT, **arms(25)}),
        (27, {"all": dict(turn=-65, d=-12), **SHUT, **arms(45, 70)}),
        (31, down(-20, 30)), (35, down(-23, 45)), (39, down(-20, 5)), (44, down(-20, -15)), (49, down(-20, -8))]),
}
