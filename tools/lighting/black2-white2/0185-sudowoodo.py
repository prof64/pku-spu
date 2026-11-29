# Sudowoodo: it looks like a little tree but is stone all over (Gold: "its composition appears to be closer to a
# rock than a plant"; Legends Arceus: "To the touch, its body feels more like rock than tree bark"). Trunk, limbs,
# the forked "branch" on its head and the green balls on its hands are the one dead matte, solid rock (Onix's and
# Geodude's row); the yellow ovals are markings on it. Nothing glows, nothing is glossy: the painted art shades
# every part softly, with no highlight but the eyes'.
SOURCE = "sources/black2-white2/0185-sudowoodo.spu"
ROCK = [5, 4, 3, 2]
MATERIALS = [
    dict(name="outline", shades=[15], finish=0.1, body=0),
    # the brown stone. The front view is painted in the pale tan (2) and the back in the dark brown (4), about
    # as many pixels each. Base is the dark brown: with the brown between them (3) as base the whole back fell
    # to the bottom of its ramp and went near black in daylight, and the front looks the same either way.
    # The gray-brown (5) is its contour on the lit side: its darkest shade
    dict(name="rock", shades=ROCK, base=1, finish=0, body=0),
    # the yellow ovals down the trunk: pigment in the same stone. The back view paints them in the darker yellow only
    dict(name="rock, spots", shades=[12, 11], base=0, finish=0, body=0),
    # the green balls on the hands ("its hands remain green throughout the year", Omega Ruby): the same stone, green.
    # The dark green (10) is their contour on the lit side; the pale green (7) is a few pixels on top of each ball
    # in the front view, kept in the row so it goes dark with the ball
    dict(name="rock, green hands", shades=[10, 9, 8, 7], base=1, finish=0, body=0),
    # the red strip of the smile, with the dark pixel at each corner as its shade
    dict(name="mouth", shades=[5, 6], base=1, finish=0.8, body=0),
    # the thin dark ring the back view draws around each spot: a line on the one stone, tinted, never a crease
    dict(name="seams and wrinkles", shades=[], finish=0, body=0),
    # each eye is two pixels: black, with a gray-brown pixel on top
    dict(name="eye (line art)", shades=[15, 5], finish=0.9, body=0),
]
INNER = "seams and wrinkles"
KEEP_TOP = ["rock, green hands"]
def to(name, colors): return {c: name for c in colors}
COLORS = {15: "outline", **to("rock", ROCK), **to("rock, spots", [12, 11]), **to("rock, green hands", [10, 9, 8, 7]),
          6: "mouth"}
EYE = to("eye (line art)", [15, 5])
HEADS = ["head01", "head01-female"]
OPEN = ["head01-eyes-open", "head01-female-eyes-open"]
RULES = [
    # the eyes, on the head and on the strip that lies over it
    dict(view="front", drawings=HEADS, rect=[11, 19, 1, 2], colors=EYE),
    dict(view="front", drawings=HEADS, rect=[15, 19, 1, 2], colors=EYE),
    dict(view="front", drawings=OPEN, rect=[6, 5, 1, 2], colors=EYE),
    dict(view="front", drawings=OPEN, rect=[10, 5, 1, 2], colors=EYE),
    # the corners of the smile
    dict(view="front", drawings=HEADS, rect=[10, 22, 7, 1], colors={5: "mouth"}),
    # the rings drawn around the spots, seen from behind
    dict(view="back", drawings=["body01", "l-arm01-2"], interior={5: ([4, 3, 2, 12], INNER)}),
]
