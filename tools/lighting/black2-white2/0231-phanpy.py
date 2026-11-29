SOURCE = "sources/black2-white2/0231-phanpy.spu"
# Phanpy: a small blue elephant. Smooth bare blue skin all over (head, trunk, ears, body, legs, tail), a red
# patch across the top of the trunk and on each ear, white toenails. The painted art shades the blue and the
# red flat and soft (one broad pale patch on the crown, no hard highlight); only the nails and the eye are
# bright. Colors: 7 black; 6-2 the blues (6 the dark contour, 2 the pale face and crown); 11-9 the reds;
# 15, 14, 1 the nails' grays and white (1 also the eye's catchlight).
H = dict(finish=0.25, body=0.08)
MATERIALS = [
    dict(name="outline", shades=[7], finish=0.1, body=0),
    # plain bare skin; the dark blue contour is its darkest shade. The front paints the head, ears and lit legs
    # pale (2) and the body mid blue (4): base is the shade between (with 4 the pale face went mid blue in the field)
    dict(name="hide", shades=[6, 5, 4, 3, 2], base=3, **H),
    # the back is painted nearly all mid blue (4), pale only along the crown and ear edge: its own base
    # (with the front's it washed pale under a lamp and the far legs went navy)
    dict(name="hide, seen from behind", shades=[6, 5, 4, 3, 2], base=2, **H),
    # the red patches on the trunk and ears: pigment in the same skin
    dict(name="hide, red patches", shades=[11, 10, 9], base=2, **H),
    # toenails: white, with gray in shade
    dict(name="claws and teeth", shades=[15, 14, 1], base=2, finish=0.7, body=0.05),
    # pupil and catchlight
    dict(name="eye (line art)", shades=[7, 1], finish=0.9, body=0),
]
def to(name, colors): return {c: name for c in colors}
COLORS = {7: "outline", **to("hide", [6, 5, 4, 3, 2]), **to("hide, red patches", [11, 10, 9]),
          **to("claws and teeth", [15, 14, 1])}
RULES = [
    dict(view="back", colors=to("hide, seen from behind", [6, 5, 4, 3, 2])),
    # the eye: the only black and white in the head drawings (the shut eye's black line stays line)
    dict(drawings=["head-a", "head-a-eyes-open", "atama", "atama-eyes-open"], colors=to("eye (line art)", [7, 1])),
]
# the pale blue is the whole face and crown from the front, and a broad soft band along the crown and ear
# from behind: a shade, not a glint
KEEP_TOP = ["hide", "hide, seen from behind"]
