SOURCE = "sources/black2-white2/0175-togepi.spu"
# Togepi: a cream body still in its eggshell. Black 2/White 2: "It transforms the kindness and joy of others
# into happiness, which it stores in its shell." The painted art shades the shell with one soft gray wash
# and no highlight (dull, like Exeggcute's and Chansey's eggs), and the body flat and soft.
MATERIALS = [
    # black line. The brown zigzag drawn along the shell's broken edge (9, 10 in the body drawing) is line
    # too: it is where the head sits inside the shell, and white has no step down to brown. So are the few
    # slate pixels (5) on the shell's rim: as the shell's darkest shade they turned its whole shaded side
    # slate in a field
    dict(name="outline", shades=[1, 9, 10, 5], finish=0.1, body=0),
    # the cream body (head with its spikes, arms): painted flat and soft in the official art, smooth-edged
    # with no tufts, no highlight. Its brown contour is its darkest shade; most of both views is painted in 7
    dict(name="short fur", shades=[10, 9, 8, 7, 6], base=3, finish=-0.2, body=0.05),
    # the feet, painted in the shadow under the shell
    dict(name="short fur, feet", shades=[10, 8, 7], base=1, finish=-0.2, body=0.05),
    # the eggshell: white with a soft gray shade, painted dull (Hard shell, as Exeggcute's and Chansey's
    # eggs). Most of both views together is painted in the gray (4), the base, as on Exeggcute's shell
    dict(name="hard shell, egg", shades=[4, 3, 2], base=0, finish=0.2, body=0),
    # the red and blue shapes on the shell: pigment in the same shell
    dict(name="hard shell, red marks", shades=[14, 13], base=0, finish=0.2, body=0),
    dict(name="hard shell, blue marks", shades=[12, 11], base=0, finish=0.2, body=0),
    dict(name="mouth", shades=[15], base=0, finish=0.8, body=0),
    dict(name="eye (line art)", shades=[1, 10, 9, 8, 7, 6], finish=0.9, body=0),
]
def to(name, colors): return {c: name for c in colors}
SHELL, FEET, EYE = "hard shell, egg", "short fur, feet", "eye (line art)"
COLORS = {1: "outline", **to("short fur", [10, 9, 8, 7, 6]), **to(SHELL, [4, 3, 2]), 5: "outline",
          **to("hard shell, red marks", [14, 13]), **to("hard shell, blue marks", [12, 11]), 15: "mouth"}
EYES = to(EYE, [1, 10, 9, 8, 7, 6])
def eye(drawing, *rects): return [dict(view="front", drawings=[drawing], rect=list(r), colors=EYES) for r in rects]
RULES = [
    dict(drawings=["body01"], colors={9: "outline", 10: "outline"}),
    dict(drawings=["*-foot01"], colors=to(FEET, [10, 8, 7])),
    # the eyes: a dark ring (tan, brown, black) around a catchlight painted in the body's cream
    *eye("head01-eyes-open", [3, 3, 3, 2], [3, 5, 2, 1], [9, 4, 3, 2], [10, 6, 2, 1]),
    # shut, each eye is a short curved line
    *eye("head01-eyes-closed", [3, 4, 1, 1], [3, 5, 3, 1], [9, 5, 1, 1], [9, 6, 3, 1]),
]
