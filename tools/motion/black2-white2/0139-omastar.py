SPRITE = "black2-white2/0139-omastar.spu"
# Omastar: a big spiked ammonite shell over a blue face with a beak and long tentacles.
# It attacks by rearing back and lunging to bite, tentacles thrown forward; recoils under its shell
# when struck; and topples over backward onto its shell, tentacles going limp.
GROUPS = {
    "shell": dict(front=["atama"], back=["kai"], pivot=dict(front=(2, -14), back=(2, -10))),
    "face": dict(front=["karada", "kutit01"], back=["body", "me"], pivot=dict(front=(-1, -8), back=(4, -8))),
    # the three on the foe's side, top to bottom
    "n1": dict(front=["asi01"], back=["asi-r1"], pivot=dict(front=(-5, -18), back=(9, -15))),
    "n2": dict(front=["asi02"], back=["asi-r2"], pivot=dict(front=(-5, -11), back=(11, -11))),
    "n3": dict(front=["asi03"], back=["asi-r3"], pivot=dict(front=(-5, -5), back=(6, -9))),
    # the three on the far side (and the front view's extra arm)
    "f1": dict(front=["asi04"], back=["asi-l1"], pivot=dict(front=(11, -13), back=(-4, -16))),
    "f2": dict(front=["asi05", "te01"], back=["asi-l2"], pivot=dict(front=(10, -13), back=(-1, -8))),
    "f3": dict(front=["asi06"], back=["asi-l3"], pivot=dict(front=(9, -8), back=(-2, -9))),
}
SWAPS = {
    "eyes": dict(front=("atama-overlay", {"open": "atama-eyes-open", "closed": "atama-eyes-closed"}),
                 back=("me-overlay", {"open": "me-eyes-open", "closed": "me-eyes-closed"})),
    "mouth": dict(front=("kutit01", {"shut": "kutit01", "open": "kutit01-2"})),
}

def tent(n, f=None):
    """The foe-side three by n, the far three by f (the same unless given)."""
    f = n if f is None else f
    return {"n1": dict(turn=n), "n2": dict(turn=n), "n3": dict(turn=n), "f1": dict(turn=f), "f2": dict(turn=f), "f3": dict(turn=f)}
def limp(a):
    """Lying on its shell: every tentacle flops outward toward the floor (the far three fold the other way in front)."""
    far = dict(front=dict(turn=-a), back=dict(turn=a))
    return {"n1": dict(turn=a), "n2": dict(turn=a), "n3": dict(turn=a), "f1": far, "f2": far, "f3": far}
REST = {"mouth": "shut"}
SHUT = {"eyes": "closed", "mouth": "shut"}
OPEN = {"mouth": "open"}

MOVES = {
    "Attack": dict(length=50, what="rears back, lunges with its beak open and tentacles thrown forward, bites, pulls back", poses=[
        (0, REST), (3, {"all": dict(f=-2, sy=0.96), **tent(-8), "mouth": "shut"}),
        (6, {"all": dict(f=-4, sy=0.92), "shell": dict(f=-2), **tent(-18), "mouth": "shut"}),
        (14, {"all": dict(f=-6, sy=0.88), "shell": dict(f=-3), **tent(-26), **OPEN}),
        (18, {"all": dict(f=4, d=-3, sy=1.04), "shell": dict(f=1), **tent(15), **OPEN}),
        (21, {"all": dict(f=12, d=-4, sy=1.05), "shell": dict(f=2), **tent(30), **OPEN}),
        (26, {"all": dict(f=12, sy=0.92), "shell": dict(f=3), **tent(12), "mouth": "shut"}),
        (32, {"all": dict(f=11, sy=0.95), "shell": dict(f=2), **tent(4), "mouth": "shut"}),
        (36, {"all": dict(f=5, d=-2), **tent(-10), "mouth": "shut"}),
        (41, {"all": dict(sy=0.96), **tent(-5), "mouth": "shut"}), (45, REST)]),
    "Hit": dict(length=30, what="knocked back, ducks under its shell with eyes shut, tentacles trailing", poses=[
        (0, REST), (2, {"all": dict(f=-5, sy=0.95), "shell": dict(f=-2), **SHUT, **tent(18)}),
        (5, {"all": dict(f=-8, sy=0.90), "shell": dict(f=-3), **SHUT, **tent(28)}),
        (9, {"all": dict(f=-6, sy=0.95), "shell": dict(f=-1), **SHUT, **tent(14)}),
        (13, {"all": dict(f=-7, sy=0.92), "shell": dict(f=-2), **SHUT, **tent(20)}),
        (18, {"all": dict(f=-3), "mouth": "shut", **tent(8)}), (23, REST)]),
    "Faint": dict(length=58, what="sags, topples over backward onto its shell, tentacles go limp", poses=[
        (0, REST), (5, {"all": dict(sy=0.95), **SHUT, **tent(-8)}),
        (11, {"all": dict(f=-1, sy=0.91), **SHUT, **tent(10)}),
        (17, {"all": dict(f=-2, sy=0.88), **SHUT, **tent(-14)}),
        (23, {"all": dict(turn=-35, d=-5), **SHUT, **tent(10)}),
        (27, {"all": dict(turn=-70, d=-14), **SHUT, **tent(20)}),
        (31, {"all": dict(turn=-90, d=-18), **SHUT, **tent(-15)}),
        (35, {"all": dict(turn=-90, d=-21), **SHUT, **limp(25)}),
        (39, {"all": dict(turn=-90, d=-18), **SHUT, **limp(50)}),
        (46, {"all": dict(turn=-90, d=-18), **SHUT, **limp(70)})]),
}
