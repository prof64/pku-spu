SPRITE = "black2-white2/0047-parasect.spu"
# Parasect: a bug under one huge mushroom cap. It rears back, lunges and brings its big claw down,
# is shoved back with its eyes squeezed to slits, and faints toppling over onto its side under the cap.
PIVOT = dict(front=(4, 0), back=(-1, 0))
GROUPS = {
    # the big claw each view shows best, turning at its shoulder; the back view has only this one
    "claw-a": dict(front=["hand-r"], back=["arm-r", "hand-r"], pivot=dict(front=(17, -24), back=(9, -20))),
    "claw-b": dict(front=["hand-l", "hand-l2"], back=[], pivot=dict(front=(-10, -29), back=(0, 0))),
    # the cap: too big to turn, it only slides a pixel or two on the body
    "cap": dict(front=["kinoko"], back=["head"], pivot=dict(front=(8, -25), back=(-5, -20))),
    # the eyes are their own part with no closed drawing: squashed flat they read as shut
    "eye": dict(front=["eye"], back=[], pivot=dict(front=(0, -20), back=(0, 0))),
}
SWAPS = {}

def claws(a, b=None): return {"claw-a": dict(turn=a), "claw-b": dict(turn=a if b is None else b)}
REST = {}
# the big claw swings out to the side and across in front; from behind it is seen thrusting past the cap
def slash(front, back, b): return {"claw-a": dict(front=dict(turn=front), back=dict(turn=back)), "claw-b": dict(turn=b)}
SHUT = {"eye": dict(sy=0.4)}
# toppling away from the foe about its feet, which slide out forward; lifted so its side rests on the floor
def tip(turn, f, front, back, claw=0, shut=True):
    return {"all": dict(front=dict(turn=turn, f=f, d=front), back=dict(turn=turn, f=f, d=back)), **(SHUT if shut else {}), **claws(claw)}

MOVES = {
    "Attack": dict(length=50, what="rears back with its big claw lifted, lunges and slashes it across, steps back", poses=[
        (0, REST),
        (3, {"all": dict(sy=0.95), **slash(20, 8, 6)}),
        (7, {"all": dict(f=-3, sy=0.9), **slash(50, 16, 12), "cap": dict(d=1)}),
        (14, {"all": dict(f=-4, sy=0.87), **slash(64, 22, 15), "cap": dict(d=1)}),
        (17, {"all": dict(f=3, d=-3, sy=1.04), **slash(30, -30, -10), "cap": dict(d=-1)}),
        (20, {"all": dict(f=10, d=-4, sy=1.03), **slash(-20, -75, -24), "cap": dict(f=-1)}),
        (23, {"all": dict(f=12, sy=0.92), **slash(-48, -40, 8), "cap": dict(f=1, d=1)}),
        (29, {"all": dict(f=11, sy=0.96), **slash(-36, -24, 4)}),
        (35, {"all": dict(f=5, d=-2), **slash(-14, -10, -4)}),
        (40, {"all": dict(sy=0.96), **slash(4, 4, 2)}),
        (44, REST)]),
    "Hit": dict(length=32, what="shoved back with its eyes squeezed shut and claws thrown up, then steadies", poses=[
        (0, REST),
        (2, {"all": dict(f=-5, sy=0.95), **SHUT, **claws(-25), "cap": dict(f=-2, d=-1)}),
        (5, {"all": dict(f=-9, sy=0.9), **SHUT, **claws(-42), "cap": dict(f=-3)}),
        (9, {"all": dict(f=-8, sy=0.94), **SHUT, **claws(-26), "cap": dict(f=-1)}),
        (13, {"all": dict(f=-9, sy=0.92), **SHUT, **claws(-34), "cap": dict(f=-2)}),
        (17, {"all": dict(f=-5, sy=0.97), **SHUT, **claws(-12)}),
        (22, {"all": dict(f=-2), **claws(-5)}),
        (27, REST)]),
    "Faint": dict(length=60, what="sways under its cap, its legs give, and it topples over onto its side and lies still", poses=[
        (0, REST),
        (5, {"all": dict(sy=0.96), **SHUT, "cap": dict(f=-1), **claws(6)}),
        (11, {"all": dict(f=1), **SHUT, "cap": dict(f=1), **claws(-6)}),
        (17, {"all": dict(sy=0.9), **SHUT, "cap": dict(f=-2), **claws(10)}),
        (23, tip(-25, 3, -6, -5, 5)),
        (26, tip(-55, 7, -18, -13, 12)),
        (29, tip(-90, 12, -32, -23, 22)),
        (32, tip(-90, 12, -34, -25, 12)),
        (36, tip(-90, 12, -32, -23, 26)),
        (44, tip(-90, 12, -32, -23, 34)),
        (50, tip(-90, 12, -32, -23, 28))]),
}
