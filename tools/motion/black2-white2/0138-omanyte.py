SPRITE = "black2-white2/0138-omanyte.spu"
# Omanyte: a small ammonite, a coiled shell over a blue face with four stubby tentacles.
# It attacks by pulling back and ramming shell-first, flinches into its shell when struck,
# and rolls over backward onto its shell with its tentacles limp.
GROUPS = {
    "shell": dict(front=["kara"], back=["body01"], pivot=dict(front=(5, -10), back=(-8, -4))),
    "ta": dict(front=["asi04"], back=["r-arm01"], pivot=dict(front=(-8, -9), back=(1, -7))),
    "tb": dict(front=["asi01"], back=["r-leg01"], pivot=dict(front=(-4, -10), back=(-2, -6))),
    "tc": dict(front=["asi02"], back=["l-leg01"], pivot=dict(front=(1, -11), back=(-7, -6))),
    "td": dict(front=["asi03"], back=[], pivot=dict(front=(6, -7), back=(0, 0))),
}
SWAPS = {"eyes": dict(front=("me01-overlay", {"open": "me01-eyes-open", "closed": "me01-eyes-closed"}))}

def tent(a, b=None):
    """The foe-side pair by a, the far pair by b (the same unless given)."""
    b = a if b is None else b
    return {"ta": dict(turn=a), "tb": dict(turn=a), "tc": dict(turn=b), "td": dict(turn=b)}
REST = {}
SHUT = {"eyes": "closed"}
def down(lift, a=0, b=None):
    return {"all": dict(front=dict(turn=-90, d=-14 + lift), back=dict(turn=-90, d=-26 + lift, f=-4)), **SHUT, **tent(a, b)}

MOVES = {
    "Attack": dict(length=44, what="pulls back into a crouch, rams forward shell first, slides back", poses=[
        (0, REST), (3, {"all": dict(f=-2, sy=0.95), **tent(8)}),
        (6, {"all": dict(f=-4, sy=0.90), "shell": dict(f=-1), **tent(16)}),
        (13, {"all": dict(f=-5, sy=0.86), "shell": dict(f=-2), **tent(20)}),
        (17, {"all": dict(f=4, d=-3, sy=1.05), "shell": dict(f=2), **tent(-14)}),
        (20, {"all": dict(f=11, d=-4, sy=1.05), "shell": dict(f=3), **tent(-22)}),
        (25, {"all": dict(f=11, sy=0.90), "shell": dict(f=2), **tent(-8)}),
        (30, {"all": dict(f=5, d=-2), **tent(10)}),
        (35, {"all": dict(sy=0.95), **tent(5)}), (39, REST)]),
    "Hit": dict(length=28, what="jolts back and shrinks under its shell, eyes shut", poses=[
        (0, REST), (2, {"all": dict(f=-4, sy=0.94), "shell": dict(f=-1), **SHUT, **tent(-18)}),
        (5, {"all": dict(f=-7, sy=0.90), "shell": dict(f=-2), **SHUT, **tent(-26)}),
        (8, {"all": dict(f=-5, sy=0.95), "shell": dict(f=-1), **SHUT, **tent(-14)}),
        (12, {"all": dict(f=-6, sy=0.92), "shell": dict(f=-1), **SHUT, **tent(-20)}),
        (16, {"all": dict(f=-2), **tent(-8)}), (21, REST)]),
    "Faint": dict(length=56, what="wobbles, rolls over backward onto its shell and lies still", poses=[
        (0, REST), (5, {"all": dict(sy=0.95), **SHUT, **tent(8)}),
        (11, {"all": dict(f=-1, sy=0.92), **SHUT, **tent(-10)}),
        (17, {"all": dict(f=-2, sy=0.90), **SHUT, **tent(14)}),
        (23, {"all": dict(front=dict(turn=-35, d=-4), back=dict(turn=-35, d=-8, f=-1)), **SHUT, **tent(-10)}),
        (27, {"all": dict(front=dict(turn=-70, d=-10), back=dict(turn=-70, d=-19, f=-3)), **SHUT, **tent(-20)}),
        (31, down(2, 12)), (35, down(-2, 24)), (39, down(0, -8)), (45, down(0, -25))]),
}
