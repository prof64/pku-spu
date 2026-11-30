SPRITE = "black2-white2/0001-bulbasaur.spu"
# Bulbasaur: a squat four-legged seed toad. It tackles with a low hop, flinches back with a yelp, and its
# legs give way so it drops flat on its belly with the bulb sagging.
# The front view draws body, legs and feet apart; the back view draws rump and hind legs as one ("foot")
# and the far front leg as "hand".
GROUPS = {
    "body": dict(front=["head", "body1", "body2", "tane"], back=["head", "tane"],
                 pivot=dict(front=(5, -4), back=(0, -4))),
    "legs": dict(front=["leg-b", "leg-fl", "leg-fr"], back=["foot"], pivot=dict(front=(5, -2), back=(-3, 0))),
    "arm": dict(front=[], back=["hand"], pivot=dict(front=(0, 0), back=(8, -2))),
    "paws": dict(front=["foot-fl", "foot-fr"], back=[], pivot=dict(front=(0, 0), back=(0, 0))),
    "head": dict(front=["head"], back=["head"], pivot=dict(front=(3, -10), back=(5, -10)), parent="body"),
    "bulb": dict(front=["tane"], back=["tane"], pivot=dict(front=(10, -13), back=(-3, -9)), parent="body"),
}
SWAPS = {
    "mouth": dict(front=("head", {"shut": "head", "open": "head-2"})),
    "eyes": dict(front=("eyes", {"open": "head-eyes-open", "closed": "head-eyes-closed",
                                 "open2": "head-2-eyes-open", "closed2": "head-2-eyes-closed"})),
}
REST = {}
YELL = {"mouth": "open", "eyes": "open2"}
WINCE = {"mouth": "open", "eyes": "closed2"}
SHUT = {"eyes": "closed"}

def sit(drop, legs, **more):
    """The body lowered onto bent legs: `drop` pixels down, the legs squashed to `legs`."""
    return {"body": dict(d=drop), "legs": dict(sy=legs), "arm": dict(sy=legs), **more}

def flat(drop, legs, rump, head, bulb):
    """Down on its belly: the legs folded under it (the back view's rump is one drawing, so it folds less)."""
    return {"body": dict(d=drop), "legs": dict(front=dict(sy=legs), back=dict(sy=rump)), "arm": dict(sy=rump),
            "paws": dict(f=2), "head": head, "bulb": bulb, **SHUT}

MOVES = {
    "Attack": dict(length=48, what="crouches back, hops forward in a tackle, hops back", poses=[
        (0, REST),
        (3, {"all": dict(f=-2), **sit(1, 0.88)}),
        (6, {"all": dict(f=-4), **sit(3, 0.7), "bulb": dict(f=1)}),
        (13, {"all": dict(f=-5), **sit(4, 0.6), "bulb": dict(f=2, sy=0.94)}),
        (16, {"all": dict(f=4, d=-4), **sit(-1, 1.15), "head": dict(f=2), "bulb": dict(f=-3), **YELL}),
        (19, {"all": dict(f=12, d=-5), **sit(-1, 1.15), "head": dict(f=3), "bulb": dict(f=-4), **YELL}),
        (23, {"all": dict(f=13), **sit(3, 0.7), "head": dict(f=2, d=1), "bulb": dict(f=2, d=1, sy=0.92), **YELL}),
        (27, {"all": dict(f=12), **sit(1, 0.88), "bulb": dict(f=-1)}),
        (31, {"all": dict(f=6, d=-3), **sit(0, 1.1), "bulb": dict(f=1)}),
        (35, {"all": dict(f=1), **sit(2, 0.78), "bulb": dict(sy=0.95)}),
        (39, {**sit(1, 0.9)}),
        (42, REST)]),
    "Hit": dict(length=28, what="is knocked back with a yelp, eyes shut, bulb whipping", poses=[
        (0, REST),
        (2, {"all": dict(f=-4), **sit(1, 0.88), "head": dict(f=-2, d=-1), "bulb": dict(f=3), **WINCE}),
        (5, {"all": dict(f=-8), **sit(3, 0.7), "head": dict(f=-3), "bulb": dict(f=-3, sy=0.94), **WINCE}),
        (9, {"all": dict(f=-6), **sit(1, 0.88), "head": dict(f=-1), "bulb": dict(f=-1), **WINCE}),
        (12, {"all": dict(f=-7), **sit(2, 0.78), "head": dict(f=-2), "bulb": dict(f=1), **SHUT}),
        (16, {"all": dict(f=-4), **sit(1, 0.88), **SHUT}),
        (20, {"all": dict(f=-1), **sit(0, 0.95)}),
        (23, REST)]),
    "Faint": dict(length=58, what="sways, its legs give way, drops flat on its belly and lies still", poses=[
        (0, REST),
        (5, {"all": dict(f=-2), **sit(1, 0.88), "head": dict(f=-1), **SHUT}),
        (11, {"all": dict(f=1), **sit(0, 1.0), "head": dict(f=1, d=1), "bulb": dict(f=-1), **SHUT}),
        (17, {"all": dict(f=-1), **sit(2, 0.78), "head": dict(d=2), "bulb": dict(f=1), **SHUT}),
        (23, {**sit(3, 0.7), "head": dict(f=1, d=4), "bulb": dict(d=1), **SHUT}),
        (27, flat(5, 0.55, 0.8, head=dict(f=2, d=3), bulb=dict(d=-1))),
        (30, flat(8, 0.36, 0.55, head=dict(front=dict(f=3, d=1), back=dict(f=1, d=2)),
                  bulb=dict(front=dict(f=-1, d=3, sy=0.8, sx=1.08), back=dict(f=-1, d=2, sy=0.86, sx=1.06)))),
        (34, flat(6, 0.42, 0.65, head=dict(front=dict(f=3), back=dict(f=1, d=2)), bulb=dict(f=-1, d=1, sy=0.95))),
        # the back view shows the bulb in front of the head: it sags less there, so the head does not stand over it
        (39, flat(7, 0.4, 0.6, head=dict(front=dict(f=3, d=1), back=dict(f=1, d=2)),
                  bulb=dict(front=dict(f=-2, d=3, sy=0.86, sx=1.06), back=dict(f=-1, d=1, sy=0.92))))]),
}
