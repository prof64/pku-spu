# Blissey: Chansey's evolution, so Chansey's rows and dials. Ruby/Sapphire: "BLISSEY senses sadness with its
# fluffy coat of fur." The painted art shades the pink coat and the white ruff flat and soft (one faint paler
# patch on the top curl), and the egg a flat cream: everything matte.
# Colors: f black; a 9 the coat's dark contours (9 is also what the feet are painted in); 8 7 6 the pinks,
# dark to light; 4 3 the white parts' gray contour and tuft lines, 2 1 the whites; d the mouth.
SOURCE = "sources/black2-white2/0242-blissey.spu"
SHORT = dict(finish=-0.2, body=0.05)
MATERIALS = [
    # black line. The pale coat's contour (9, a) and the white parts' gray contour (4, 3) are drawn line too,
    # as on Chansey: with the contour as its darkest shade a pale coat speckles dark in the field and the cave
    dict(name="outline", shades=[15, 10, 9, 4, 3], finish=0.1, body=0),
    # the pink coat (body, the curls of hair, hands, the pouch): the front is painted in 7, the back in 8;
    # 8 is most of it (as Chansey's 13). A row of its own for the back view, with 7 as the front's base, was
    # tried: the front's shaded side (the curls, the far arm, the pouch) went to dark mauve patches in the field
    dict(name="short fur", shades=[8, 7, 6], base=0, **SHORT),
    # the white ruff round the lower body, and the feather-like tufts at the shoulders and hips. Its few gray
    # pixels (3) soften the dark contour and draw the lines between tufts, so they are line: as the white's
    # darkest shade they made gray blotches in the field and speckled the whole ruff in the cave
    dict(name="short fur, white", shades=[2, 1], base=0, **SHORT),
    # the feet, painted in the shadow under the body
    dict(name="short fur, feet", shades=[10, 9, 8], base=1, **SHORT),
    # the egg: white with a soft shade, painted dull, no highlight (Hard shell, as Chansey's)
    dict(name="hard shell, egg", shades=[2, 1], base=1, finish=0.2, body=0),
    dict(name="mouth", shades=[13], base=0, finish=0.8, body=0),
    dict(name="eye (line art)", shades=[15, 10, 1], finish=0.9, body=0),
]
def to(name, colors): return {c: name for c in colors}
WHITE, FEET, EGG, EYE = "short fur, white", "short fur, feet", "hard shell, egg", "eye (line art)"
COLORS = {**to("outline", [15, 10, 9, 4, 3]), **to("short fur", [8, 7, 6]), **to(WHITE, [2, 1]), 13: "mouth"}
RULES = [
    dict(drawings=["*-foot01"], colors=to(FEET, [10, 9, 8])),
    # the eyes: a white catchlight over a black and dark red bead, drawn on the head and again on the eye drawing
    dict(view="front", drawings=["head01"], rect=[17, 10, 5, 4], colors=to(EYE, [15, 10, 1])),
    dict(drawings=["head01-eyes-open"], colors=to(EYE, [15, 10, 1])),
]
# the egg in its pouch (front view): its white and its soft shade
FLOODS = [dict(view="front", drawing="head01", seeds=[[15, 31]], through=[1, 2], colors=to(EGG, [1, 2]))]
# the pale patch on the forehead and the top curls is broad soft light, not a glint (as Chansey's)
KEEP_TOP = ["short fur"]
