SPRITE = "black2-white2/0094-gengar.spu"
# Gengar: a round body on two short legs, arms raised. It crouches back, hops in and swings its leading arm
# down in a punch, cringes when struck, and topples onto its back.
# Part names here are the sprite's own (several are misnamed there): in front "ha" is the grin, "hear" the
# head spikes, "mimi1"/"mimi2" the ears, "hand-l"/"hand-r" the arms, "body" the body with the eyes.
# Its right arm leads (front: on the left, "hand-l"; back: on the right, "ude"; the other arm is hidden in the back).
GROUPS = {
    "upper": dict(front=["body", "ha", "hear", "mimi1", "mimi2", "hand-r", "hand-l", "tail"],
                  back=["body", "r-mimi", "l-mimi", "ude", "ke3", "ke2-c", "ke2-b", "ke2-a", "ke1", "shippo"],
                  pivot=dict(front=(5, -6), back=(-1, -4))),
    "arm-lead": dict(front=["hand-l"], back=["ude"], pivot=dict(front=(-9, -25), back=(14, -22)), parent="upper"),
    "arm-far": dict(front=["hand-r"], back=[], pivot=dict(front=(20, -28), back=(0, 0)), parent="upper"),
    "ear-lead": dict(front=["mimi2"], back=["r-mimi"], pivot=dict(front=(-5, -33), back=(3, -36)), parent="upper"),
    "ear-far": dict(front=["mimi1"], back=["l-mimi"], pivot=dict(front=(10, -37), back=(-10, -38)), parent="upper"),
}
SWAPS = {"eyes": dict(front=("body-overlay", {"open": "hand-r-eyes-open", "closed": "hand-r-eyes-closed"})),
         "grin": dict(front=("ha", {"rest": "asisaki-l-2", "wide": "asisaki-l-3"}))}
REST = {}
SHUT = {"eyes": "closed"}
def arms(a, b=None): return {"arm-lead": dict(turn=a), "arm-far": dict(turn=a if b is None else b)}
def ears(a): return {"ear-lead": dict(turn=a), "ear-far": dict(turn=a)}
# on its back: the whole body turned a quarter away from the foe, lifted so it rests on the floor
def down(lift, arm=-30, ear=0):
    return {"all": dict(front=dict(turn=-90, d=-30 + lift, f=5), back=dict(turn=-90, d=-26 + lift, x=10)), **SHUT, **arms(arm, 55), "ear-lead": dict(turn=ear), "ear-far": dict(turn=40 + ear)}

MOVES = {
    "Attack": dict(length=48, what="crouches back with its arm cocked, hops in and punches down, hops back", poses=[
        (0, REST), (3, {"upper": dict(sy=0.95), **arms(-12)}),
        (6, {"all": dict(f=-2), "upper": dict(sy=0.9, sx=1.04), **arms(-30, -15), **ears(-12)}),
        (13, {"all": dict(f=-3), "upper": dict(sy=0.86, sx=1.06), **arms(-45, -20), **ears(-18), "grin": "wide"}),
        (17, {"all": dict(f=4, d=-4), "upper": dict(sy=1.06, sx=0.97), **arms(20, 0), **ears(10), "grin": "wide"}),
        (20, {"all": dict(f=10, d=-5), "upper": dict(sy=1.04), **arms(55, 15), **ears(18), "grin": "wide"}),
        (23, {"all": dict(f=12), "upper": dict(sy=0.9, sx=1.04), **arms(80, 25), **ears(8), "grin": "wide"}),
        (29, {"all": dict(f=12), "upper": dict(sy=0.94), **arms(75, 20), "grin": "wide"}),
        (33, {"all": dict(f=6, d=-4), **arms(40, 5), **ears(-8)}),
        (38, {"all": dict(f=1), "upper": dict(sy=0.94), **arms(10, 0)}), (42, REST)]),
    "Hit": dict(length=28, what="knocked back and squashed, eyes shut, arms and ears thrown back", poses=[
        (0, REST), (2, {"all": dict(f=-5), "upper": dict(sy=0.93, sx=1.03), **SHUT, **arms(-25), **ears(-18)}),
        (5, {"all": dict(f=-8), "upper": dict(sy=0.88, sx=1.05), **SHUT, **arms(-40), **ears(-28)}),
        (8, {"all": dict(f=-6), "upper": dict(sy=1.03), **SHUT, **arms(-20), **ears(-12)}),
        (12, {"all": dict(f=-7), "upper": dict(sy=0.94), **SHUT, **arms(-28), **ears(-18)}),
        (16, {"all": dict(f=-4), **SHUT, **arms(-12), **ears(-8)}),
        (20, {"all": dict(f=-1)}), (24, REST)]),
    "Faint": dict(length=58, what="its eyes close, it sways, then topples onto its back and lies still", poses=[
        (0, REST), (5, {"upper": dict(sy=0.96), **SHUT, **arms(-10), **ears(-8)}),
        (11, {"all": dict(f=1), "upper": dict(sy=0.98, sx=1.02), **SHUT, **arms(-20), **ears(-14)}),
        (17, {"all": dict(f=-1), "upper": dict(sy=0.93, sx=1.03), **SHUT, **arms(-30), **ears(-20)}),
        (23, {"all": dict(front=dict(turn=-30, d=-4), back=dict(turn=-30, d=-4, x=3)), **SHUT, **arms(-40), **ears(-25)}),
        (26, {"all": dict(front=dict(turn=-60, d=-14, f=2), back=dict(turn=-60, d=-13, x=7)), **SHUT, **arms(-40, 20), **ears(-15)}),
        (29, down(0, -45, -10)), (33, down(-3, -35, 6)), (37, down(0))]),
}
