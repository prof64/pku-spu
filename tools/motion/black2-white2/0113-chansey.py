SPRITE = "black2-white2/0113-chansey.spu"
# Chansey: a heavy, round egg-carrier. It attacks with a hop and a body slam, is knocked back with its
# hair tufts flying, and faints by tipping over onto its side.
PIVOT = dict(front=(4, 0), back=(0, 0))
GROUPS = {
    # everything above the feet squashes as one, about the floor between the feet
    "upper": dict(front=["mouth", "eye", "hand-r", "hand-l", "egg", "ear-lc", "ear-lb", "ear-la", "head", "body-b",
                         "ear-rc", "ear-rb", "ear-ra", "body-a", "tail"],
                  back=["tail", "head", "ear-ra", "ear-rb", "ear-rc", "body-a", "body-b", "ear-la", "ear-lb", "ear-lc"],
                  pivot=dict(front=(4, -3), back=(0, -3))),
    # the hair tufts, named by the side of the screen they hang on
    "tuft-right": dict(front=["ear-la", "ear-lb", "ear-lc"], back=["ear-ra", "ear-rb", "ear-rc"],
                       pivot=dict(front=(14, -30), back=(11, -31)), parent="upper"),
    "tuft-left": dict(front=["ear-ra", "ear-rb", "ear-rc"], back=["ear-la", "ear-lb", "ear-lc"],
                      pivot=dict(front=(-8, -30), back=(-14, -31)), parent="upper"),
    "tail": dict(front=["tail"], back=["tail"], pivot=dict(front=(13, -9), back=(-3, -8)), parent="upper"),
    "hands": dict(front=["hand-r", "hand-l"], back=[], pivot=dict(front=(1, -21), back=(0, -21)), parent="upper"),
}
SWAPS = {"eyes": dict(front=("eye-overlay", {"open": "eye-eyes-open", "closed": "eye-eyes-closed"})),
         "mouth": dict(front=("mouth", {"open": "mouth", "shut": "mouth-2"}))}

def tufts(lift=0, swing=0, right=None, left=None):
    """Both tufts raised by `lift` degrees, their tips swung `swing` degrees toward the foe (they hang, so that is turn < 0)."""
    return {"tuft-right": dict(rot=-(lift if right is None else right), turn=-swing),
            "tuft-left": dict(rot=(lift if left is None else left), turn=-swing)}
REST = {}
SHUT = {"eyes": "closed", "mouth": "shut"}

def down(lift, under=80, over=-50):
    """On its side: the tuft underneath splayed on the floor past the head, the one on top fallen across the body,
    the tail tucked along the floor."""
    return {"all": dict(turn=-90, d=lift), **SHUT,
            "tuft-right": dict(front=dict(rot=-under), back=dict(rot=-over)),
            "tuft-left": dict(front=dict(rot=over), back=dict(rot=under)),
            "tail": dict(front=dict(rot=-30), back=dict(rot=30))}

MOVES = {
    "Attack": dict(length=50, what="crouches, hops forward and slams down belly first", poses=[
        (0, REST),
        (3, {"upper": dict(sy=0.94, sx=1.02), **tufts(-8), "mouth": "shut"}),
        (6, {"all": dict(f=-2), "upper": dict(sy=0.86, sx=1.05), **tufts(-20), "mouth": "shut"}),
        (13, {"all": dict(f=-3), "upper": dict(sy=0.82, sx=1.07), **tufts(-26), "mouth": "shut"}),
        (16, {"all": dict(f=4, d=-7), "upper": dict(sy=1.08, sx=0.96), **tufts(-34), "hands": dict(y=-2)}),
        (19, {"all": dict(f=9, d=-10), "upper": dict(sy=1.04), **tufts(-10), "hands": dict(y=-3)}),
        (22, {"all": dict(f=12), "upper": dict(sy=0.80, sx=1.10), **tufts(34), "hands": dict(y=-2), "eyes": "closed"}),
        (26, {"all": dict(f=12), "upper": dict(sy=0.87, sx=1.06), **tufts(12), "eyes": "closed"}),
        (31, {"all": dict(f=7, d=-4), "upper": dict(sy=1.03), **tufts(-12)}),
        (36, {"all": dict(f=2, d=-2), **tufts(-6)}),
        (40, {"upper": dict(sy=0.93, sx=1.03), **tufts(10)}),
        (44, REST)]),
    "Hit": dict(length=30, what="knocked back, eyes shut, tufts flying", poses=[
        (0, REST),
        (2, {"all": dict(f=-5), "upper": dict(turn=-6, sx=0.95), **SHUT, **tufts(18, 20), "hands": dict(y=-2)}),
        (5, {"all": dict(f=-8, d=-1), "upper": dict(turn=-9, sx=0.93, sy=1.03), **SHUT, **tufts(30, 30), "hands": dict(y=-3)}),
        (9, {"all": dict(f=-7), "upper": dict(sy=0.94, sx=1.04), **SHUT, **tufts(6, 10)}),
        (13, {"all": dict(f=-7), "upper": dict(sy=0.97), **SHUT, **tufts(-8, -6)}),
        (18, {"all": dict(f=-4), **SHUT, **tufts(-3)}),
        (22, {"all": dict(f=-2), "mouth": "shut"}),
        (26, REST)]),
    "Faint": dict(length=60, what="sways, tips over onto its side and lies still", poses=[
        (0, REST),
        (5, {"upper": dict(turn=4), **SHUT, **tufts(-8, -8)}),
        (11, {"upper": dict(turn=-5), **SHUT, **tufts(-14, 8)}),
        (17, {"upper": dict(turn=4, sy=0.96), **SHUT, **tufts(-20, -8)}),
        (23, {"all": dict(turn=-30, d=-3), **SHUT, **tufts(-10, 20)}),
        (26, {"all": dict(turn=-60, d=-11), **SHUT, **tufts(0, 30)}),
        (29, down(-22, 40, -10)),
        (33, down(-19, 95, -65)),
        (37, down(-20, 70, -40)),
        (41, down(-19))]),
}
