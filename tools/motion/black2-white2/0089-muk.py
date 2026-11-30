SPRITE = "black2-white2/0089-muk.spu"
# Muk: a big heap of sludge with one arm held high. It sinks back, then surges forward and slams the arm
# down over its head; it flattens away when struck; it melts into a wide puddle when it faints.
GROUPS = {
    # the puddle drawing runs up behind the head, so the whole heap squashes as one (the default "all", about the floor)
    # the raised arm, from where it leaves the heap
    "arm": dict(front=["hand2", "hand", "hand3", "hand4", "hand5"], back=["arm-l", "hand-l", "finger-a", "finger-b"],
                pivot=dict(front=(32, -24), back=(-16, -24))),
    # the hand at its top, about the wrist
    "hand": dict(front=["hand", "hand3", "hand4", "hand5"], back=["hand-l", "finger-a", "finger-b"],
                 pivot=dict(front=(33, -46), back=(4, -54)), parent="arm"),
}
PIVOT = dict(front=(4, 0), back=(0, 0))
SWAPS = {"eyes": dict(front=("head-overlay", {"open": "head-eyes-open", "closed": "head-eyes-closed"}),
                      back=("head-overlay", {"open": "head-eyes-open", "closed": "head-eyes-closed"}))}
REST = {}
SHUT = {"eyes": "closed"}
def heap(sy, sx=1.0, f=0): return {"all": dict(sy=sy, sx=sx, f=f)}
# from behind the arm stands beyond the head and would swing out of sight behind it: there it leans less and the hand tips more
def arm(a, h=0):
    if a > 0: return {"arm": dict(front=dict(turn=a), back=dict(turn=round(a * 0.4))), "hand": dict(front=dict(turn=h), back=dict(turn=h + round(a * 0.5)))}
    return {"arm": dict(turn=a), "hand": dict(turn=h)}

MOVES = {
    "Attack": dict(length=52, what="sinks back with its arm cocked, then surges forward and slams the arm down", poses=[
        (0, REST),
        (3, {**heap(0.94, 1.02), **arm(-6)}),
        (7, {**heap(0.86, 1.05, f=-3), **arm(-14, -8)}),
        (15, {**heap(0.82, 1.06, f=-4), **arm(-18, -12)}),
        (18, {**heap(1.07, 0.98, f=4), **arm(8)}),
        (21, {**heap(1.08, 0.97, f=11), **arm(30, 10)}),
        (24, {**heap(0.93, 1.03, f=12), **arm(42, 18)}),
        (31, {**heap(0.95, 1.02, f=11), **arm(38, 14)}),
        (36, {**heap(1.02, 1.0, f=6), **arm(18)}),
        (41, {**heap(0.97, 1.01, f=2), **arm(5)}),
        (46, REST)]),
    "Hit": dict(length=30, what="is knocked back and flattens with its eyes shut, arm thrown back, then wobbles upright", poses=[
        (0, REST),
        (2, {**heap(0.91, 1.04, f=-4), **arm(-14, -10), **SHUT}),
        (5, {**heap(0.83, 1.07, f=-8), **arm(-22, -16), **SHUT}),
        (9, {**heap(0.92, 1.04, f=-6), **arm(-14, -8), **SHUT}),
        (13, {**heap(0.87, 1.05, f=-7), **arm(-18, -12), **SHUT}),
        (17, {**heap(1.03, 0.99, f=-4), **arm(-8), **SHUT}),
        (21, {**heap(0.97, 1.01, f=-1), **arm(-3)}),
        (25, REST)]),
    "Faint": dict(length=60, what="sags, its arm drooping, then melts flat into a wide puddle and stays there", poses=[
        (0, REST),
        (4, {**heap(0.94, 1.02), **arm(-5), **SHUT}),
        (9, {**heap(1.03, 0.99), **arm(5, 10), **SHUT}),
        (15, {**heap(0.88, 1.04), **arm(0, 20), **SHUT}),
        (20, {**heap(0.76, 1.08), **SHUT}),
        (24, {**heap(0.64, 1.12), **SHUT}),
        (28, {**heap(0.54, 1.16), **SHUT}),
        (32, {**heap(0.46, 1.19), **SHUT}),
        (37, {**heap(0.40, 1.21), **SHUT}),
        (43, {**heap(0.43, 1.20), **SHUT}),
        (48, {**heap(0.40, 1.21), **SHUT})]),
}
