SPRITE = "black2-white2/0124-jynx.spu"
# Jynx: a head of long hair over a wide skirt that glides on the floor, two thin arms held out.
# It attacks with a gliding lunge and a slap, shrinks back when struck, and swoons over onto its side.
GROUPS = {
    # everything above the skirt: slides on the skirt, the skirt stays on the floor
    "upper": dict(front=["atama", "kami", "kami2", "kuti", "bura", "te01", "te02"],
                  back=["atama", "kami", "kami-2", "kami-3", "kami-4", "kami-5", "r-ude", "l-ude"],
                  pivot=dict(front=(0, -20), back=(0, -18))),
    "head": dict(front=["atama", "kami", "kami2", "kuti"], back=["atama", "kami", "kami-2", "kami-3", "kami-4", "kami-5"],
                 pivot=dict(front=(2, -25), back=(-2, -22)), parent="upper"),
    # the arm on the foe's side (the lower one), and the far arm (the raised one)
    "arm-fore": dict(front=["te01"], back=["r-ude"], pivot=dict(front=(-9, -23), back=(5, -24)), parent="upper"),
    "arm-rear": dict(front=["te02"], back=["l-ude"], pivot=dict(front=(17, -29), back=(-16, -29)), parent="upper"),
    # the skirt, about the hem corner it falls onto: cloth, so it goes flat once it is lying down
    "skirt": dict(front=["karada01", "karada02", "karada03"], back=["nuno", "nuno-2", "nuno-3"], pivot=dict(front=(32, 0), back=(-29, 0))),
}
# the back view shows only hair, so only the front swaps its eyes
SWAPS = {"eyes": dict(front=("atama-overlay", {"open": "atama-eyes-open", "closed": "atama-eyes-closed"}))}

REST = {}
SHUT = {"eyes": "closed"}
def arms(fore, rear): return {"arm-fore": dict(turn=fore), "arm-rear": dict(turn=rear)}
# the same with the foe-side arm set per view: raised far in the front view it would hide behind the hair
def arms2(front, back, rear): return {"arm-fore": dict(front=dict(turn=front), back=dict(turn=back)), "arm-rear": dict(turn=rear)}
LIMP = arms(130, -130)                      # both arms hanging down its sides
def slump(n): return {"upper": dict(front=dict(x=n), back=dict(x=-n))}   # head and shoulders slid over, in the body's own frame
# lying on its side, fallen away from the foe: the whole body a quarter turn, lifted so its flank is on the floor,
# the skirt gone flat and the head slid over to rest on the floor beside it
def down(lift=0, flat=0.6, over=11, wide=1.0):
    return {"all": dict(front=dict(turn=-90, f=4, d=-33 + lift, sx=wide), back=dict(turn=-90, f=4, d=-27 + lift, sx=wide)),
            "skirt": dict(sx=flat), **slump(over), **SHUT, **LIMP,
            "arm-rear": dict(front=dict(turn=-150), back=dict(turn=-168))}     # the arm under it, tucked along its side

MOVES = {
    "Attack": dict(length=48, what="draws back with its hand raised, glides in and slaps", poses=[
        (0, REST),
        (3, {"all": dict(f=-2, sy=0.96), **arms2(-8, -20, -8)}),
        (6, {"all": dict(f=-3, sy=0.92), "upper": dict(f=-2), **arms2(-14, -45, -18)}),
        (13, {"all": dict(f=-4, sy=0.90), "upper": dict(f=-3), **arms2(-22, -60, -25)}),
        (17, {"all": dict(f=4, d=-2, sy=1.04), "upper": dict(f=2), **arms(-20, 0)}),
        (20, {"all": dict(f=10, d=-1, sy=1.02), "upper": dict(f=4), **arms(45, 20)}),
        (23, {"all": dict(f=12, sy=0.95), "upper": dict(f=4), **arms(80, 30)}),
        (30, {"all": dict(f=9, sy=0.98), "upper": dict(f=2), **arms(50, 18)}),
        (35, {"all": dict(f=4), "upper": dict(f=1), **arms(20, 8)}),
        (40, {"all": dict(f=1, sy=0.97), **arms(-6, 0)}),
        (44, REST)]),
    "Hit": dict(length=30, what="jolts back with its eyes shut, hands flung forward, and shudders", poses=[
        (0, REST),
        (2, {"all": dict(f=-4), "upper": dict(f=-2), **SHUT, **arms(20, 15)}),
        (5, {"all": dict(f=-8, sy=0.92), "upper": dict(f=-4), **SHUT, **arms(40, 30)}),
        (9, {"all": dict(f=-6, sy=0.97), "upper": dict(f=-2), **SHUT, **arms(18, 12)}),
        (13, {"all": dict(f=-6, sy=0.94), "upper": dict(f=-3), **SHUT, **arms(28, 20)}),
        (17, {"all": dict(f=-4), "upper": dict(f=-1), **SHUT, **arms(12, 8)}),
        (22, {"all": dict(f=-1), **arms(4, 0)}),
        (26, REST)]),
    "Faint": dict(length=60, what="sways as its arms drop limp, then swoons over onto its side and lies still", poses=[
        (0, REST),
        (5, {"upper": dict(f=-2), **SHUT, **arms(40, -40)}),
        (11, {"all": dict(sy=0.97), "upper": dict(f=2), **SHUT, **arms(95, -95)}),
        (17, {"all": dict(sy=0.92), "upper": dict(f=-3), **SHUT, **LIMP}),
        (23, {"all": dict(front=dict(turn=-30, f=1, d=-12), back=dict(turn=-30, f=1, d=-9)), **slump(2), **SHUT, **LIMP}),
        (27, {"all": dict(front=dict(turn=-65, f=3, d=-26), back=dict(turn=-65, f=3, d=-22)), "skirt": dict(sx=0.85), **slump(6), **SHUT, **LIMP}),
        (31, down(2, 0.55, 11, 0.92)), (35, down(-2, 0.66, 10)), (39, down())]),
}
