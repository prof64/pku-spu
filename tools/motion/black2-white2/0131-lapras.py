SPRITE = "black2-white2/0131-lapras.spu"
# Lapras: a heavy sea creature on its belly, long neck, shell on its back. Its neck and chest are one big
# drawing, so nothing big is turned: the body slides and squashes about the floor, the head rides the top
# of the neck (and slides down it), and the thin flippers turn at their roots.
GROUPS = {
    # neck, chest and shell: squash about the floor
    "upper": dict(front=["kubi", "koura"], back=["koura", "body", "neck"], pivot=dict(front=(4, -2), back=(0, -6))),
    # the neck (with the chest, in the front view): sinks further than the shell when it faints
    "neck": dict(front=["kubi"], back=["neck"], pivot=dict(front=(4, -2), back=(12, -13)), parent="upper"),
    # the head (the back view's ears ride on it); it is placed by hand so it never squashes
    "head": dict(front=["atama"], back=["head", "ear-l", "ear-r"], pivot=dict(front=(-2, -48), back=(9, -50))),
    "fin-lead": dict(front=["asi1"], back=["hand-r"], pivot=dict(front=(-7, -12), back=(14, -17))),
    "fin-side": dict(front=["asi2"], back=["hand-l"], pivot=dict(front=(8, -11), back=(-16, -21))),
    "fin-rear": dict(front=["asi3"], back=["tail-l"], pivot=dict(front=(25, -13), back=(-19, -12))),
    "tail": dict(front=[], back=["tail-c"], pivot=dict(front=(0, 0), back=(-8, -10))),
}
SWAPS = {"eyes": dict(front=("atama-overlay", {"open": "atama-eyes-open", "closed": "atama-eyes-closed"}),
                      back=("head-overlay", {"open": "head-eyes-open", "closed": "head-eyes-closed"}))}

def body(sy, hf=0, hd=0, neck=1.0):
    """The body squashed to sy (the neck by `neck` more), the head following the top of the neck, then hf toward the foe and hd down."""
    return {"upper": dict(sy=sy), "neck": dict(sy=neck), "head": dict(f=hf, d=round(50 * (1 - sy)) + hd)}
def fins(a):
    """Flipper tips lifted by a degrees (negative: pressed down)."""
    return {"fin-lead": dict(front=dict(rot=a), back=dict(rot=-a)), "fin-side": dict(front=dict(rot=-a), back=dict(rot=a)),
            "fin-rear": dict(front=dict(rot=-a), back=dict(rot=a)), "tail": dict(back=dict(rot=a * 0.6))}
def sink(sy, neck, front, back, fin=-6):
    """Going down: the body squashed, the neck more, the head laid where each view shows it best, eyes shut."""
    return {"upper": dict(sy=sy), "neck": dict(sy=neck), "head": dict(front=front, back=back), "eyes": "closed", **fins(fin)}
REST = {}
SHUT = {"eyes": "closed"}

MOVES = {
    "Attack": dict(length=50, what="draws its neck back and down, surges forward and slams its body down", poses=[
        (0, REST),
        (3, {**body(0.95, hf=-1), **fins(8)}),
        (7, {"all": dict(f=-3), **body(0.88, hf=-3), **fins(16)}),
        (14, {"all": dict(f=-4), **body(0.85, hf=-4), **fins(22)}),
        (18, {"all": dict(f=4, d=-4), **body(1.07, hf=2), **fins(-8)}),
        (21, {"all": dict(f=11, d=-6), **body(1.06, hf=5, hd=1), **fins(-14)}),
        (24, {"all": dict(f=13), **body(0.84, hf=6, hd=3), **fins(12)}),
        (30, {"all": dict(f=13), **body(0.9, hf=4, hd=1), **fins(6)}),
        (35, {"all": dict(f=7, d=-2), **body(1.0, hf=1), **fins(10)}),
        (40, {"all": dict(f=2), **body(0.96), **fins(4)}),
        (44, REST)]),
    "Hit": dict(length=30, what="jolts back with its head thrown back and eyes shut", poses=[
        (0, REST),
        (2, {"all": dict(f=-5), **body(0.94, hf=-4), **SHUT, **fins(18)}),
        (5, {"all": dict(f=-8), **body(0.9, hf=-6, hd=1), **SHUT, **fins(26)}),
        (9, {"all": dict(f=-6), **body(0.95, hf=-3), **SHUT, **fins(14)}),
        (13, {"all": dict(f=-7), **body(0.92, hf=-5), **SHUT, **fins(20)}),
        (18, {"all": dict(f=-3), **body(0.97, hf=-2), **SHUT, **fins(8)}),
        (22, {"all": dict(f=-1), **body(1.0), **fins(3)}),
        (25, REST)]),
    "Faint": dict(length=58, what="sways, sinks onto its belly and lets its head drop to the floor", poses=[
        (0, REST),
        (5, {**body(0.98, hf=-3), **SHUT, **fins(6)}),
        (11, {**body(0.96, hf=2, hd=1), **SHUT, **fins(-4)}),
        (17, {**body(0.93, hf=-2, hd=2), **SHUT, **fins(4)}),
        (23, sink(0.86, 0.95, front=dict(f=1, d=12), back=dict(x=2, y=12))),
        (27, sink(0.78, 0.85, front=dict(f=2, d=23), back=dict(x=6, y=22), fin=-10)),
        (31, sink(0.70, 0.70, front=dict(f=3, d=37), back=dict(x=11, y=31), fin=-12)),
        (34, sink(0.66, 0.60, front=dict(f=4, d=41), back=dict(x=14, y=35), fin=-8)),
        (38, sink(0.70, 0.60, front=dict(f=4, d=39), back=dict(x=14, y=33), fin=-12)),
        (42, sink(0.68, 0.60, front=dict(f=4, d=40), back=dict(x=14, y=34), fin=-12))]),
}
