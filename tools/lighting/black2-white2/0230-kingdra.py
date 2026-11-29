# Kingdra: Seadra grown into a sea dragon. Smooth blue skin from snout to curled tail, branching antlers of the
# same skin, a yellow belly of plates, one big white fin on its back held on blue rods, a small gray-white fin at
# each cheek, red eyes. Shield: "Scales shed by this Pokemon have such a splendorous gleam to them that they've
# been given to royalty as gifts." The painted art shades it softly, one broad paler patch on the body.
SOURCE = "sources/black2-white2/0230-kingdra.spu"
# Palette: 1 white (fins, eye); 2 3 4 5 the blue and 6 its navy contour, the rings round the body and the lines of
# the face; a b c the belly's yellow, orange and brown; d e the cheek fins' grays; 8 the eye's red; f black.
BLUE, YELLOW = [6, 5, 4, 3, 2], [12, 11, 10]
SKIN, BELLY, FIN, CHEEK = "glossy scales", "fish skin, belly", "fin", "fin, cheek"
INNER, EYE = "seams and wrinkles", "eye (line art)"
MATERIALS = [
    dict(name="outline", shades=[15], finish=0.1, body=0),
    # head, antlers, body, tail and the rods of the back fin. Seadra's fish skin with the soft sheen the Shield
    # entry gives Kingdra's scales (set as Pidgeot's glossy feathers were, from an entry: 0.3). The front is
    # painted in the pale blue (3), the back in the mid blue (5): base is the shade between, as on Seadra
    dict(name=SKIN, shades=BLUE, base=2, finish=0.3, body=0.08),
    # the yellow belly plates: the same skin in another color, matte as Seadra's; the brown lines part the plates
    dict(name=BELLY, shades=YELLOW, base=2, finish=0.15, body=0.08),
    # the sheet of the back fin: thin white skin, flat and soft in the art. Its blue edge (5) is its darkest shade
    dict(name=FIN, shades=[5, 4, 3, 2, 1], base=3, finish=0.3, body=0.15),
    # the small fin behind each cheek, painted in neutral grays
    dict(name=CHEEK, shades=[14, 13, 1], base=1, finish=0.3, body=0.15),
    dict(name=INNER, shades=[], finish=0, body=0),   # closed eyelids: lines on the head, not creases
    dict(name=EYE, shades=[15, 6, 8, 1], finish=0.9, body=0),
]
def to(name, colors): return {c: name for c in colors}
def dots(view, drawing, points, colors):
    return [dict(view=view, drawings=[drawing], rect=[x, y, 1, 1], colors=colors) for x, y in points]
COLORS = {15: "outline", **to(SKIN, BLUE), **to(BELLY, YELLOW), **to(CHEEK, [14, 13])}
RULES = [
    dict(drawings=["fin", "fin-l", "fin-r"], colors={1: CHEEK}),
    dict(drawings=["wing"], colors={1: FIN}),
    # the eye is only on the eyes drawings: white, red iris, the heavy black lid, and the navy at its corners
    dict(view="front", drawings=["head-eyes-open"], rect=[5, 6, 6, 4], colors={1: EYE, 8: EYE, 15: EYE}),
    *dots("front", "head-eyes-open", [(9, 6), (5, 8)], {6: EYE}),
    dict(view="back", drawings=["head-eyes-open"], rect=[10, 7, 3, 3], colors={1: EYE, 8: EYE, 15: EYE}),
    dict(view="front", drawings=["head-eyes-closed"], rect=[5, 6, 6, 5], colors={15: INNER}),
    dict(view="back", drawings=["head-eyes-closed"], rect=[10, 7, 3, 4], colors={15: INNER}),
]
# the sheet of the back fin, cut from the rods that hold it (they share the blues)
FLOODS = [
    dict(view="front", drawing="wing", seeds=[[16, 17]], through=[1, 2, 3, 4, 5], colors=to(FIN, [1, 2, 3, 4, 5])),
    dict(view="back", drawing="wing", seeds=[[16, 18]], through=[1, 2, 3, 4, 5], colors=to(FIN, [1, 2, 3, 4, 5])),
]
# the palest blue is the broad lit patch on the crest and the antler tips: a real shade
KEEP_TOP = [SKIN]
