SPRITE = "black2-white2/0034-nidoking.spu"
# Nidoking: a heavy upright brute with a thick tail. It rears back with its claws up and lunges, slamming them down;
# staggers back with its head snapped away; and topples forward onto its belly, chin on the floor, tail dropped behind.
GROUPS = {
    # the trunk (with its spines), carrying head, arms and tail
    "upper": dict(front=["body"], back=["karada", "toge1", "toge2", "r-ude"], pivot=dict(front=(5, -15), back=(0, -8))),
    "head": dict(front=["head"], back=["atama"], pivot=dict(front=(-5, -42), back=(12, -40)), parent="upper"),
    # its left arm: the one with the big shoulder in front, the only arm seen from behind
    "arm-l": dict(front=["hand"], back=["l-ude1", "l-ude2"], pivot=dict(front=(5, -43), back=(4, -38)), parent="upper"),
    # its right arm, reaching at the foe in the front view (hidden by the body from behind)
    "arm-r": dict(front=["hand-l"], pivot=dict(front=(-15, -40)), parent="upper"),
    "tail": dict(front=["tail"], back=["shippo1"], pivot=dict(front=(21, -16), back=(-10, -12)), parent="upper"),
    "tail2": dict(back=["shippo2"], pivot=dict(back=(-30, -13)), parent="tail"),
    "tail3": dict(back=["shippo3"], pivot=dict(back=(-37, -24)), parent="tail2"),
    "leg-l": dict(front=["foot-r"], back=["l-asi", "l-ashi2"], pivot=dict(front=(18, -1), back=(9, -1))),
    "leg-r": dict(front=["foot-l"], back=["r-asi"], pivot=dict(front=(-10, -8), back=(-18, -16))),
}
SWAPS = {"eyes": dict(front=("head-overlay", {"open": "head-eyes-open", "closed": "head-eyes-closed"}),
                      back=("atama-overlay", {"open": "atama-eyes-open", "closed": "atama-eyes-closed"}))}

REST = {}
SHUT = {"eyes": "closed"}
def arms(a): return {"arm-l": dict(rot=-a), "arm-r": dict(rot=a)}          # claws raised (positive) or swung down
def tail(a): return {"tail": dict(front=dict(turn=a), back=dict(turn=0.3 * a)), "tail2": dict(turn=0.6 * a), "tail3": dict(turn=0.5 * a)}

def fall(k, lift=0, back=0):
    """Toppling forward: k from 0 (standing) to 1 (flat on its belly). The head keeps its chin down and ends on
    the floor ahead of the body; the left arm drops along the flank; the legs and the tail end on the floor behind."""
    return {
        "all": dict(front=dict(turn=90 * k, f=-31 * k, d=-3.6 * k - lift), back=dict(turn=90 * k, f=-25 * k - back, d=-29 * k - lift)),
        "head": dict(front=dict(rot=90 * k, y=-19 * k, x=-5 * k), back=dict(rot=-90 * k, y=-14 * k, x=-1 * k)),
        "arm-l": dict(front=dict(rot=90 * k), back=dict(rot=90 * k)),
        "arm-r": dict(front=dict(rot=90 * k, x=9 * k)),
        "tail": dict(front=dict(rot=180 * k, x=-16 * k), back=dict(rot=-90 * k, x=17 * k)),
        "leg-l": dict(front=dict(x=-5 * k)),
        "leg-r": dict(front=dict(x=5 * k)),
        **SHUT}

MOVES = {
    "Attack": dict(length=54, what="rears back with its claws up, lunges and slams them down", poses=[
        (0, REST),
        (4, {"all": dict(f=-2), "head": dict(d=-1), **arms(12), **tail(-5)}),
        (8, {"all": dict(f=-4), "upper": dict(sy=1.03), "head": dict(f=-2, d=-3), **arms(32), **tail(-10)}),
        (14, {"all": dict(f=-5), "upper": dict(sy=1.05), "head": dict(f=-3, d=-4), **arms(42), **tail(-14)}),
        (18, {"all": dict(f=5), "head": dict(f=2), **arms(15), **tail(4)}),
        (21, {"all": dict(f=13), "upper": dict(sy=0.94), "head": dict(f=4, d=3), **arms(-25), **tail(16)}),
        (26, {"all": dict(f=13), "upper": dict(sy=0.92), "head": dict(f=4, d=4), **arms(-30), **tail(10)}),
        (32, {"all": dict(f=8), "head": dict(f=2, d=1), **arms(-10), **tail(-4)}),
        (38, {"all": dict(f=3), "upper": dict(sy=0.98), **tail(3)}),
        (43, REST)]),
    "Hit": dict(length=32, what="staggers back, head snapped away, eyes shut", poses=[
        (0, REST),
        (2, {"all": dict(f=-4), "upper": dict(sy=0.97), "head": dict(f=-3, d=-2), **arms(18), **tail(-8), **SHUT}),
        (5, {"all": dict(f=-8), "upper": dict(sy=0.94), "head": dict(f=-4, d=-3), **arms(30), **tail(-14), **SHUT}),
        (9, {"all": dict(f=-7), "upper": dict(sy=0.98), "head": dict(f=-3, d=-1), **arms(20), **tail(-6), **SHUT}),
        (13, {"all": dict(f=-7), "upper": dict(sy=0.95), "head": dict(f=-4, d=-2), **arms(26), **tail(-10), **SHUT}),
        (18, {"all": dict(f=-4), "head": dict(f=-2), **arms(10), **tail(-4), **SHUT}),
        (23, {"all": dict(f=-1), **arms(3)}),
        (27, REST)]),
    "Faint": dict(length=62, what="sways, then topples forward flat on its belly, chin on the floor", poses=[
        (0, REST),
        (5, {"all": dict(f=-3), "head": dict(f=-2, d=-1), **arms(10), **SHUT}),
        (11, {"all": dict(f=1), "upper": dict(sy=0.97), "head": dict(f=1, d=2), **arms(-8), **SHUT}),
        (17, {"all": dict(f=-2), "head": dict(d=1), **arms(4), **SHUT}),
        (23, {"upper": dict(sy=0.95), "head": dict(f=2, d=4), **arms(-15), **tail(-8), **SHUT}),
        (27, fall(0.33, 3)), (30, fall(0.67, 5, 8)), (33, fall(1.0, -1)), (36, fall(1.0, 2)), (40, fall(1.0))]),
}
