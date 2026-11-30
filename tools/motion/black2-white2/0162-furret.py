SPRITE = "black2-white2/0162-furret.spu"
# Furret: a long ferret sitting up on its coiled body. It attacks by drawing back and darting at the foe
# head first, flinches back with its eyes shut when struck, and keels over onto its side.
GROUPS = {
    # neck, head and paws: slides and squashes on top of the coiled body (which stays with the feet)
    "upper": dict(front=["kubi-a", "head-a", "mimi-l-a", "mimi-r-a", "hand-l-a", "hand-r-a"],
                  back=["kubi", "atama", "mimi-l", "mimi-r", "hand-l", "hand-l-b", "hand-r"],
                  pivot=dict(front=(8, -14), back=(5, -14))),
    "head": dict(front=["head-a", "mimi-l-a", "mimi-r-a"], back=["atama", "mimi-l", "mimi-r"],
                 pivot=dict(front=(8, -30), back=(8, -34)), parent="upper"),
    "ear-l": dict(front=["mimi-l-a"], back=["mimi-l"], pivot=dict(front=(9, -46), back=(7, -47)), parent="head"),
    "ear-r": dict(front=["mimi-r-a"], back=["mimi-r"], pivot=dict(front=(1, -45), back=(15, -49)), parent="head"),
    "tail": dict(front=["tail-a", "tail-01-b", "tail-02-b"], back=["o1", "o2"],
                 pivot=dict(front=(-6, -7), back=(-8, -8))),
}
SWAPS = {"eyes": dict(front=("head-a-overlay", {"open": "head-a-eyes-open", "closed": "head-a-eyes-closed"}),
                      back=("atama-overlay", {"open": "atama-eyes-open", "closed": "atama-eyes-closed"}))}

def ears(a): return {"ear-l": dict(turn=a), "ear-r": dict(turn=a)}
REST = {}
SHUT = {"eyes": "closed"}
# keeling over: the whole animal turns away from the foe about its feet; each view's (x, lift) keeps it in the
# frame and on the floor. Seen from behind the tail would end under the floor, so there it swings round to
# lie over the body, as it does in the front view.
def fall(a, front, back, btail=0, ear=-40):
    return {"all": dict(front=dict(rot=a, x=-front[0], y=-front[1]), back=dict(rot=-a, x=back[0], y=-back[1])),
            "tail": dict(front={}, back=dict(rot=btail)), **SHUT, **ears(ear)}

MOVES = {
    "Attack": dict(length=48, what="draws back low, darts at the foe head first, slips back", poses=[
        (0, REST), (3, {"upper": dict(sy=0.96), "head": dict(d=1), **ears(-10)}),
        (6, {"all": dict(f=-3), "upper": dict(sy=0.92, f=-1), "head": dict(d=2, f=-1), **ears(-25), "tail": dict(turn=6)}),
        (13, {"all": dict(f=-4), "upper": dict(sy=0.89, f=-2), "head": dict(d=2, f=-1), **ears(-30), "tail": dict(turn=8)}),
        (17, {"all": dict(f=5, d=-2), "upper": dict(f=1, sy=1.03), "head": dict(f=2), **ears(15), "tail": dict(turn=-8)}),
        (20, {"all": dict(f=12, d=-3), "upper": dict(f=2, sy=1.04), "head": dict(f=3), **ears(25), "tail": dict(turn=-12)}),
        (26, {"all": dict(f=12), "upper": dict(f=1, sy=0.95), "head": dict(f=1), **ears(8), "tail": dict(turn=-5)}),
        (31, {"all": dict(f=5, d=-2), **ears(-10), "tail": dict(turn=4)}),
        (36, {"upper": dict(sy=0.96), **ears(-6)}), (40, REST)]),
    "Hit": dict(length=28, what="jolts back with its eyes shut, ears flat", poses=[
        (0, REST), (2, {"all": dict(f=-4), "upper": dict(f=-1, sy=0.95), "head": dict(f=-2), **SHUT, **ears(-30), "tail": dict(turn=8)}),
        (5, {"all": dict(f=-6), "upper": dict(f=-2, sy=0.92), "head": dict(f=-2, d=1), **SHUT, **ears(-40), "tail": dict(turn=12)}),
        (9, {"all": dict(f=-4), "upper": dict(f=-1), "head": dict(f=-1), **SHUT, **ears(-25), "tail": dict(turn=5)}),
        (13, {"all": dict(f=-5), "upper": dict(f=-1, sy=0.96), "head": dict(f=-2), **SHUT, **ears(-30), "tail": dict(turn=8)}),
        (18, {"all": dict(f=-2), **ears(-12)}), (23, REST)]),
    "Faint": dict(length=58, what="sways, sags, then keels over onto its side and lies still", poses=[
        (0, REST), (5, {"upper": dict(f=-1), "head": dict(f=-1), **SHUT, **ears(-15)}),
        (11, {"upper": dict(f=1), "head": dict(f=1, d=1), **SHUT, **ears(-25)}),
        (17, {"upper": dict(f=-1, sy=0.92), "head": dict(f=-2, d=2), **SHUT, **ears(-35), "tail": dict(turn=-6)}),
        (23, fall(35, (5, 3), (4, 2), 30)), (27, fall(70, (14, 12), (10, 10), 65)),
        (31, fall(90, (20, 20), (14, 16), 90)), (35, fall(90, (20, 23), (14, 19), 90, -35)), (39, fall(90, (20, 20), (14, 16), 90))]),
}
