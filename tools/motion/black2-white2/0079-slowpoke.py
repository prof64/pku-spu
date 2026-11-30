SPRITE = "black2-white2/0079-slowpoke.spu"
# Slowpoke: lies on its belly, tail curled up over its back. It attacks with a slow shove of its whole
# body, head first; flinches back when struck; and goes limp: sags flat, head down, tail dropped behind it.
GROUPS = {
    "head": dict(front=["atama", "ago"], back=["atama", "ago"], pivot=dict(front=(5, -12), back=(8, -14))),
    "tail": dict(front=["o1", "o2"], back=["shippo2", "shippo1"], pivot=dict(front=(26, -17), back=(-18, -12))),
    "tip": dict(front=["o2"], back=["shippo1"], pivot=dict(front=(31, -28), back=(-24, -30)), parent="tail"),
}
# the back view shows no eyes
SWAPS = {"eyes": dict(front=("atama-overlay", {"open": "atama-eyes-open", "closed": "atama-eyes-closed"}))}

def tail(a, b=0): return {"tail": dict(turn=a), "tip": dict(turn=b)}
REST = {}
SHUT = {"eyes": "closed"}

# the tail dropped to the floor behind it: each view needs its own angle to end lying on the ground
def limp(f, b, tip=-10, lift=0): return {"tail": dict(front=dict(turn=f, d=lift), back=dict(turn=b, d=lift)), "tip": dict(turn=tip)}

MOVES = {
    "Attack": dict(length=50, what="draws back, shoves forward head first with its tail trailing, settles back", poses=[
        (0, REST),
        (3, {"all": dict(f=-1, sy=0.96), **tail(-6)}),
        (6, {"all": dict(f=-3, sy=0.90), "head": dict(f=-2), **tail(-12, -8)}),
        (14, {"all": dict(f=-4, sy=0.88), "head": dict(f=-2), **tail(-16, -12)}),
        (17, {"all": dict(f=4, d=-2, sy=1.04), "head": dict(f=2), **tail(-20, -14)}),
        (20, {"all": dict(f=12, d=-3, sy=1.05), "head": dict(f=4), **tail(-24, -16)}),
        (24, {"all": dict(f=12, sy=0.92), "head": dict(f=3), **tail(-6)}),
        (27, {"all": dict(f=12, sy=0.96), "head": dict(f=2), **tail(8, 6)}),
        (32, {"all": dict(f=9), "head": dict(f=1), **tail(3)}),
        (36, {"all": dict(f=5), **tail(-6)}),
        (40, {"all": dict(f=2, sy=0.97), **tail(-3)}),
        (44, REST)]),
    "Hit": dict(length=30, what="jolts back with its eyes shut, tail flung forward", poses=[
        (0, REST),
        (2, {"all": dict(f=-4, sy=0.95), "head": dict(f=-2, d=-1), **SHUT, **tail(6, 4)}),
        (5, {"all": dict(f=-7, sy=0.92), "head": dict(f=-3, d=-1), **SHUT, **tail(10, 8)}),
        (9, {"all": dict(f=-5), "head": dict(f=-2), **SHUT, **tail(-8)}),
        (13, {"all": dict(f=-6), "head": dict(f=-2), **SHUT, **tail(-12, -6)}),
        (18, {"all": dict(f=-3), "head": dict(f=-1), **SHUT, **tail(-5)}),
        (23, {"all": dict(f=-1)}),
        (26, REST)]),
    "Faint": dict(length=60, what="lifts its head, eyes closing, then sags flat with its tail dropping to the floor", poses=[
        (0, REST),
        (5, {"head": dict(d=-2, f=-1), **SHUT, **tail(6)}),
        (11, {"all": dict(sy=1.03), "head": dict(d=-3, f=-2), **SHUT, **tail(10, 4)}),
        (17, {"all": dict(sy=0.95), "head": dict(d=0), **SHUT, **tail(-12, -8)}),
        (22, {"all": dict(sy=0.88), "head": dict(f=2, d=1), **SHUT, **limp(-45, -40, -15)}),
        (26, {"all": dict(sy=0.80), "head": dict(f=3, d=1), **SHUT, **limp(-85, -70, -20)}),
        (30, {"all": dict(sy=0.76), "head": dict(f=3, d=1), **SHUT, **limp(-125, -102, -10, -3)}),
        (35, {"all": dict(sy=0.80), "head": dict(f=3, d=1), **SHUT, **limp(-116, -94, -10, -3)}),
        (40, {"all": dict(sy=0.78), "head": dict(f=3, d=1), **SHUT, **limp(-125, -102, -10, -3)})]),
}
