SPRITE = "black2-white2/0157-typhlosion.spu"
# Typhlosion: a big upright fire badger with a collar of flame round its neck. It rears back as its
# flames flare, then lunges with its jaws wide and its claws thrust out; is knocked back with its head
# thrown up and its eyes shut; and faints by swaying, sagging, then toppling forward flat on its belly,
# chin on the floor, as its flames die out.
# The fall turns the whole body a quarter about its front foot; the head is turned back upright so it lies
# chin down ahead of the body, and the legs are tucked so none sticks up or through the floor.
PIVOT = dict(front=(-12, 0), back=(12, 0))
GROUPS = {
    # everything above the legs: slides and squashes as one
    "upper": dict(front=["body01", "neck01", "head01", "jaw01", "ef01", "ef02", "ef03", "l-arm01", "shadow01", "r-arm01", "tail01"],
                  back=["body01", "neck01", "head01", "jaw01", "parts01", "ef01", "r-arm01"],
                  pivot=dict(front=(2, -10), back=(-2, -8))),
    "head": dict(front=["head01", "jaw01"], back=["head01", "jaw01", "parts01"], pivot=dict(front=(-8, -48), back=(12, -50)), parent="upper"),
    "jaw": dict(front=["jaw01"], back=["jaw01"], pivot=dict(front=(-11, -48), back=(14, -51)), parent="head"),
    # the collar of flame grows and shrinks about the neck; from behind it lies over the head, so there it
    # grows back and up, away from the face
    "flame": dict(front=["ef01", "ef02", "ef03"], back=["ef01"], pivot=dict(front=(0, -50), back=(14, -47)), parent="upper"),
    # the arms swing from the shoulder: the near one is drawn over the chest, the far one behind it
    "arm-near": dict(front=["l-arm01"], back=["r-arm01"], pivot=dict(front=(2, -39), back=(12, -40)), parent="upper"),
    "arm-far": dict(front=["r-arm01"], back=[], pivot=dict(front=(-12, -37), back=(0, -37)), parent="upper"),
    "tail": dict(front=["tail01"], back=[], pivot=dict(front=(13, -15), back=(0, -15)), parent="upper"),
    # the legs only move in the faint: the back one (drawn over the body from the front) and the front one
    "leg-back": dict(front=["l-leg01", "l-foot01"], back=["l-foot01"], pivot=dict(front=(6, -22), back=(-14, -6))),
    "leg-front": dict(front=["r-leg01", "r-foot01"], back=["r-leg01", "r-foot01"], pivot=dict(front=(-12, -24), back=(12, -18))),
}
SWAPS = {"eyes": dict(front=("head01-overlay", {"open": "head01-eyes-open", "closed": "head01-eyes-closed"}),
                      back=("head01-overlay", {"open": "head01-eyes-open", "closed": "head01-eyes-closed"}))}

REST = {}
SHUT = {"eyes": "closed"}

def flame(s):
    """The collar's size. Seen from behind it lies over the head, so a flare grows it less there."""
    b = s if s <= 1 else round(1 + (s - 1) * 0.5, 3)
    return {"flame": dict(front=dict(sx=s, sy=s), back=dict(sx=b, sy=b))}
def head(f=0, d=0, jaw=0):
    """The head slid toward the foe (f) and down (d), the jaw dropped `jaw` degrees. From behind, a head
    pulled back would slip under the flame, so there it only lifts."""
    back = dict(f=f, d=d) if f >= 0 else dict(d=d)
    return {"head": dict(front=dict(f=f, d=d), back=back), "jaw": dict(turn=jaw)}
def head_jaw(a): return {"jaw": dict(turn=a)}
def arms(near, far=None):
    """Turned at the shoulder: negative swings the hand forward toward the foe, positive back."""
    return {"arm-near": dict(turn=near), "arm-far": dict(turn=near if far is None else far)}
def fall(k, lift=0):
    """Toppling forward: k from 0 (standing) to 1 (flat on its belly). Slides, in the turned body's own
    frame, are given as screen pixels at k = 1: the head ends upright with its chin on the floor ahead,
    the far arm and the front leg are tucked up behind the body, the back leg stays upright (folded)."""
    return {
        "all": dict(front=dict(turn=90 * k, x=30 * k, y=-(2 + lift) * k), back=dict(turn=90 * k, x=-30 * k, y=-(5 + lift) * k)),
        # the tail turned back level and slid down the rump, to lie on the floor behind it (down on screen is
        # -x in the front's turned frame)
        "tail": dict(front=dict(rot=90 * k, x=-16 * k)),
        # turned back upright; up on screen is +x in the front's turned frame and -x in the back's
        "head": dict(front=dict(rot=90 * k, x=6 * k), back=dict(rot=-90 * k, x=-9 * k)),
        "arm-far": dict(front=dict(x=8 * k)),
        "arm-near": dict(back=dict(x=-10 * k)),
        "leg-front": dict(front=dict(x=10 * k), back=dict(x=-10 * k)),
        "leg-back": dict(front=dict(rot=90 * k)),
        **SHUT}

MOVES = {
    "Attack": dict(length=50, what="rears back as its flames flare, lunges with jaws wide and claws thrust out, steps back", poses=[
        (0, REST),
        (3, {"upper": dict(f=-2, sy=0.98), **head(-2, -1, 5), **arms(15), **flame(1.15)}),
        (6, {"all": dict(f=-2), "upper": dict(f=-3, sy=1.02), **head(-3, -3, 10), **arms(30, 20), **flame(1.3)}),
        (13, {"all": dict(f=-3), "upper": dict(f=-3, sy=1.03), **head(-3, -4, 12), **arms(35, 25), **flame(1.35)}),
        (16, {"all": dict(f=5, d=-2), "upper": dict(f=1, sy=0.98), **head(2, 0, 15), **arms(-10, -10), **flame(1.25)}),
        (19, {"all": dict(f=12, d=-1), "upper": dict(f=2, sy=0.95), **head(5, 3, 22), **arms(-40, -30), **flame(1.2)}),
        (22, {"all": dict(f=13), "upper": dict(f=2, sy=0.94), **head(5, 4, 20), **arms(-45, -35), **flame(1.15)}),
        (28, {"all": dict(f=10), "upper": dict(f=1, sy=0.97), **head(3, 2, 10), **arms(-30, -20), **flame(1.1)}),
        (33, {"all": dict(f=5, d=-2), **head(1, 0, 3), **arms(-10)}),
        (38, {"upper": dict(sy=0.97), **arms(5)}),
        (43, REST)]),
    "Hit": dict(length=32, what="knocked back with its head thrown up and eyes shut, its flames flaring; shakes, recovers", poses=[
        (0, REST),
        (2, {"all": dict(f=-5), "upper": dict(f=-2, sy=0.97), **head(-3, -2, 12), **arms(25), **flame(1.2), **SHUT}),
        (5, {"all": dict(f=-8), "upper": dict(f=-3, sy=0.95), **head(-4, -3, 18), **arms(35), **flame(1.3), **SHUT}),
        (8, {"all": dict(f=-6), "upper": dict(f=-1, sy=0.98), **head(-2, -1, 10), **arms(15), **flame(1.1), **SHUT}),
        (12, {"all": dict(f=-8), "upper": dict(f=-2, sy=0.96), **head(-3, -2, 14), **arms(25), **flame(1.2), **SHUT}),
        (17, {"all": dict(f=-4), "upper": dict(f=-1), **head(-1, 0, 5), **arms(10), **flame(0.9), **SHUT}),
        (22, {"all": dict(f=-2), "upper": dict(sy=0.98), **arms(3)}),
        (27, REST)]),
    "Faint": dict(length=60, what="sways, sags at the knees, topples forward flat on its belly as its flames die; stays down", poses=[
        (0, REST),
        (5, {"upper": dict(f=-2, sy=0.98), **head(-2, -1, 8), **arms(15), **flame(0.8), **SHUT}),
        (11, {"upper": dict(f=1, d=1, sy=0.97), **head(1, 1, 12), **arms(-10), **flame(0.6), **SHUT}),
        (17, {"all": dict(f=-1), "upper": dict(f=-1, sy=0.98), **head(-1, 0, 14), **arms(10), **flame(0.45), **SHUT}),
        (23, {"upper": dict(f=1, d=3, sy=0.94), **head(2, 3, 16), **arms(-15), **flame(0.3), **SHUT}),
        (27, {**fall(0.33, 3), **head_jaw(14), **flame(0.2)}),
        (30, {**fall(0.67, 1), **head_jaw(12), **flame(0.1)}),
        (33, {**fall(1.0, -1), **head_jaw(10), **flame(0.0)}),
        (36, {**fall(1.0, 2), **head_jaw(10), **flame(0.0)}),
        (40, {**fall(1.0), **head_jaw(10), **flame(0.0)}),
    ]),
}
