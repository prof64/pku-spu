SPRITE = "black2-white2/0141-kabutops.spu"
# Kabutops: a lean biped with a scythe for each forearm. It rears its raised scythe back and slashes down
# across the foe on a lunge, reels back with its eyes shut, and buckles and topples onto its back.
GROUPS = {
    # everything above the hips leans as one about the hips; the legs stay under it
    "upper": dict(front=["karada", "atama", "o", "kama", "ude", "kama2", "ude2"],
                  back=["body01", "head01", "tail01", "l-hand01", "l-arm01", "r-hand01", "r-arm01"],
                  pivot=dict(front=(4, -24), back=(0, -24))),
    "head": dict(front=["atama"], back=["head01"], pivot=dict(front=(2, -38), back=(1, -36)), parent="upper"),
    # the raised scythe (its right arm): the one that slashes
    "slash": dict(front=["kama2", "ude2"], back=["r-hand01", "r-arm01"], pivot=dict(front=(-4, -39), back=(9, -35)), parent="upper"),
    # the lower scythe (its left arm)
    "guard": dict(front=["kama", "ude"], back=["l-hand01", "l-arm01"], pivot=dict(front=(8, -36), back=(-6, -35)), parent="upper"),
    "tail": dict(front=["o"], back=["tail01"], pivot=dict(front=(9, -28), back=(0, -28)), parent="upper"),
}
SWAPS = {"eyes": dict(front=("atama-overlay", {"open": "atama-eyes-open", "closed": "atama-eyes-closed"}))}

REST = {}
SHUT = {"eyes": "closed"}
def up(lean=0, slash=0, guard=0, head=0, tail=0, **kw):
    return {"upper": dict(turn=lean, **kw), "slash": dict(turn=slash), "guard": dict(turn=guard), "head": dict(f=head), "tail": dict(turn=tail)}
# toppling forward: the whole body turned toward the foe about its feet, slid back and lifted so that it
# ends face down on the floor; the raised scythe is thrown out ahead of the head, the other sticks up,
# and the head drops the last two pixels to the floor
def fall(deg, slide, lift, slash, guard=0, tail=0, lean=0):
    return {"all": dict(front=dict(rot=-deg, x=slide, y=-lift[0]), back=dict(rot=deg, x=-slide, y=-lift[1])), **SHUT,
            "upper": dict(turn=lean), "head": dict(f=2 if deg == 90 else 0), "slash": dict(turn=slash), "guard": dict(turn=guard), "tail": dict(turn=tail)}

MOVES = {
    "Attack": dict(length=52, what="rears its raised scythe back, lunges and slashes down across the foe", poses=[
        (0, REST), (3, up(-3, -15, 4)),
        (6, {"all": dict(f=-3), **up(-7, -35, 8, -1, 6)}),
        (14, {"all": dict(f=-4), **up(-9, -45, 10, -1, 8)}),
        (17, {"all": dict(f=4, d=-2), **up(2, -25, 0, 0, 0)}),
        (20, {"all": dict(f=11, d=-1), **up(8, 40, -12, 1, -8)}),
        (23, {"all": dict(f=13), **up(10, 80, -18, 2, -10)}),
        (30, {"all": dict(f=12), **up(8, 72, -14, 1, -6)}),
        (35, {"all": dict(f=6, d=-1), **up(3, 30, -5)}),
        (40, {"all": dict(f=2), **up(0, 8, 0)}), (45, REST)]),
    "Hit": dict(length=30, what="reels back with its eyes shut, scythes thrown wide", poses=[
        (0, REST), (2, {"all": dict(f=-4), **up(-7, -18, 14, -1, 8), **SHUT}),
        (5, {"all": dict(f=-7), **up(-11, -28, 22, -2, 12), **SHUT}),
        (9, {"all": dict(f=-6), **up(-8, -20, 15, -1, 8), **SHUT}),
        (13, {"all": dict(f=-7), **up(-10, -24, 18, -2, 10), **SHUT}),
        (18, {"all": dict(f=-3), **up(-4, -10, 7), **SHUT}),
        (24, REST)]),
    "Faint": dict(length=60, what="reels, buckles at the knees and pitches forward onto its face, one scythe flung out ahead", poses=[
        (0, REST), (5, {**up(-5, -10, 8, -1), **SHUT}),
        (11, {**up(3, -18, -6, 1, d=1), **SHUT}),
        (17, {**up(6, -30, -10, 1, d=3), **SHUT}),
        (22, fall(14, 2, (0, 2), -42, -12, lean=4)),
        (25, fall(40, 6, (3, 10), -60, -8)),
        (28, fall(68, 12, (9, 17), -78, -4)),
        (31, fall(90, 16, (13, 20), -90, 0)), (34, fall(90, 17, (16, 23), -84, 10, 6)),
        (38, fall(90, 18, (13, 20), -90, 0)), (44, fall(90, 18, (13, 20), -90, -14, -8)),
        (50, fall(90, 18, (13, 20), -90, -22, -12))]),
}
