SOURCE = "sources/black2-white2/0232-donphan.spu"
# Donphan: a pale gray elephant in dark armor. A band of dark, toughened hide in separate blocks runs from the
# trunk tip over the head and down the back like a tire, and a band of the same rings each leg; the big flat
# ears are the same dark gray outside and dark red inside; two white tusks, white toenails. The painted art
# shades every surface flat and soft (a paler top face on each block, no highlight); only the tusks are bright.
# Colors: 15 black; 5 the body's dark contour, 12, 11, 4, 10 its grays (10 the lit flank); 9-6 the dark grays
# of armor and ears; 14, 13 the ear's red; 3, 2, 1 tusks, nails and the white of the eye.
H = dict(finish=0.25, body=0.08)
PLATE = dict(finish=0.2, body=0.03)
BODY, DARK = [5, 12, 11, 4, 10], [9, 8, 7, 6]
MATERIALS = [
    # black: the silhouette, the lines between one armor block and the next, the gaps under the ears. Also the
    # female's tusk underline from behind, drawn in the darkest armor gray
    dict(name="outline", shades=[15, 9], finish=0.1, body=0),
    # the pale gray body, face and legs: plain bare skin, painted flat; the dark gray contour is its darkest
    # shade. The front paints the flank near-white (10) and everything under the armor mid gray (11): base is
    # the shade between (with 11 the flank went dull gray in the field, with 10 the rump and belly went charcoal)
    dict(name="hide", shades=BODY, base=3, **H),
    # the back is painted nearly all mid gray with one pale patch: its own base
    dict(name="hide, seen from behind", shades=BODY, base=2, **H),
    # the armor band (trunk, head, back) and the bands round the legs: hide toughened into hard separate blocks,
    # dry and matte with a paler face on each (the same kind and dials as Rhyhorn's and Sandshrew's)
    dict(name="plated hide", shades=DARK, base=1, **PLATE),
    # the outside of the ears: flat flaps of the same dark skin, not blocks
    dict(name="hide, ears", shades=DARK, base=1, **H),
    # the dark red underside of the ears, with an orange lit patch
    dict(name="hide, ear insides", shades=[14, 13], base=0, **H),
    # white toenails
    dict(name="claws and teeth", shades=[12, 3, 2, 1], base=2, finish=0.7, body=0.05),
    # the tusks: light gray with a white streak; the gray line along the top is their darkest shade
    dict(name="claws and teeth, tusks", shades=[12, 3, 2, 1], base=1, finish=0.7, body=0.05),
    # white, its gray shade under the brow, the pupil and the lid line
    dict(name="eye (line art)", shades=[15, 3, 2, 1], finish=0.9, body=0),
]
def to(name, colors): return {c: name for c in colors}
COLORS = {15: "outline", **to("hide", BODY), **to("plated hide", DARK), **to("hide, ear insides", [14, 13]),
          **to("claws and teeth", [3, 2, 1])}
TUSK = to("claws and teeth, tusks", [12, 3, 2, 1])
RULES = [
    dict(view="back", colors=to("hide, seen from behind", BODY)),
    # the four ear drawings (two pieces per ear)
    dict(drawings=["*-ear0*"], colors=to("hide, ears", DARK)),
    # tusks, with the gray line around them (the dark gray under them stays the body's contour)
    dict(drawings=["fang01*"], colors=TUSK),
    # ...except the cheek's own contour beside the far tusk
    dict(view="front", drawings=["fang01*"], rect=[38, 2, 4, 10], colors={12: "hide"}),
    dict(view="back", drawings=["fang01-female"], colors={9: "outline"}),
    # the eye (shut, its line is outline and the lid is hide)
    dict(drawings=["body01-eyes-open"], colors=to("eye (line art)", [15, 3, 2, 1])),
]
# the palest gray is the whole lit flank from the front and a broad soft patch from behind: a shade, not a glint
KEEP_TOP = ["hide", "hide, seen from behind"]
