# Misdreavus: one soft dark ghost body (head, flowing hair, ragged skirt), pink hair tips of the same
# stuff, and the string of red orbs at its neck: polished beads, the one unusual surface.
SOURCE = "sources/black2-white2/0200-misdreavus.spu"
BODY = [2, 3, 4, 5]
TIPS = [9, 10, 11]
GHOST = dict(finish=-0.1, body=0)
MATERIALS = [
    dict(name="outline", shades=[1], finish=0.1, body=0),
    # head, hair and skirt: Haunter's and Gengar's row. The art paints broad cloudy lighter patches, no
    # highlight. The navy (2) is the front's contour and the fill of the whole back view, and the shade most
    # of both views together is painted in: the base. With the front's slate (3) as base the back sank to
    # black patches in a field
    dict(name="ghost body", shades=BODY, base=0, **GHOST),
    # the pink ends of the hair: color in the same body, its maroon contour (9) its darkest shade
    dict(name="ghost body, hair tips", shades=TIPS, base=1, **GHOST),
    # the red orbs: the art paints each as a glossy bead with a hard white glint
    dict(name="gem, red", shades=[12, 13, 14, 15], base=1, finish=1, body=0.6),
    # the same orbs from behind, where the sprite paints them in the hair tips' maroon and pinks (9, 10, 11)
    # around the bead red (13): their own row, so those colors go dark with the orb and never reach the front
    dict(name="gem, red, from behind", shades=[9, 13, 10, 11], base=1, finish=1, body=0.6),
    # the smile and the lines of the shut eyes: tinted, never a crease
    dict(name="seams and wrinkles", shades=[], finish=0, body=0),
    # yellow whites and their gold shade, red iris, white catchlight, black pupil
    dict(name="eye (line art)", shades=[1, 8, 7, 13, 14, 15], finish=0.9, body=0),
]
INNER = "seams and wrinkles"
def to(name, colors): return {c: name for c in colors}
COLORS = {1: "outline", **to("ghost body", BODY), **to("ghost body, hair tips", TIPS),
          **to("gem, red", [12, 13, 14, 15])}
EYE = to("eye (line art)", [7, 8, 13, 14, 15])
RULES = [
    dict(drawings=["face", "face-eyes-*"], colors=EYE),
    # the pupil of the nearer eye
    dict(view="front", drawings=["face"], rect=[16, 14, 2, 2], colors={1: "eye (line art)"}),
    dict(view="front", drawings=["face-eyes-open"], rect=[13, 3, 2, 2], colors={1: "eye (line art)"}),
    # the smile, and the shut eyes' strokes: lines on the face
    dict(drawings=["face", "face-eyes-closed"], interior={1: (BODY, INNER)}),
    dict(view="back", drawings=["neck"], colors=to("gem, red, from behind", [9, 10, 11, 13])),
]
