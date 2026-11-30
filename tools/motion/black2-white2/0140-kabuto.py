SPRITE = "black2-white2/0140-kabuto.spu"
# Kabuto: a domed shell on four small claws. It rams shell first with its claws flared, is knocked back
# with its eyes shut, and is flipped onto its back, claws in the air.
# It stands 17 px above the frame's floor line at rest (that is its own ground), so "all" turns about the
# middle of the shell (the flip stays in place) and "shell" squashes about its own ground.
PIVOT = dict(front=(0, -32), back=(-3, -34))
GROUPS = {
    "shell": dict(front=["body", "hand-l1", "hand-l2", "hand-r1", "hand-r2"], back=["body", "foot-l", "foot-r1", "foot-r2"],
                  pivot=dict(front=(0, -17), back=(-3, -17))),
    # the claws nearer the foe, and the pair behind
    "claws-a": dict(front=["hand-l1", "hand-l2"], back=["foot-r1", "foot-r2"], pivot=dict(front=(-5, -25), back=(5, -27)), parent="shell"),
    "claws-b": dict(front=["hand-r1", "hand-r2"], back=["foot-l"], pivot=dict(front=(6, -33), back=(-13, -28)), parent="shell"),
}
SWAPS = {"eyes": dict(front=("body-overlay", {"open": "body-eyes-open", "closed": "body-eyes-closed"}))}

def claws(a, b=None): return {"claws-a": dict(turn=a), "claws-b": dict(turn=a if b is None else b)}
REST = {}
SHUT = {"eyes": "closed"}
def flip(deg, up=0, back=0, **more): return {"all": dict(turn=deg, d=-up, f=-back), **SHUT, **more}

MOVES = {
    "Attack": dict(length=46, what="sinks back, then rams forward shell first with its claws flared", poses=[
        (0, REST), (3, {"shell": dict(sy=0.94)}),
        (6, {"all": dict(f=-3), "shell": dict(sy=0.87, sx=1.05), **claws(-15)}),
        (13, {"all": dict(f=-4), "shell": dict(sy=0.83, sx=1.07), **claws(-20)}),
        (16, {"all": dict(f=4, d=-4), "shell": dict(sy=1.06, sx=0.97), **claws(15)}),
        (19, {"all": dict(f=11, d=-6), "shell": dict(sy=1.05), **claws(30)}),
        (22, {"all": dict(f=12, d=-1), "shell": dict(sy=0.9, sx=1.04), **claws(35)}),
        (28, {"all": dict(f=11), "shell": dict(sy=0.95), **claws(20)}),
        (32, {"all": dict(f=5, d=-3), **claws(-10)}),
        (36, {"all": dict(f=1), "shell": dict(sy=0.94)}), (40, REST)]),
    "Hit": dict(length=28, what="knocked back, squashed, eyes shut", poses=[
        (0, REST), (2, {"all": dict(f=-4, d=-1), "shell": dict(sy=0.9, sx=1.05), **SHUT, **claws(-25)}),
        (5, {"all": dict(f=-7, d=-2), "shell": dict(sy=0.88, sx=1.06), **SHUT, **claws(-35)}),
        (9, {"all": dict(f=-6), "shell": dict(sy=0.95), **SHUT, **claws(-20)}),
        (13, {"all": dict(f=-7), "shell": dict(sy=0.91, sx=1.04), **SHUT, **claws(-28)}),
        (18, {"all": dict(f=-3), "shell": dict(sy=0.97), **claws(-10)}), (23, REST)]),
    "Faint": dict(length=58, what="totters, is flipped onto its back, claws twitch and go still", poses=[
        (0, REST), (5, {"shell": dict(sy=0.93), **SHUT, **claws(-10)}),
        (10, {"all": dict(f=-1), "shell": dict(sy=1.03), **SHUT}),
        (15, {"shell": dict(sy=0.87, sx=1.05), **SHUT, **claws(-20)}),
        (20, flip(-45, 5, 1)), (23, flip(-90, 9, 2)), (26, flip(-135, 8, 3)),
        (29, flip(-180, 0, 4, **claws(25))), (32, flip(-180, 3, 4, **claws(-15))),
        (36, flip(-180, 0, 4, **claws(20))), (41, flip(-180, 0, 4, **claws(-10))),
        (46, flip(-180, 0, 4, **claws(12))), (51, flip(-180, 0, 4))]),
}
