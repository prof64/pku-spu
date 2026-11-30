SPRITE = "black2-white2/0184-azumarill.spu"
# Azumarill: a big round water rabbit with strong arms, long ears and a float on a zigzag tail. It attacks
# with a hammer punch, flinches back with its eyes shut, and topples forward onto its side.
# In both views its right side faces the foe, so "near" is the right ear and the right arm.
GROUPS = {
    # everything above the feet: squashes about the bottom of the body
    "body": dict(front=["body-a", "r-mimi-a", "l-mimi-a", "r-hand-a", "l-hand-a"],
                 back=["body", "mimi-r", "mimi-l", "hand-r", "hand-l"],
                 pivot=dict(front=(0, -6), back=(1, -5))),
    "ear-near": dict(front=["r-mimi-a"], back=["mimi-r"], pivot=dict(front=(-1, -38), back=(4, -37)), parent="body"),
    "ear-far": dict(front=["l-mimi-a"], back=["mimi-l"], pivot=dict(front=(8, -37), back=(-4, -36)), parent="body"),
    "arm-near": dict(front=["r-hand-a"], back=["hand-r"], pivot=dict(front=(-13, -26), back=(13, -25)), parent="body"),
    "arm-far": dict(front=["l-hand-a"], back=["hand-l"], pivot=dict(front=(13, -21), back=(-11, -19)), parent="body"),
    # the zigzag tail and its float, about the tail's root; kept out of the body's squash
    "tail": dict(front=["o1-a", "o2-a", "o3-a", "o4-a", "o4-b"], back=["o1", "o2", "o3", "tama"],
                 pivot=dict(front=(6, -10), back=(-2, -9))),
}
SWAPS = {"eyes": dict(front=("body-a-overlay", {"open": "body-a-eyes-open", "closed": "body-a-eyes-closed"}))}

# ears: (near, far). In the back view the far ear is the bent one; `bent` gives it its own angle there:
# it lags behind when the stiff ear whips forward, instead of curling its tip onto it.
def ears(a, b=None, bent=None):
    b = a if b is None else b
    return {"ear-near": dict(turn=a), "ear-far": dict(turn=b) if bent is None else dict(front=dict(turn=b), back=dict(turn=bent))}
# arms: (near, far); for the near arm a negative turn raises it, for the far arm a positive one does
def arms(a, b, stretch=1.0): return {"arm-near": dict(turn=a, sx=stretch), "arm-far": dict(turn=b)}
def tail(a, back=None): return {"tail": dict(turn=a) if back is None else dict(front=dict(turn=a), back=dict(turn=back))}
SHUT = {"eyes": "closed"}
REST = {}
# lying on its side, fallen toward the foe: turned a quarter, lifted so its flank rests on the floor, set back
# a little so its long ears stay in the picture, the ears flat on the floor toward the foe
def down(lift=0, droop=0, arm=-60):
    return {"all": dict(front=dict(turn=90, d=-16 + lift, x=6), back=dict(turn=90, d=-17 + lift, x=-6)), **SHUT,
            "ear-near": dict(front=dict(turn=droop), back=dict(turn=5 + droop)),
            "ear-far": dict(front=dict(turn=20 + droop), back=dict(turn=-12 + droop)),
            **arms(-90, arm), **tail(-140, -126)}

MOVES = {
    "Attack": dict(length=50, what="rears back with its fist raised, then leaps in and hammers the foe, and hops back", poses=[
        (0, REST),
        (3, {"all": dict(f=-1), "body": dict(sy=1.02), **ears(-6), **arms(-25, 0)}),
        (6, {"all": dict(f=-3), "body": dict(sy=1.05, sx=0.97), **ears(-15), **arms(-50, -15)}),
        (10, {"all": dict(f=-4), "body": dict(sy=1.06, sx=0.96), **ears(-20), **arms(-60, -20)}),
        (14, {"all": dict(f=5, d=-4), "body": dict(sy=0.97, sx=1.03), **ears(-12), **arms(5, -25, 1.15)}),
        (17, {"all": dict(f=11), "body": dict(sy=0.92, sx=1.07), **ears(18, 18, -8), **arms(12, -30, 1.3)}),
        (21, {"all": dict(f=12), "body": dict(sy=0.95, sx=1.04), **ears(24, 24, -4), **arms(10, -25, 1.25)}),
        (26, {"all": dict(f=11), **ears(10, 10, 0), **arms(5, -15, 1.1)}),
        (31, {"all": dict(f=6, d=-3), **ears(-4), **arms(-10, -10)}),
        (36, {"all": dict(f=2), "body": dict(sy=0.97, sx=1.02), **ears(3), **arms(-4, -4)}),
        (41, {**ears(0)}),
        (44, REST)]),
    "Hit": dict(length=30, what="is knocked back with its eyes shut, ears and arms flung up, then recovers", poses=[
        (0, REST),
        (2, {"all": dict(f=-6, d=-1), "body": dict(sx=0.92, sy=1.04, turn=-8), **SHUT, **ears(-30), **arms(-35, 35), **tail(8)}),
        (5, {"all": dict(f=-8), "body": dict(sx=1.05, sy=0.93), **SHUT, **ears(-38), **arms(-40, 40), **tail(10)}),
        (9, {"all": dict(f=-7), "body": dict(sx=1.02, sy=0.97), **SHUT, **ears(-22), **arms(-20, 20), **tail(4)}),
        (13, {"all": dict(f=-7), **SHUT, **ears(-28), **arms(-25, 25), **tail(6)}),
        (17, {"all": dict(f=-4), **ears(-12), **arms(-8, 8)}),
        (21, {"all": dict(f=-1), **ears(-4)}),
        (25, REST)]),
    "Faint": dict(length=60, what="sways with its eyes shut and ears drooping, then topples forward onto its side", poses=[
        (0, REST),
        (5, {"body": dict(sy=0.97), **SHUT, **ears(15, -15), **arms(20, -20)}),
        (10, {"all": dict(f=-2), **SHUT, **ears(25, -25), **arms(30, -30)}),
        (15, {"all": dict(f=2), **SHUT, **ears(30, -20), **arms(30, -30)}),
        (20, {"body": dict(sy=0.9, sx=1.05), **SHUT, **ears(35, -35), **arms(35, -35)}),
        # tipping over the near foot's toes
        (24, {"all": dict(turn=30, d=-7), **SHUT, **ears(30, -30), **arms(10, -35), **tail(-40)}),
        (27, {"all": dict(front=dict(turn=60, d=-12, x=2), back=dict(turn=60, d=-12, x=-2)), **SHUT, **ears(20, 0), **arms(-60, -40), **tail(-90)}),
        (30, down()),
        (33, down(-2, -10, -50)),
        (36, down())]),
}
