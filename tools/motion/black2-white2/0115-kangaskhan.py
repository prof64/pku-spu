SPRITE = "black2-white2/0115-kangaskhan.spu"
# Kangaskhan: a heavy, upright parent with a baby in its pouch. It throws a punch with its free arm,
# reels back when struck (the baby shuts its eyes too), and sinks to the floor with its head dropped.
GROUPS = {
    # everything above the legs: slides and squashes as one over the planted feet
    "upper": dict(front=["hara01", "aka", "atama00", "atama", "mimi01", "mimi02", "ude01", "ude02", "ude03", "o"],
                  back=["body", "atama", "ago", "r-mimi", "l-mimi", "r-ude", "l-ude", "l-te", "o"],
                  pivot=dict(front=(5, -5), back=(3, -6))),
    "head": dict(front=["atama00", "atama", "mimi01", "mimi02"], back=["atama", "ago", "r-mimi", "l-mimi"],
                 pivot=dict(front=(8, -40), back=(8, -44)), parent="upper"),
    "ear-r": dict(front=["mimi02"], back=["r-mimi"], pivot=dict(front=(-6, -52), back=(9, -54)), parent="head"),
    "ear-l": dict(front=["mimi01"], back=["l-mimi"], pivot=dict(front=(6, -56), back=(2, -56)), parent="head"),
    # the free arm that hangs at its side: the one it punches with
    "punch": dict(front=["ude03"], back=["r-ude"], pivot=dict(front=(0, -50), back=(12, -41)), parent="upper"),
    # the arm held on its hip
    "hip": dict(front=["ude01", "ude02"], back=["l-ude", "l-te"], pivot=dict(front=(12, -48), back=(-3, -45)), parent="upper"),
    "tail": dict(front=["o"], back=["o"], pivot=dict(front=(12, -14), back=(-6, -14)), parent="upper"),
}
SWAPS = {
    "eyes": dict(front=("atama00-overlay", {"open": "atama00-eyes-open", "closed": "atama00-eyes-closed"}),
                 back=("atama-overlay", {"open": "atama-eyes-open", "closed": "atama-eyes-closed"})),
    "baby": dict(front=("aka-overlay", {"open": "aka-eyes-open", "closed": "aka-eyes-closed"}),
                 back=("body-overlay", {"open": "body-eyes-open", "closed": "body-eyes-closed"})),
}

def ears(a): return {"ear-r": dict(turn=a), "ear-l": dict(turn=a)}
REST = {}
SHUT = {"eyes": "closed", "baby": "closed"}

MOVES = {
    "Attack": dict(length=52, what="rocks back with its fist cocked, steps in and throws a punch, steps back", poses=[
        (0, REST),
        (3, {"all": dict(f=-1), "upper": dict(sy=0.97), "punch": dict(turn=12), "head": dict(f=-1)}),
        (6, {"all": dict(f=-3), "upper": dict(sy=0.95, f=-1), "punch": dict(turn=26), "head": dict(f=-2), "hip": dict(turn=-6),
             "tail": dict(turn=-8), **ears(-12)}),
        (13, {"all": dict(f=-4), "upper": dict(sy=0.94, f=-2), "punch": dict(turn=32), "head": dict(f=-2, d=-1), "hip": dict(turn=-8),
              "tail": dict(turn=-10), **ears(-15)}),
        (17, {"all": dict(f=3, d=-2), "upper": dict(sy=1.02, f=1), "punch": dict(turn=-10), "head": dict(f=1), "tail": dict(turn=4)}),
        (20, {"all": dict(f=8, d=-1), "upper": dict(sy=1.0, f=2), "punch": dict(front=dict(turn=-28), back=dict(turn=-52)),
              "head": dict(f=3, d=1), "hip": dict(turn=8), "tail": dict(turn=12), **ears(14)}),
        (23, {"all": dict(f=9), "upper": dict(sy=0.97, f=2), "punch": dict(front=dict(turn=-32), back=dict(turn=-56)),
              "head": dict(f=3, d=1), "hip": dict(turn=8), "tail": dict(turn=10), **ears(8)}),
        (30, {"all": dict(f=7), "upper": dict(f=1), "punch": dict(front=dict(turn=-28), back=dict(turn=-40)),
              "head": dict(f=2), "hip": dict(turn=4), "tail": dict(turn=6)}),
        (35, {"all": dict(f=4, d=-1), "punch": dict(turn=-12), "head": dict(f=1), "tail": dict(turn=2)}),
        (40, {"all": dict(f=1), "upper": dict(sy=0.97), "punch": dict(turn=4)}),
        (45, REST)]),
    "Hit": dict(length=30, what="reels back with its eyes shut, arms thrown forward, then steadies", poses=[
        (0, REST),
        (2, {"all": dict(f=-3), "upper": dict(f=-2, sy=0.97), "head": dict(f=-4, d=-2), **SHUT, "punch": dict(turn=-10),
             "hip": dict(turn=-6), "tail": dict(turn=8), **ears(-20)}),
        (5, {"all": dict(f=-6), "upper": dict(f=-3, sy=0.94), "head": dict(f=-6, d=-2), **SHUT, "punch": dict(turn=-18),
             "hip": dict(turn=-10), "tail": dict(turn=14), **ears(-30)}),
        (9, {"all": dict(f=-5), "upper": dict(f=-2, sy=0.96), "head": dict(f=-4, d=-1), **SHUT, "punch": dict(turn=-12),
             "hip": dict(turn=-6), "tail": dict(turn=8), **ears(-20)}),
        (13, {"all": dict(f=-6), "upper": dict(f=-3, sy=0.95), "head": dict(f=-5, d=-1), **SHUT, "punch": dict(turn=-16),
              "hip": dict(turn=-8), "tail": dict(turn=10), **ears(-24)}),
        (18, {"all": dict(f=-3), "upper": dict(f=-1, sy=0.98), "head": dict(f=-1), "punch": dict(turn=-6), "tail": dict(turn=4), **ears(-8)}),
        (23, {"all": dict(f=-1), "punch": dict(turn=-4)}),
        (27, REST)]),
    "Faint": dict(length=60, what="sways, its knees give way, and it sinks to the floor with its head dropped", poses=[
        (0, REST),
        (4, {"upper": dict(f=-2), "head": dict(f=-2, d=-1), **SHUT, "punch": dict(turn=-12), **ears(-15)}),
        (10, {"upper": dict(f=2, sy=0.98), "head": dict(f=2, d=2), **SHUT, "punch": dict(turn=8), **ears(-10)}),
        (16, {"upper": dict(f=-2, sy=0.96), "head": dict(f=-1, d=2), **SHUT, "punch": dict(turn=14), **ears(-20)}),
        (22, {"all": dict(sy=0.88), "upper": dict(sy=0.95), "head": dict(f=2, d=4), **SHUT, "punch": dict(turn=20),
              "tail": dict(turn=-10), **ears(-25)}),
        (26, {"all": dict(sy=0.8), "upper": dict(sy=0.92, f=2), "head": dict(f=5, d=8), **SHUT, "punch": dict(turn=24),
              "hip": dict(turn=-8), "tail": dict(front=dict(turn=-8), back=dict(turn=-18)), **ears(-30)}),
        (30, {"all": dict(sy=0.68), "upper": dict(sy=0.86, f=5), "head": dict(f=8, d=15), **SHUT, "punch": dict(turn=28),
              "hip": dict(turn=-14), "tail": dict(front=dict(turn=-14), back=dict(turn=-28)), **ears(-35)}),
        (34, {"all": dict(sy=0.72), "upper": dict(sy=0.9, f=5), "head": dict(f=8, d=12), **SHUT, "punch": dict(turn=26),
              "hip": dict(turn=-12), "tail": dict(front=dict(turn=-12), back=dict(turn=-24)), **ears(-35)}),
        (38, {"all": dict(sy=0.68), "upper": dict(sy=0.86, f=5), "head": dict(f=8, d=15), **SHUT, "punch": dict(turn=28),
              "hip": dict(turn=-14), "tail": dict(front=dict(turn=-14), back=dict(turn=-28)), **ears(-35)})]),
}
