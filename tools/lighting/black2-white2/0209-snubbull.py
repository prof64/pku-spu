# Snubbull: a bulldog in a short pink coat with black ear tips, a blue frill round the neck and blue spots on
# the loose "skirt" of its coat, tan paws, two white fangs and a black nose. No entry names any surface, and
# the painted art shades every part flat and soft (the only highlights are on the nose, the eyes and the
# fangs): the whole coat is matte Short fur, each marking its own row. Nothing glows.
SOURCE = "sources/black2-white2/0209-snubbull.spu"
SF = dict(finish=-0.2, body=0.05)         # Short fur (Pikachu, Growlithe's coat, Aipom)
PINK = [3, 4, 5, 6]
MATERIALS = [
    # black line; the dark gray-teal line round the blue frill and under each fang where it leaves the lip
    dict(name="outline", shades=[7, 9], finish=0.1, body=0),
    # the pink coat: head, ears, body, arms. Its dark pink contour (3) is its darkest shade, and it is the shade
    # of the chest under the head. All of the back view and the front's skirt and ears are painted in 4; the
    # front of the head is painted lighter (5), with a broad pale patch (6) on the forehead
    dict(name="short fur", shades=PINK, base=1, **SF),
    # the black ear tips: dark gray, a lighter gray band where the art lights them
    dict(name="short fur, ear tips", shades=[9, 10], base=0, **SF),
    # the blue frill round the neck. Its contour is drawn in the ear tips' dark gray, far from the blue with no
    # step between: as the frill's darkest shade it turned half the frill gray in daylight, so it is drawn line
    dict(name="short fur, collar", shades=[12, 13], base=0, **SF),
    # the blue spots on the skirt
    dict(name="short fur, spots", shades=[12, 13], base=0, **SF),
    # the tan paws: dark brown contour, lighter toes
    dict(name="short fur, feet", shades=[8, 1, 2], base=1, **SF),
    # the black nose and its one painted glint: light only tints it
    dict(name="nose", shades=[], finish=0.25, body=0.08),
    # the two fangs: white and its light gray
    dict(name="claws and teeth", shades=[14, 15], base=0, finish=0.7, body=0.05),
    # the open mouth of the second mouth drawing
    dict(name="mouth", shades=[1, 2], base=0, finish=0.8, body=0),
    # white and its gray, the gray lid line, the black pupil
    dict(name="eye (line art)", shades=[7, 10, 14, 15], finish=0.9, body=0),
]
# The palest pink is few of the coat's pixels overall but one broad painted patch across the forehead:
# a shade, not a glint (as on Growlithe's face).
KEEP_TOP = ["short fur"]
def to(name, colors): return {c: name for c in colors}
COLORS = {7: "outline", **to("short fur", PINK), **to("short fur, ear tips", [9, 10]),
          **to("short fur, spots", [12, 13]), **to("short fur, feet", [8, 1, 2])}
EYE = to("eye (line art)", [10, 14, 15])
NOSE = to("nose", [7, 10, 15])
RULES = [
    # the frill: its blue, and the gray line round it
    dict(drawings=["neck1"], colors={9: "outline", **to("short fur, collar", [12, 13])}),
    # the front of the head: both eyes (white, gray, the black pupils) and the nose between them
    dict(view="front", drawings=["head1"], colors=EYE),
    dict(view="front", drawings=["head1"], rect=[8, 12, 1, 1], colors={7: "eye (line art)"}),
    dict(view="front", drawings=["head1"], rect=[18, 13, 1, 1], colors={7: "eye (line art)"}),
    dict(view="front", drawings=["head1"], rect=[10, 14, 3, 1], colors=NOSE),
    # the strips that lie over the eyes (closed, the lids are lines in the coat's dark pink)
    dict(drawings=["head1-eyes-*"], colors={**EYE, 7: "eye (line art)"}),
    dict(drawings=["head1-eyes-*"], rect=[6, 6, 3, 1], colors=NOSE),
    # the muzzle: the fangs, the dark gray under them, and the inside of the open mouth
    dict(drawings=["mouth1*"], colors={**to("claws and teeth", [14, 15]), 9: "outline", **to("mouth", [1, 2])}),
]
