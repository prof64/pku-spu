# Shuckle: a soft yellow body in a hard, dull shell (red, with cream rims round its holes and cream spots).
SOURCE = "sources/black2-white2/0213-shuckle.spu"
# Palette: 1 black; 3 4 5 6 the yellow body, dark to light; 7 8 9 and 15 the shell's cream (olive contour,
# two beiges, white); 11 12 13 the shell's red. 0, 2, 10 and 14 are used by nothing.
BODY = [3, 4, 5, 6]
RED = [11, 12, 13]
CREAM = [7, 8, 9, 15]
MATERIALS = [
    # black, and the brown (3) that ends each closed-eye line
    dict(name="outline", shades=[1, 3], finish=0.1, body=0),
    # head, neck and the four limbs: the art paints them flat yellow with soft shading and no highlight.
    # Plain bare skin, as Omanyte's soft body. Base is the yellow (5) most of both views is painted in.
    dict(name="hide", shades=BODY, base=2, finish=0.25, body=0.08),
    # the shell: "its hard shell" (Ruby). The art paints the red dome with soft shading only: dull.
    # Cloyster's and Omanyte's row.
    dict(name="hard shell", shades=RED, base=1, finish=0.2, body=0),
    # the raised cream rims round the holes: the same shell. The olive is their own contour.
    dict(name="hard shell, rims", shades=CREAM, base=1, finish=0.2, body=0),
    # the cream spots painted flat on the red (front view): pigment on the same shell, so their own row. Base is
    # the white the lit one is painted in; the one on the shadowed right side is painted in the beige.
    dict(name="hard shell, spots", shades=[8, 9, 15], base=2, finish=0.2, body=0),
    dict(name="eye (line art)", shades=[1], finish=0.9, body=0),
]
def to(name, colors): return {c: name for c in colors}
COLORS = {1: "outline", **to("hide", BODY), **to("hard shell", RED), **to("hard shell, rims", CREAM)}
EYE = {1: "eye (line art)"}
RULES = [
    dict(view="front", drawings=["body"], rect=[5, 8, 4, 4], colors={15: "hard shell, spots"}),
    dict(view="front", drawings=["body"], rect=[21, 12, 3, 3], colors={8: "hard shell, spots"}),
    # the eyes are two black slits each view shows (one from behind)
    dict(view="front", drawings=["head1"], rect=[5, 6, 1, 2], colors=EYE),
    dict(view="front", drawings=["head1"], rect=[9, 6, 1, 2], colors=EYE),
    dict(view="front", drawings=["head1-eyes-open"], rect=[1, 4, 1, 2], colors=EYE),
    dict(view="front", drawings=["head1-eyes-open"], rect=[5, 4, 1, 2], colors=EYE),
    dict(view="back", drawings=["head"], rect=[15, 5, 1, 2], colors=EYE),
    dict(view="back", drawings=["head-eyes-open"], rect=[4, 3, 1, 2], colors=EYE),
    # closed eyes: a black line that ends in brown; a line, not a dent in the face
    dict(view="front", drawings=["head1-eyes-closed"], rect=[0, 5, 8, 1], colors={3: "outline"}),
    dict(view="back", drawings=["head-eyes-closed"], rect=[3, 4, 2, 1], colors={3: "outline"}),
]
