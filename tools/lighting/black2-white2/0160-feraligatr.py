# Feraligatr: a massive crocodile. Blue hide with raised plates on the arms, thighs and tail; a yellow lower
# jaw; a yellow V on the belly with a seam down its middle; three red crests (head, back, tail); white claws
# and fangs. The Pokédex speaks of its jaws, weight and hind legs, never of a surface; the painted art shades
# the blue flat with broad soft lighter areas and no highlight, and the yellow and the red flat.
# Palette: 0 a green (unused); 1 white, 2 gray (claws, fangs, eye); 3 4 5 6 the blues (6 the navy contour and
# the lines between plates, 3 the pale tops of plates); 7 8 9 a the reds (a the crests' dark contour);
# b c d pale yellow, yellow and its olive contour (b d also the iris and pupil); e black; f a red (unused).
SOURCE = "sources/black2-white2/0160-feraligatr.spu"
BLUE, RED, YELLOW = [6, 5, 4], [10, 9, 8], [13, 12, 11]
HIDE = dict(finish=0.4, body=0.06)        # Blastoise's row: the line's skin, heavier and less wet
MATERIALS = [
    dict(name="outline", shades=[14], finish=0.1, body=0),
    dict(name="thick hide", shades=BLUE, base=1, **HIDE),
    # the palest blue (3, under 4%): the tops of the arm and thigh plates, the snout tip, a patch on the flank;
    # the same hide at its most lit. In their own row so they go dark with the body; as painted glints the
    # arm plates stayed pale with the sun behind
    dict(name="thick hide, lit patches", shades=BLUE + [3], base=1, **HIDE),
    # the yellow V on the belly and the lower jaw: pigment in the same hide; the olive contour is its darkest shade
    dict(name="thick hide, belly", shades=YELLOW, base=2, **HIDE),
    dict(name="thick hide, jaw", shades=YELLOW, base=1, **HIDE),
    # the crests on the head, back and tail
    dict(name="spines", shades=RED, base=1, finish=0.4, body=0),
    # the pale red streak up each point of the crests: the same spines at their most lit, in their own row so
    # they go dark with the rest (as painted glints they stayed pale with the sun behind)
    dict(name="spines, lit edges", shades=RED + [7], base=1, finish=0.4, body=0),
    dict(name="claws and teeth", shades=[2, 1], base=1, finish=0.7, body=0.05),
    dict(name="eye (line art)", shades=[13, 11, 5, 2, 1], finish=0.9, body=0),
]
def to(name, colors): return {c: name for c in colors}
def dots(view, drawings, points, colors):
    return [dict(view=view, drawings=drawings, rect=[x, y, 1, 1], colors=colors) for x, y in points]
COLORS = {14: "outline", **to("thick hide", BLUE), 3: "thick hide, lit patches", **to("thick hide, belly", YELLOW), **to("spines", RED), 7: "spines, lit edges",
          **to("claws and teeth", [2, 1])}
EYE = to("eye (line art)", [1, 2, 11, 13])
RULES = [
    dict(drawings=["head-a", "atama-a"], colors=to("thick hide, jaw", YELLOW)),
    # the eye: white, gray, yellow iris, olive pupil, and the white's blue shade (two pixels); drawn on the
    # head and again on the eyes drawing. The white pixel under it is a fang.
    dict(view="front", drawings=["head-a"], rect=[21, 10, 5, 4], colors=EYE),
    *dots("front", ["head-a"], [(24, 10), (24, 13)], {5: "eye (line art)"}),
    dict(view="front", drawings=["head-a-eyes-open"], rect=[6, 7, 5, 4], colors=EYE),
    *dots("front", ["head-a-eyes-open"], [(9, 7), (9, 10)], {5: "eye (line art)"}),
    dict(view="back", drawings=["atama-a-eyes-open"], rect=[8, 6, 3, 5], colors=EYE),
]
