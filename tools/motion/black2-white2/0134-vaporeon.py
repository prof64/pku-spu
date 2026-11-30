SPRITE = "black2-white2/0134-vaporeon.spu"
# Vaporeon: sits upright with its finned tail curled round. It draws back and lunges head first, is knocked
# back with its eyes shut and its tail fin thrown up, and topples onto its side with the tail trailing behind.
GROUPS = {
    # all of it but the planted feet: squashes about the floor
    "upper": dict(front=["atama", "karada", "sippo", "sippo2", "sippo3"],
                  back=["body", "head", "ear-r", "tosaka", "ear-l", "tail-a", "tail-b"],
                  pivot=dict(front=(0, -3), back=(2, -3))),
    "head": dict(front=["atama"], back=["head", "ear-r", "tosaka", "ear-l"],
                 pivot=dict(front=(6, -26), back=(-2, -26)), parent="upper"),
    # the free end of the tail, and the fin at its tip
    "tail": dict(front=["sippo2", "sippo3"], back=["tail-a", "tail-b"],
                 pivot=dict(front=(3, -6), back=(2, -9)), parent="upper"),
    "fin": dict(front=["sippo3"], back=["tail-b"], pivot=dict(front=(15, -11), back=(-14, -13)), parent="tail"),
}
# the back view has no face
SWAPS = {"eyes": dict(front=("atama-overlay", {"open": "atama-eyes-open", "closed": "atama-eyes-closed"}))}

REST = {}
SHUT = {"eyes": "closed"}
# the tail's free end swings about where it leaves the coil, the fin a little more about its own base
def tail(t, fin=0): return {"tail": dict(turn=t), "fin": dict(turn=fin)}
# lying on its side, head toward the foe, slid back so the head stays in the frame; the two views are
# lifted differently because sliding back also moves a view up (front) or down (back)
def down(lift, tf, tb, fin=-10, f=-14):
    return {"all": dict(front=dict(turn=90, d=lift, f=f), back=dict(turn=90, d=lift - 13, f=f)), **SHUT,
            "tail": dict(front=dict(turn=tf), back=dict(turn=tb)), "fin": dict(turn=fin)}

MOVES = {
    "Attack": dict(length=50, what="draws back with its fin raised, lunges head first, settles back", poses=[
        (0, REST),
        (3, {"all": dict(f=-1), "upper": dict(sy=0.97), "head": dict(f=-1), **tail(3, 6)}),
        (7, {"all": dict(f=-3), "upper": dict(sy=0.93), "head": dict(f=-2, d=1), **tail(6, 10)}),
        (14, {"all": dict(f=-4), "upper": dict(sy=0.9), "head": dict(f=-3, d=1), **tail(8, 14)}),
        (18, {"all": dict(f=3, d=-2), "upper": dict(sy=1.04), "head": dict(f=1), **tail(-3, -5)}),
        (21, {"all": dict(f=11, d=-3), "upper": dict(sy=1.03), "head": dict(f=3, d=2), **tail(-7, -10)}),
        (25, {"all": dict(f=12), "upper": dict(sy=0.94), "head": dict(f=4, d=3), **tail(-4, -6)}),
        (31, {"all": dict(f=11), "upper": dict(sy=0.97), "head": dict(f=2, d=1), **tail(3, 5)}),
        (35, {"all": dict(f=5, d=-2), **tail(-3, -4)}),
        (39, {"upper": dict(sy=0.96), **tail(2, 3)}),
        (43, REST)]),
    "Hit": dict(length=30, what="knocked back with its eyes shut, tail fin thrown up, then steadies", poses=[
        (0, REST),
        (2, {"all": dict(f=-4, d=-1), "upper": dict(sy=0.95), "head": dict(f=-2), **SHUT, **tail(5, 8)}),
        (5, {"all": dict(f=-8), "upper": dict(sy=0.9), "head": dict(f=-3, d=1), **SHUT, **tail(9, 16)}),
        (9, {"all": dict(f=-6), "upper": dict(sy=0.95), "head": dict(f=-1), **SHUT, **tail(4, 6)}),
        (13, {"all": dict(f=-7), "upper": dict(sy=0.92), "head": dict(f=-2, d=1), **SHUT, **tail(7, 12)}),
        (17, {"all": dict(f=-4), "upper": dict(sy=0.97), "head": dict(f=-1), **tail(2, 4)}),
        (22, {"all": dict(f=-1), **tail(-2, -3)}),
        (26, REST)]),
    "Faint": dict(length=60, what="sways, its head sinks, then it topples onto its side and lies still", poses=[
        (0, REST),
        (5, {"all": dict(f=-2), "head": dict(d=1), **SHUT, **tail(-2, -3)}),
        (11, {"all": dict(f=1), "upper": dict(sy=0.96), "head": dict(d=2, f=1), **SHUT, **tail(-4, -5)}),
        (17, {"all": dict(f=-2), "upper": dict(sy=0.92), "head": dict(d=4), **SHUT, **tail(-5, -8)}),
        (24, {"all": dict(f=-3), "upper": dict(sy=0.88), "head": dict(d=6, f=1), **SHUT, **tail(-6, -10)}),
        (28, {"all": dict(front=dict(turn=30, d=-4, f=-6), back=dict(turn=30, d=-8, f=-6)), **SHUT, **tail(-35, -10)}),
        (31, {"all": dict(front=dict(turn=62, d=-9, f=-10), back=dict(turn=62, d=-17, f=-10)), **SHUT, **tail(-70, -10)}),
        (34, down(-13, -118, -118)),
        (37, down(-15, -108, -108, -4)),
        (40, down(-13, -128, -126)),
        (47, down(-13, -134, -130, -12))]),
}
