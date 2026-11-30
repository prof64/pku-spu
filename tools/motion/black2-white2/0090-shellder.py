SPRITE = "black2-white2/0090-shellder.spu"
# Shellder: a clam with a tongue. It springs forward with its shell gaping and clamps shut, slams shut and
# skids back when struck, and is flipped over onto its back to faint.
GROUPS = {
    # the top half of the shell, hinged at the back of the clam (the side away from the foe)
    "top": dict(front=["head2", "head"], back=["head01"], pivot=dict(front=(18, -16), back=(-12, -10))),
    # the tongue, from the corner of the mouth (the back view does not show it)
    "tongue": dict(front=["sita"], back=[], pivot=dict(front=(-1, -6), back=(0, 0))),
}
SWAPS = {"eyes": dict(front=("body-overlay", {"open": "body-eyes-open", "closed": "body-eyes-closed"}))}

REST = {}
SHUT = {"eyes": "closed"}
def gape(up, a): return {"top": dict(d=-up, turn=-a)}          # the top half lifted and swung open
# the top half pressed down over the face (from behind there is less to press into: the lower half shows above it)
def clamp(dn=2, sy=0.85): return {"top": dict(front=dict(d=dn, sy=sy), back=dict(d=1, sy=max(sy, 0.93)))}
def tongue(sx, sy=1.0): return {"tongue": dict(sx=sx, sy=sy)}
# on its back: turned right over, lifted so the top of the shell rests on the floor
def over(lift, sy=1.0, t=0.9): return {"all": dict(turn=-180, d=lift, f=-6, sy=sy), **SHUT, "tongue": dict(sx=t, sy=0.9, front=dict(sx=t, sy=0.9, rot=35)), **clamp(1, 0.95)}

MOVES = {
    "Attack": dict(length=46, what="shuts tight and pulls back, springs forward gaping, clamps shut", poses=[
        (0, REST),
        (3, {"all": dict(f=-2, sy=0.94), **clamp(1, 0.93), **tongue(0.75)}),
        (6, {"all": dict(f=-4, sy=0.88), **clamp(1, 0.9), **tongue(0.55)}),
        (13, {"all": dict(f=-5, sy=0.85), **clamp(2, 0.88), **tongue(0.5)}),
        (16, {"all": dict(f=4, d=-4, sy=1.05), **gape(2, 6), **tongue(1.2)}),
        (19, {"all": dict(f=12, d=-6, sy=1.04), **gape(3, 9), **tongue(1.4)}),
        (22, {"all": dict(f=13, d=-1), **gape(2, 6), **tongue(1.2)}),
        (24, {"all": dict(f=13, sy=0.9), **clamp(3, 0.8), **tongue(0.5), **SHUT}),
        (30, {"all": dict(f=12, sy=0.95), **clamp(2, 0.88), **tongue(0.7)}),
        (34, {"all": dict(f=6, d=-3)}),
        (38, {"all": dict(f=2, sy=0.95)}),
        (42, REST)]),
    "Hit": dict(length=28, what="slams shut and skids back", poses=[
        (0, REST),
        (2, {"all": dict(f=-5, d=-2), **clamp(2, 0.82), **tongue(0.5), **SHUT}),
        (5, {"all": dict(f=-8, d=-3, turn=-9), **clamp(3, 0.8), **tongue(0.4), **SHUT}),
        (8, {"all": dict(f=-8, sy=0.9), **clamp(3, 0.8), **tongue(0.4), **SHUT}),
        (12, {"all": dict(f=-6), **clamp(2, 0.85), **tongue(0.5), **SHUT}),
        (16, {"all": dict(f=-7, sy=0.95), **clamp(2, 0.88), **tongue(0.5), **SHUT}),
        (20, {"all": dict(f=-3), **clamp(1, 0.95), **tongue(0.8)}),
        (24, REST)]),
    "Faint": dict(length=58, what="gapes, is flipped over backward onto its shell, rocks and lies still", poses=[
        (0, REST),
        (4, {**gape(3, 10), **tongue(1.25), **SHUT}),
        (10, {"all": dict(sy=0.92), **clamp(1, 0.92), **tongue(1.3, 0.85), **SHUT}),
        (16, {"all": dict(f=-2, d=-5), **gape(3, 10), **tongue(1.2), **SHUT}),
        (20, {"all": dict(turn=-45, d=-12, f=-3), **gape(2, 6), **tongue(1.0), **SHUT}),
        (23, {"all": dict(turn=-90, d=-20, f=-4), **tongue(0.8), **SHUT}),
        (26, {"all": dict(turn=-135, d=-32, f=-5), **tongue(0.6), **SHUT}),
        (29, over(-27)),
        (33, over(-30)),
        (37, over(-25, 0.92)),
        (42, over(-27))]),
}
