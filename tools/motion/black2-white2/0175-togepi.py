SPRITE = "black2-white2/0175-togepi.spu"
# Togepi: a baby in an eggshell. It hops into a headbutt, ducks into its shell when struck, and rolls over onto its back.
PIVOT = dict(front=(4, -11), back=(-1, -11))          # the egg's middle: it rolls about it
GROUPS = {
    # shell, head and arms squash as one about the bottom of the shell; the feet stay out of it
    "egg": dict(front=["body01", "head01", "l-arm01", "r-arm01"], back=["body01", "head01", "l-arm01", "r-arm01"],
                pivot=dict(front=(4, -1), back=(-1, -1))),
    "head": dict(front=["head01"], back=["head01"], pivot=dict(front=(4, -11), back=(-1, -11)), parent="egg"),
    "arm-l": dict(front=["l-arm01"], back=["l-arm01"], pivot=dict(front=(11, -12), back=(-8, -15)), parent="egg"),
    "arm-r": dict(front=["r-arm01"], back=["r-arm01"], pivot=dict(front=(-2, -18), back=(11, -16)), parent="egg"),
}
SWAPS = {"eyes": dict(front=("head01-overlay", {"open": "head01-eyes-open", "closed": "head01-eyes-closed"}))}

def arms(d): return {"arm-l": dict(d=d), "arm-r": dict(d=d)}
REST = {}
SHUT = {"eyes": "closed"}
def down(f, d=0, a=1): return {"all": dict(turn=-90, f=f, d=d), **SHUT, **arms(a)}

MOVES = {
    "Attack": dict(length=46, what="crouches into its shell, hops forward into a headbutt, hops back", poses=[
        (0, REST), (3, {"egg": dict(sy=0.94), **arms(1)}),
        (6, {"all": dict(f=-2), "egg": dict(sy=0.87), "head": dict(d=2), **SHUT, **arms(2)}),
        (13, {"all": dict(f=-3), "egg": dict(sy=0.83), "head": dict(d=3), **SHUT, **arms(2)}),
        (17, {"all": dict(f=5, d=-5), "egg": dict(sy=1.06), "head": dict(d=-2), **arms(-3)}),
        (20, {"all": dict(f=12, d=-6), "egg": dict(sy=1.04), "head": dict(d=-2, f=1), **arms(-3)}),
        (24, {"all": dict(f=12), "egg": dict(sy=0.88), "head": dict(d=1), **arms(1)}),
        (29, {"all": dict(f=6, d=-4), "egg": dict(sy=1.03), **arms(-2)}),
        (34, {"egg": dict(sy=0.92), **arms(1)}), (38, REST)]),
    "Hit": dict(length=28, what="knocked back, ducks into its shell with its eyes shut, peeks out again", poses=[
        (0, REST), (2, {"all": dict(f=-4), "egg": dict(sy=0.95), "head": dict(d=2), **SHUT, **arms(-3)}),
        (5, {"all": dict(f=-7, d=-1), "egg": dict(sy=0.92), "head": dict(d=4), **SHUT, **arms(-3)}),
        (9, {"all": dict(f=-6), "egg": dict(sy=0.94), "head": dict(d=4), **SHUT, **arms(-1)}),
        (13, {"all": dict(f=-5), "head": dict(d=3), **SHUT}),
        (17, {"all": dict(f=-3), "head": dict(d=1), **SHUT}),
        (21, {"all": dict(f=-1)}), (24, REST)]),
    "Faint": dict(length=58, what="wobbles, rolls over onto its back and lies still", poses=[
        (0, REST), (5, {"egg": dict(f=-1), **SHUT, **arms(1)}),
        (10, {"egg": dict(f=1, sy=0.97), **SHUT, **arms(1)}),
        (15, {"egg": dict(f=-2, sy=0.95), "head": dict(d=1), **SHUT, **arms(2)}),
        (20, {"all": dict(turn=-30, f=-1), **SHUT, **arms(-2)}),
        (23, {"all": dict(turn=-60, f=-3), **SHUT, **arms(-2)}),
        (26, down(-5, 0, -1)), (30, down(-7, -2, 0)), (34, down(-7)), (38, down(-6))]),
}
