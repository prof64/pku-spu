SPRITE = "black2-white2/0126-magmar.spu"
# Magmar: an upright fire-breather with clawed arms held high and a flame-tipped tail.
# It attacks with a lunging claw swipe, reels back when struck, and topples forward onto the floor.
PIVOT = dict(front=(3, 0), back=(-7, 0))
GROUPS = {
    # everything above the feet: squashes and leans as one, about the ankles
    "upper": dict(front=["hand-r", "foot", "kata", "part-4", "head", "mouse", "body", "kata-l", "foot-l", "hand-l", "tail", "hi"],
                  back=["tail01", "ef01", "r-arm01", "r-shou01", "body01", "head02", "head01", "mouth01", "l-shou01", "l-arm01", "r-leg01", "l-leg01"],
                  pivot=dict(front=(3, -8), back=(-7, -8))),
    "head": dict(front=["part-4", "head", "mouse"], back=["head02", "head01", "mouth01"],
                 pivot=dict(front=(1, -40), back=(-5, -38)), parent="upper"),
    # the arm nearer the foe (it does the swiping) and the other one
    "arm-lead": dict(front=["hand-l"], back=["r-arm01"], pivot=dict(front=(-10, -32), back=(5, -35)), parent="upper"),
    "arm-rear": dict(front=["hand-r"], back=["l-arm01"], pivot=dict(front=(17, -31), back=(-12, -36)), parent="upper"),
    # the tail carries its flame
    "tail": dict(front=["tail", "hi"], back=["tail01", "ef01"], pivot=dict(front=(4, -18), back=(-7, -17)), parent="upper"),
    # the flame sits on the tail tip by one row of pixels: it is pressed on when the tail turns
    "flame": dict(front=["hi"], back=["ef01"], pivot=dict(front=(31, -28), back=(-34, -26)), parent="tail"),
}
SWAPS = {"eyes": dict(front=("head-overlay", {"open": "head-eyes-open", "closed": "head-eyes-closed"}),
                      back=("head01-overlay", {"open": "head01-eyes-open", "closed": "head01-eyes-closed"}))}

REST = {}
SHUT = {"eyes": "closed"}
def arms(lead, rear): return {"arm-lead": dict(turn=lead), "arm-rear": dict(turn=rear)}

# lying face down, head toward the foe; the tail stays level on the floor behind, flame still burning
def down(lift, lead=-45, rear=10, tail=-90):
    return {"all": dict(turn=90, f=-11, d=lift), **SHUT, **arms(lead, rear), "tail": dict(turn=tail)}
L = dict(front=-12, back=-21)
def tip(turn, f, by): return dict(front=dict(turn=turn, f=f, d=L["front"] + by), back=dict(turn=turn, f=f, d=L["back"] + by))
def fallen(by, **kw):
    p = down(0, **kw); a = p["all"]
    p["all"] = dict(front=dict(a, d=L["front"] + by), back=dict(a, d=L["back"] + by)); return p

# (the front flame is also kept a little slimmer, as the Idle draws it mid-flicker, which holds its ember to it)
def flame(fx=0.8, fy=0.9, bx=1.0, by=1.0, **front):
    return {"flame": dict(front=dict(dict(x=-1, y=2, sx=fx, sy=fy), **front), back=dict(x=1, y=2, sx=bx, sy=by))}
def pressed(moves):
    for m in moves.values():
        m["poses"] = [(t, {**flame(), **p} if p else p) for t, p in m["poses"]]
    return moves
def dying(k): return flame(fx=0.8 * k, fy=0.9 * k, bx=k, by=k)      # the tail flame burns low once it is down

MOVES = pressed({
    "Attack": dict(length=48, what="rears back with a claw raised, lunges and swipes it down", poses=[
        (0, REST),
        (3, {"upper": dict(sy=0.96), **arms(-12, 5)}),
        (6, {"all": dict(f=-2), "upper": dict(sy=0.92), "head": dict(f=-1), **arms(-28, 10), "tail": dict(turn=8)}),
        (10, {"all": dict(f=-4), "upper": dict(sy=0.9), "head": dict(f=-2), **arms(-40, 14), "tail": dict(turn=12)}),
        (16, {"all": dict(f=3, d=-2), "upper": dict(sy=1.04), "head": dict(f=1), **arms(10, -5), "tail": dict(turn=-6)}),
        (19, {"all": dict(f=9, d=-3), "upper": dict(sy=1.03), "head": dict(f=2), **arms(55, -15), "tail": dict(turn=-14)}),
        (22, {"all": dict(f=12), "upper": dict(sy=0.94), "head": dict(f=3, d=1), **arms(95, -20), "tail": dict(turn=-18)}),
        (28, {"all": dict(f=12), "upper": dict(sy=0.96), "head": dict(f=2), **arms(85, -15), "tail": dict(turn=-10)}),
        (32, {"all": dict(f=7), "upper": dict(sy=1.0), **arms(45, -8), "tail": dict(turn=-4)}),
        (36, {"all": dict(f=3), **arms(18, 0)}),
        (40, {"upper": dict(sy=0.97), **arms(5, 0)}),
        (43, REST)]),
    "Hit": dict(length=30, what="reels back, eyes shut, arms thrown up, then steadies", poses=[
        (0, REST),
        (2, {"all": dict(f=-4), "upper": dict(turn=-6, sy=0.95), "head": dict(f=-2), **SHUT, **arms(-20, -15), "tail": dict(turn=10)}),
        (5, {"all": dict(f=-7), "upper": dict(turn=-9, sy=0.93), "head": dict(f=-3), **SHUT, **arms(-32, -24), "tail": dict(turn=16)}),
        (9, {"all": dict(f=-6), "upper": dict(turn=-5, sy=0.96), "head": dict(f=-2), **SHUT, **arms(-22, -16), "tail": dict(turn=8)}),
        (13, {"all": dict(f=-6), "upper": dict(sy=0.97), "head": dict(f=-1), **SHUT, **arms(-26, -20), "tail": dict(turn=10)}),
        (17, {"all": dict(f=-4), "upper": dict(sy=0.98), **SHUT, **arms(-12, -8)}),
        (21, {"all": dict(f=-2), **arms(-5, -3)}),
        (25, REST)]),
    "Faint": dict(length=60, what="staggers back, sags, then topples forward and lies flat, tail flame still lit", poses=[
        (0, REST),
        (4, {"all": dict(f=-3), "upper": dict(turn=-6), "head": dict(f=-2), **SHUT, **arms(-18, -12), **flame(fx=0.9, fy=1.0, rot=-10)}),
        (9, {"all": dict(f=-5), "upper": dict(turn=-8, sy=0.96), "head": dict(f=-2), **SHUT, **arms(-10, -6), "tail": dict(turn=8)}),
        (15, {"all": dict(f=-6), "upper": dict(sy=0.95), "head": dict(d=2), **SHUT, **arms(12, 8)}),
        (21, {"all": dict(f=-7), "upper": dict(sy=0.9), "head": dict(d=3, f=1), **SHUT, **arms(30, 20), "tail": dict(turn=-8)}),
        (26, {"all": tip(30, -8, 12), "head": dict(d=2), **SHUT, **arms(10, 15), "tail": dict(turn=-30)}),
        (29, {"all": tip(60, -10, 5), **SHUT, **arms(-20, 12), "tail": dict(turn=-60)}),
        (32, fallen(1)), (35, fallen(-2, lead=-38)), (38, {**fallen(0), **dying(0.85)}),
        (44, {**fallen(0), **dying(0.7)}), (50, {**fallen(0), **dying(0.55)})]),
})
