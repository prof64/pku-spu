SOURCE = "sources/black2-white2/0174-igglybuff.spu"
MATERIALS = [
    # black line: the outline, the mouth's top line, the shut eyes' lash line, the creases between the tuft's lobes
    dict(name="outline", shades=[15], finish=0.1, body=0),
    # the pink coat (body, tuft, arms, feet), as Jigglypuff's: the front is painted in 3, the back in 5.
    # Its dark red contour, and the ring around each eye, is its darkest shade
    dict(name="short fur", shades=[7, 6, 5, 3, 2], base=3, finish=-0.2, body=0.05),
    # the spiral drawn on the forehead: a marking, in the coat's dark reds
    dict(name="short fur, forehead swirl", shades=[7, 6, 5], base=0, finish=-0.2, body=0.05),
    dict(name="mouth", shades=[12, 11], base=1, finish=0.8, body=0),
    dict(name="eye (line art)", shades=[15, 9, 1], finish=0.9, body=0),
]
def to(name, colors): return {c: name for c in colors}
COLORS = {15: "outline", **to("short fur", [7, 6, 5, 3, 2]), **to("mouth", [12, 11]),
          **to("eye (line art)", [9, 1])}
PUPIL = {15: "eye (line art)"}
SWIRL = to("short fur, forehead swirl", [7, 6, 5])
RULES = [
    # the pupils (the red iris and the catchlight are the eye's by color)
    dict(view="front", drawings=["head-b"], rect=[6, 12, 2, 3], colors=PUPIL),
    dict(view="front", drawings=["head-b"], rect=[15, 12, 3, 3], colors=PUPIL),
    dict(view="front", drawings=["body"], rect=[8, 17, 2, 3], colors=PUPIL),
    dict(view="front", drawings=["body"], rect=[17, 17, 3, 3], colors=PUPIL),
    dict(drawings=["*-eyes-open"], rect=[2, 2, 2, 3], colors=PUPIL),
    dict(drawings=["*-eyes-open"], rect=[11, 2, 3, 3], colors=PUPIL),
    # the forehead swirl
    dict(view="front", drawings=["head-b"], rect=[9, 7, 5, 4], colors=SWIRL),
    dict(view="front", drawings=["body"], rect=[11, 12, 5, 4], colors=SWIRL),
]
# the pale patch on the forehead and tuft is few pixels; left out of the row it turned gray under the lamp
# and stayed pale in the cave
KEEP_TOP = ["short fur"]
