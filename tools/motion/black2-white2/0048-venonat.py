SPRITE = "black2-white2/0048-venonat.spu"
# Venonat: a ball of fur on two feet. It attacks with a crouch and a springing tackle, is knocked back with
# its eyes squeezed to slits, and topples over backward onto its side.
GROUPS = {
    # the ball and everything on it: squashes over the planted feet
    "upper": dict(front=["body", "hear", "eye", "mouse", "s1", "s2", "hand-r", "hand-l"],
                  back=["body01", "parts01", "parts02", "parts03"],
                  pivot=dict(front=(2, -5), back=(0, -5))),
    # antennae and the tuft between them, each about its own root
    "ant-a": dict(front=["s1"], back=["parts02"], pivot=dict(front=(-3, -31), back=(6, -28)), parent="upper"),
    "ant-b": dict(front=["s2"], back=["parts03"], pivot=dict(front=(2, -31), back=(0, -28)), parent="upper"),
    "tuft": dict(front=["hear"], back=["parts01"], pivot=dict(front=(-1, -35), back=(4, -32)), parent="upper"),
    # the back view shows no face or hands
    "eyes": dict(front=["eye"], pivot=dict(front=(0, -26)), parent="upper"),
    "hand-a": dict(front=["hand-l"], pivot=dict(front=(-7, -14)), parent="upper"),
    "hand-b": dict(front=["hand-r"], pivot=dict(front=(6, -13)), parent="upper"),
}
SWAPS = {}

def ant(a, t=None): return {"ant-a": dict(turn=a), "ant-b": dict(turn=a), "tuft": dict(turn=a * 0.5 if t is None else t)}
def hands(up): return {"hand-a": dict(y=-up), "hand-b": dict(y=-up)}
SQUINT = {"eyes": dict(sy=0.45)}
SHUT = {"eyes": dict(sy=0.25)}
REST = {}
# on its side: the whole ball turned a quarter away from the foe, lifted so its flank rests on the floor
def down(lift, a=-30, turn=-90, slide=8):
    return {"all": dict(front=dict(turn=turn, x=-slide, y=lift - 4), back=dict(turn=turn, x=slide * 1.6, y=lift + 2)), **SHUT, **ant(a), **hands(0)}

MOVES = {
    "Attack": dict(length=50, what="crouches, springs forward in a tackle, hops back", poses=[
        (0, REST),
        (3, {"upper": dict(sy=0.93, sx=1.03), **ant(-12)}),
        (6, {"all": dict(f=-2), "upper": dict(sy=0.85, sx=1.07), **ant(-28), **SQUINT}),
        (12, {"all": dict(f=-3), "upper": dict(sy=0.8, sx=1.1), **ant(-34), **SQUINT}),
        (16, {"all": dict(f=3, d=-4), "upper": dict(sy=1.08, sx=0.96), **ant(-20), **hands(2)}),
        (18, {"all": dict(f=9, d=-7), "upper": dict(sy=1.06, sx=0.97), **ant(10), **hands(3)}),
        (20, {"all": dict(f=13, d=-5), "upper": dict(sy=1.0), **ant(32), **hands(3)}),
        (23, {"all": dict(f=13), "upper": dict(sy=0.86, sx=1.07), **ant(38), **hands(1)}),
        (28, {"all": dict(f=12), "upper": dict(sy=0.95, sx=1.02), **ant(14)}),
        (32, {"all": dict(f=7, d=-4), "upper": dict(sy=1.04), **ant(-14)}),
        (36, {"all": dict(f=2, d=-2), **ant(-20)}),
        (39, {"upper": dict(sy=0.92, sx=1.04), **ant(-8)}),
        (43, REST)]),
    "Hit": dict(length=28, what="knocked back, eyes squeezed shut, antennae whipping, then steadies", poses=[
        (0, REST),
        (2, {"all": dict(f=-4), "upper": dict(sy=0.92, sx=1.05), **SHUT, **ant(30), **hands(2)}),
        (4, {"all": dict(f=-7, d=-2), "upper": dict(sy=0.9, sx=1.06), **SHUT, **ant(40), **hands(3)}),
        (7, {"all": dict(f=-8), "upper": dict(sy=0.88, sx=1.07), **SHUT, **ant(18), **hands(3)}),
        (10, {"all": dict(f=-6), "upper": dict(sy=0.95, sx=1.03), **SHUT, **ant(-22), **hands(2)}),
        (13, {"all": dict(f=-7), "upper": dict(sy=0.91, sx=1.05), **SHUT, **ant(-10), **hands(2)}),
        (16, {"all": dict(f=-4), "upper": dict(sy=0.97), **SQUINT, **ant(8), **hands(1)}),
        (19, {"all": dict(f=-2), **SQUINT, **ant(-5)}),
        (22, REST)]),
    "Faint": dict(length=58, what="sways, sags, then topples backward onto its side and lies still", poses=[
        (0, REST),
        (5, {"all": dict(f=-2), "upper": dict(sy=0.96), **SQUINT, **ant(-14)}),
        (11, {"all": dict(f=1), "upper": dict(sy=0.93, sx=1.03), **SQUINT, **ant(10)}),
        (17, {"all": dict(f=-2), "upper": dict(sy=0.88, sx=1.06), **SHUT, **ant(-24)}),
        (23, {"all": dict(f=-3), "upper": dict(sy=0.84, sx=1.08), **SHUT, **ant(-36)}),
        (28, down(-3, -30, -30, 2)),
        (31, down(-11, -20, -62, 5)),
        (34, down(-20, -5)),
        (37, down(-23, -34)),
        (40, down(-20, -40)),
        (45, down(-20, -26))]),
}
