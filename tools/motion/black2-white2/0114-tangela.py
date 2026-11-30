SPRITE = "black2-white2/0114-tangela.spu"
# Tangela: a ball of vines on two feet. It attacks by coiling down, springing at the foe and lashing a vine out;
# struck, it is knocked back with every vine standing on end; it faints by toppling onto its side, vines gone limp.
PIVOT = dict(front=(5, 0), back=(-2, 0))
# each loose vine: (front part, back part), which way it points out of the ball in each view, and where it is rooted
VINES = {
    "lash": (("h6", (-1.0, 0.1), (-3, -31)), ("parts03", (0.9, -0.5), (10, -33))),     # the one nearest the foe
    "v1": (("part-0", (0.6, -0.8), (10, -29)), ("parts04", (-0.9, -0.45), (-10, -28))),
    "v2": (("part-2", (1.0, 0.0), (18, -27)), ("body02", (1.0, 0.1), (11, -22))),
    "v3": (("h2", (-0.9, 0.45), (-5, -20)), ("parts051", (0.9, 0.45), (11, -16))),
    "v4": (("h3", (-0.4, 0.9), (0, -14)), ("parts01", (0.55, 0.8), (5, -11))),
    "v5": (("part-6", (0.8, 0.55), (16, -18)), ("parts02", (-0.95, 0.35), (-12, -20))),
    "v6": (("h1", (-0.8, -0.6), (-1, -34)), ("parts041", (-0.95, -0.35), (-16, -29))),
    "v7": ((None, None, (0, 0)), ("parts05", (0.95, 0.25), (12, -20))),
}
GROUPS = {
    # the ball: everything but the feet, squashing about the floor between them
    "upper": dict(front=["part-0", "part-1", "part-2", "h6", "h2", "h3", "part-6", "h1", "body"],
                  back=["body02", "parts051", "parts02", "parts041", "parts04", "parts01", "body01", "parts05", "parts03"],
                  pivot=dict(front=(5, -5), back=(-2, -5))),
}
for name, (f, b) in VINES.items():
    GROUPS[name] = dict(front=[f[0]] if f[0] else [], back=[b[0]], pivot=dict(front=f[2], back=b[2]), parent="upper")
SWAPS = {"eyes": dict(front=("part-1-overlay", {"open": "part-1-eyes-open", "closed": "part-1-eyes-closed"}))}

def vines(out=0, lash=None, sag=0, fallen=False):
    """Every vine pushed `out` pixels from the ball (negative: pulled in) and hanging `sag` pixels lower; `lash`
    stretches the foe-side vine (how many times its length). Once the ball lies on its side, down is its own x."""
    pose = {}
    for name, (f, b) in VINES.items():
        per = {}
        for view, (part, way, _) in (("front", f), ("back", b)):
            if not part: continue
            x, y = out * way[0], out * way[1]
            if fallen: x += sag if view == "front" else -sag
            else: y += sag
            per[view] = dict(x=round(x), y=round(y))
            if name == "lash" and lash:
                per[view].update(sx=lash, sy=1 + (lash - 1) * 0.35)
        pose[name] = per
    return pose
REST = {}
SHUT = {"eyes": "closed"}
def down(lift, sag, squash=1.0): return {"all": dict(turn=-90, d=lift, sx=squash), **SHUT, **vines(0, sag=sag, fallen=True)}

MOVES = {
    "Attack": dict(length=48, what="coils down, springs at the foe and lashes a vine out", poses=[
        (0, REST),
        (3, {"upper": dict(sy=0.94, sx=1.02), **vines(-1)}),
        (6, {"all": dict(f=-2), "upper": dict(sy=0.86, sx=1.05), **SHUT, **vines(-2)}),
        (13, {"all": dict(f=-3), "upper": dict(sy=0.82, sx=1.07), **SHUT, **vines(-2)}),
        (16, {"all": dict(f=4, d=-4), "upper": dict(sy=1.08, sx=0.96), **vines(1, lash=1.3)}),
        (19, {"all": dict(f=9, d=-2), **vines(2, lash=1.7)}),
        (23, {"all": dict(f=10), "upper": dict(sy=0.92, sx=1.05), **vines(2, lash=1.5)}),
        (28, {"all": dict(f=6, d=-2), **vines(1, lash=1.2)}),
        (33, {"all": dict(f=3), "upper": dict(sy=0.95, sx=1.02), **vines(-1)}),
        (37, {"upper": dict(sy=0.97)}),
        (40, REST)]),
    "Hit": dict(length=28, what="knocked back, eyes shut, every vine standing on end", poses=[
        (0, REST),
        (2, {"all": dict(f=-5), "upper": dict(sx=0.92, sy=1.04), **SHUT, **vines(3)}),
        (5, {"all": dict(f=-8, d=-1), "upper": dict(sx=0.90, sy=1.06), **SHUT, **vines(4)}),
        (8, {"all": dict(f=-7), "upper": dict(sy=0.92, sx=1.06), **SHUT, **vines(1)}),
        (12, {"all": dict(f=-7), "upper": dict(sy=0.96), **SHUT, **vines(2)}),
        (16, {"all": dict(f=-4), **SHUT, **vines(-1)}),
        (20, {"all": dict(f=-2)}),
        (24, REST)]),
    "Faint": dict(length=58, what="wobbles, topples onto its side and lies with its vines limp", poses=[
        (0, REST),
        (5, {"upper": dict(f=2, sy=0.97), **SHUT, **vines(0, sag=1)}),
        (11, {"upper": dict(f=-2, sy=0.95), **SHUT, **vines(0, sag=1)}),
        (17, {"upper": dict(f=1, sy=0.92, sx=1.03), **SHUT, **vines(-1, sag=2)}),
        (23, {"all": dict(turn=-30, d=-3), **SHUT, **vines(1)}),
        (26, {"all": dict(turn=-60, d=-11), **SHUT, **vines(2)}),
        (29, down(-25, 0)),
        (33, down(-18, 2, 0.82)),
        (37, down(-20, 1, 0.92)),
        (41, down(-19, 2, 0.86))]),
}
