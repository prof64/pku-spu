SPRITE = "black2-white2/0182-bellossom.spu"
# Bellossom: a small dancing flower. It attacks with a springing hop that rams the foe with its flower
# crown, flinches back when struck, and wilts and topples forward onto its side.
# Its right side faces the foe in both views: the "near" parts are the right-hand ones (screen left in
# front, screen right in back).
GROUPS = {
    # the leaf skirt: squashes and stretches about the floor
    "skirt": dict(front=["ha-00-a", "ha-01-a", "ha-02r-a", "ha-02l-a", "ha-03r-a", "ha-03l-a"],
                  back=["kusa1", "kusa2", "kusa3", "kusa4", "kusa5", "kusa6"],
                  pivot=dict(front=(0, 0), back=(0, 0))),
    # the yellow outer leaves flare from the waist
    "leaf-near": dict(front=["ha-02r-a"], back=["kusa4"], pivot=dict(front=(-7, -15), back=(6, -15)), parent="skirt"),
    "leaf-far": dict(front=["ha-02l-a"], back=["kusa3"], pivot=dict(front=(7, -15), back=(-6, -15)), parent="skirt"),
    # head, flowers, chest and hands: slide as one on top of the skirt (never squashed)
    "upper": dict(front=["head-a", "flower-l-a", "flower-r-a", "body-a", "hand-l-a", "hand-r-a"],
                  back=["body", "hana-l", "hana-r", "hand-l", "hand-r"],
                  pivot=dict(front=(0, -14), back=(0, -13))),
    "flower-near": dict(front=["flower-r-a"], back=["hana-r"], pivot=dict(front=(-4, -28), back=(4, -27)), parent="upper"),
    "flower-far": dict(front=["flower-l-a"], back=["hana-l"], pivot=dict(front=(4, -28), back=(-4, -27)), parent="upper"),
    "hand-near": dict(front=["hand-r-a"], back=["hand-r"], pivot=dict(front=(-5, -18), back=(3, -18)), parent="upper"),
    "hand-far": dict(front=["hand-l-a"], back=["hand-l"], pivot=dict(front=(2, -18), back=(-3, -18)), parent="upper"),
}
SWAPS = {"eyes": dict(front=("head-a-overlay", {"open": "head-a-eyes-open", "closed": "head-a-eyes-closed"}))}


def slide(toward, down=0, **more):
    """Slid sideways toward the foe (on screen, in both views) and down."""
    return dict(front=dict(x=-toward, d=down, **more), back=dict(x=toward, d=down, **more))


def P(sy=1.0, sx=1.0, f=0, d=0, turn=0, uf=0, ud=0, ut=0, flare=0, fn=(0, 0), ff=(0, 0), hn=(0, 0), hf=(0, 0), shut=False):
    """One pose. sy, sx: the skirt squashed about the floor, the upper body riding down on it.
    f, d, turn: the whole body. uf, ud, ut: the upper body slid and leaned on the skirt.
    flare: the outer leaves swung out (negative: tucked in). fn, ff: near and far flower slid (toward, down).
    hn, hf: near and far hand slid (toward, down)."""
    p = {"skirt": dict(sy=sy, sx=sx), "upper": slide(uf, ud + round((1 - sy) * 16), turn=ut),
         "leaf-near": dict(turn=-flare), "leaf-far": dict(turn=flare),
         "flower-near": slide(*fn), "flower-far": slide(*ff), "hand-near": slide(*hn), "hand-far": slide(*hf)}
    if f or d or turn: p["all"] = dict(f=f, d=d, turn=turn)
    if shut: p["eyes"] = "closed"
    return p

REST = {}
WIND = dict(sy=0.85, sx=1.06, f=-4, uf=-2, fn=(-1, 0), ff=(-1, 0), flare=10, hn=(-1, 0), hf=(-1, 0), shut=True)
# lying on its side, fallen toward the foe: the whole body a quarter turn, the skirt crumpled and tucked,
# the flowers splayed off the face, lifted so it rests on the floor
def tipped(p, turn, front, back):
    """The whole body turned toward the foe about the feet, then moved (x, d) per view to rest on the floor."""
    p["all"] = dict(front=dict(turn=turn, x=front[0], d=front[1]), back=dict(turn=turn, x=back[0], d=back[1])); return p
def lie(lift=0, flare=-6, sx=0.85):
    return tipped(P(sx=sx, flare=flare, fn=(1, -1), ff=(-1, -1), shut=True), 90, (4, -15 - lift), (-4, -14 - lift))

MOVES = {
    "Attack": dict(length=52, what="sinks back, springs forward and rams the foe with its flower crown, hops back", poses=[
        (0, REST),
        (4, P(sy=0.93, f=-2, uf=-1, flare=4)),
        (8, P(**WIND)),
        (14, P(**dict(WIND, sy=0.83, f=-5))),
        (17, P(sy=1.08, sx=0.95, f=4, d=-4, uf=2, ut=6, ff=(-2, 0), flare=-8, hn=(2, -2))),
        (20, P(sy=1.05, sx=0.97, f=10, d=-5, uf=3, ut=8, fn=(0, -1), ff=(-1, 0), flare=-10, hn=(3, -2), hf=(2, -1))),
        (23, P(sy=0.86, sx=1.08, f=14, uf=5, ut=8, fn=(2, 0), ff=(1, 0), flare=16, hn=(5, -2), hf=(3, -1))),
        (26, P(sy=0.9, sx=1.06, f=14, uf=4, ut=4, fn=(2, 0), ff=(1, 0), flare=12, hn=(4, -1), hf=(2, -1))),
        (32, P(sy=0.95, sx=1.03, f=13, uf=2, fn=(1, 0), ff=(1, 0), flare=6, hn=(2, 0), hf=(1, 0))),
        (37, P(sy=1.04, f=7, d=-3, uf=-1, fn=(-1, 0), ff=(-1, 0), flare=-4)),
        (41, P(sy=0.93, f=2, flare=5)),
        (46, P(sy=0.98, flare=1)),
        (49, REST)]),
    "Hit": dict(length=30, what="flinches back with its eyes shut, flowers and leaves jolting", poses=[
        (0, REST),
        (2, P(sy=0.94, sx=1.03, f=-5, uf=-2, fn=(2, 0), flare=8, hn=(-1, -2), hf=(-1, -2), shut=True)),
        (5, P(sy=0.92, sx=1.04, f=-7, uf=-3, ut=-5, fn=(2, 0), flare=12, hn=(-1, -2), hf=(-1, -2), shut=True)),
        (9, P(sy=0.96, f=-5, uf=-2, flare=6, hn=(0, -1), hf=(0, -1), shut=True)),
        (13, P(sy=0.94, sx=1.03, f=-6, uf=-2, fn=(1, 0), flare=9, hn=(0, -2), hf=(0, -2), shut=True)),
        (18, P(sy=0.97, f=-3, uf=-1, flare=4, shut=True)),
        (23, P(f=-1, flare=2)),
        (27, REST)]),
    "Faint": dict(length=60, what="sways, wilts, then topples forward onto its side and lies still", poses=[
        (0, REST),
        (5, P(f=-1, uf=-2, fn=(-1, 0), ff=(-1, 0), flare=3, shut=True)),
        (11, P(uf=2, fn=(1, 0), ff=(1, 0), flare=-2, shut=True)),
        (16, P(sy=0.9, sx=1.04, ud=1, fn=(2, 2), ff=(-2, 2), flare=8, shut=True)),
        (21, tipped(P(sy=0.92, ud=1, fn=(2, 2), ff=(-2, 2), flare=8, shut=True), 28, (0, -5), (0, -5))),
        (24, tipped(P(sy=0.95, fn=(2, 1), ff=(-1, 1), flare=2, shut=True), 62, (2, -13), (-2, -15))),
        (27, lie()),
        (31, lie(2, flare=-2)),
        (35, lie()),
    ]),
}
