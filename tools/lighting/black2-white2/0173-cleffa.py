SOURCE = "sources/black2-white2/0173-cleffa.spu"
MATERIALS = [
    # black line; the shut eyes' lash line and the darkest stroke where the forehead curl wraps over itself
    dict(name="outline", shades=[15, 6], finish=0.1, body=0),
    # the pink coat everywhere (body, forehead curl, tail, hands, feet): painted flat and soft in the official
    # art, smooth-edged with no tufts, as Clefairy's. Its dark contour is its darkest shade; front and back
    # together are mostly painted in 3 (the face alone is the lighter 2). The mouth line and the red strokes
    # inside the curl and the tail are drawn in the coat's own pinks and stay in this row, as on Clefairy:
    # as drawn line they stayed bright red on a body gone dark against the light
    dict(name="short fur", shades=[6, 5, 4, 3, 2], base=3, finish=-0.2, body=0.05),
    # the ears, brown all over (Clefairy's are brown at the tip only)
    dict(name="short fur, ears", shades=[10, 9, 8, 7], base=1, finish=-0.2, body=0.05),
    # the two blush marks under the eyes
    dict(name="short fur, cheeks", shades=[4, 3], base=0, finish=-0.2, body=0.05),
    dict(name="eye (line art)", shades=[15, 1], finish=0.9, body=0),
]
def to(name, colors): return {c: name for c in colors}
COLORS = {15: "outline", **to("short fur", [6, 5, 4, 3, 2]), **to("short fur, ears", [10, 9, 8, 7]),
          1: "eye (line art)"}
CHEEK = to("short fur, cheeks", [4, 3])
RULES = [
    # the eyes: catchlight and pupil, one pixel wide; shut, a lash line
    dict(drawings=["head-eyes-open"], rect=[6, 3, 1, 3], colors={15: "eye (line art)"}),
    dict(drawings=["head-eyes-open"], rect=[11, 3, 1, 3], colors={15: "eye (line art)"}),
    dict(drawings=["head-eyes-closed"], rect=[5, 5, 8, 1], colors={6: "outline"}),
    # the blush marks
    dict(drawings=["head-eyes-*"], rect=[3, 5, 2, 1], colors=CHEEK),
    dict(drawings=["head-eyes-*"], rect=[13, 5, 2, 1], colors=CHEEK),
    # the curl wraps over itself: the dark stroke inside it is a crease
    dict(view="front", drawings=["parts01"], interior={6: ([2, 3, 4, 5, 15], "outline")}),
]
