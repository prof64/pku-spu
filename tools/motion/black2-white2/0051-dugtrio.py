SPRITE = "black2-white2/0051-dugtrio.spu"
# Dugtrio: three moles in one patch of ground. Each mole is one drawing, so it sinks by sliding down
# behind the rocks as far as they are solid (y = -4) and flattening after that; it rises by stretching.
# a: the small one nearest the foe, b: the middle one, c: the tall one at the rear.
GROUPS = {
    "a": dict(front=["body-l"], back=["r-body01"], pivot=dict(front=(-10, -9), back=(8, -8))),
    "b": dict(front=["body-r"], back=["l-body01"], pivot=dict(front=(6, -9), back=(-8, -8))),
    "c": dict(front=["body-f"], back=["s-body01"], pivot=dict(front=(1, -12), back=(-1, -8))),
}
SWAPS = {
    "eyes-a": dict(front=("body-l-overlay", {"open": "body-l-eyes-open", "closed": "body-l-eyes-closed"})),
    "eyes-b": dict(front=("body-r-overlay", {"open": "body-r-eyes-open", "closed": "body-r-eyes-closed"})),
    "eyes-c": dict(front=("body-f-overlay", {"open": "body-f-eyes-open", "closed": "body-f-eyes-closed"})),
}
# per mole and view: (height, how far it can slide before its foot shows under the rocks, pixels to sink fully)
SIZE = dict(a=dict(front=(17, 5, 13), back=(19, 4, 14)),
            b=dict(front=(20, 5, 16), back=(21, 4, 16)),
            c=dict(front=(29, 8, 26), back=(34, 4, 27)))

def one(g, t):
    """Mole g sunk by t (0 rest, 1 only its crown over the rocks); t below 0 stretches it up."""
    if t <= 0: return {g: dict(sy=1 - t)}
    out = {}
    for view, (h, slide, full) in SIZE[g].items():
        n = t * full
        out[view] = dict(d=n) if n <= slide else dict(d=slide, sy=(h - (n - slide)) / h)
    return {g: out}
def S(a, b=None, c=None):
    b = a if b is None else b; c = b if c is None else c
    return {**one("a", a), **one("b", b), **one("c", c)}
def at(f, pose): return {"all": dict(f=f), **pose}
REST = {}
SHUT = {"eyes-a": "closed", "eyes-b": "closed", "eyes-c": "closed"}

MOVES = {
    "Attack": dict(length=54, what="all three duck under, tunnel forward and burst up one after another", poses=[
        (0, REST), (3, S(-0.06)), (6, S(0.45)), (9, {**S(1), **SHUT}),
        (15, at(-2, {**S(1), **SHUT})), (18, at(4, {**S(1), **SHUT})),
        (21, at(9, {**S(-0.18, 0.5, 1), "eyes-c": "closed"})),
        (23, at(10, S(-0.08, -0.17, 0.45))),
        (25, at(11, S(0, -0.07, -0.14))),
        (29, at(10, S(-0.04, 0, -0.06))),
        (33, at(10, S(0.45))), (36, at(6, {**S(1), **SHUT})), (40, at(1, {**S(1), **SHUT})),
        (44, S(0.4)), (47, S(-0.06)), (50, REST)]),
    "Hit": dict(length=28, what="jolts back, all three flinching down with their eyes shut", poses=[
        (0, REST), (2, at(-4, {**S(0.3, 0.2, 0.12), **SHUT})),
        (5, at(-6, {**S(0.5, 0.4, 0.25), **SHUT})),
        (8, at(-4, {**S(0.3, 0.3, 0.15), **SHUT})),
        (11, at(-5, {**S(0.45, 0.3, 0.22), **SHUT})),
        (15, at(-3, {**S(0.2, 0.15, 0.1), **SHUT})),
        (19, at(-1, S(-0.05))), (23, REST)]),
    "Faint": dict(length=58, what="the three sink into the ground one after another, the tall one last", poses=[
        (0, REST), (4, {**S(0.08), **SHUT}), (10, {**S(0.3, 0.1, 0.06), **SHUT}),
        (16, {**S(0.6, 0.3, 0.1), **SHUT}), (22, {**S(1, 0.6, 0.2), **SHUT}),
        (28, {**S(1, 1, 0.4), **SHUT}), (33, {**S(1, 1, 0.65), **SHUT}),
        (38, {**S(1, 1, 0.95), **SHUT}), (42, {**S(1, 1, 0.88), **SHUT}), (46, {**S(1, 1, 1), **SHUT})]),
}
