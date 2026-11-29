SOURCE = "sources/black2-white2/0172-pichu.spu"
MATERIALS = [
    # the line: black from behind, the dark navy from the front (the same navy fills the black fur), the gray
    # that softens it on the lit side; the mouth line, lip and nose are drawn in the coat's browns
    dict(name="outline", shades=[1, 15, 13, 7, 6], finish=0.1, body=0),
    # the pale yellow coat (head, body, arms, feet, inside the ears): its brown contour colors are its darkest
    # shades. The front is painted in 4, the back in 5
    dict(name="short fur", shades=[8, 7, 6, 5, 4, 3], base=4, finish=-0.2, body=0.05),
    # the black fur: ear rims and backs, the jagged collar, the tail. Navy, with a dark gray where light falls
    dict(name="short fur, ear tips, collar and tail", shades=[15, 13], base=1, finish=-0.2, body=0.05),
    dict(name="short fur, cheeks", shades=[9, 10], base=1, finish=-0.2, body=0.05),
    dict(name="mouth", shades=[12, 11], base=0, finish=0.8, body=0),
    dict(name="eye (line art)", shades=[1, 15, 7, 14, 2], finish=0.9, body=0),
]
def to(name, colors): return {c: name for c in colors}
BLACK = to("short fur, ear tips, collar and tail", [15, 13])
EYE = to("eye (line art)", [1, 15, 7, 14, 2])
LINE = to("outline", [7, 6])
COLORS = {1: "outline", 15: "outline", 13: "outline", **to("short fur", [8, 7, 6, 5, 4, 3]),
          **to("short fur, cheeks", [9, 10]), **to("mouth", [12, 11]), **to("eye (line art)", [14, 2])}
RULES = [
    # the ears, front and back: navy rim and fill, gray light
    dict(drawings=["ear-*", "mimi-*"], colors=BLACK),
    # the collar, under the chin and across the back of the neck
    dict(view="front", drawings=["body-a"], rect=[4, 3, 9, 5], colors=BLACK),
    dict(view="back", drawings=["body"], rect=[5, 4, 9, 4], colors=BLACK),
    # the tail: its black is drawn line (two pixels wide), the navy and gray on it are the fur
    dict(drawings=["tail-a", "o"], colors=BLACK),
    # the mouth: its corners and the lip under it are drawn line; the nose
    dict(view="front", drawings=["head-a"], rect=[7, 15, 4, 3], colors=LINE),
    dict(view="front", drawings=["head-a"], rect=[7, 13, 1, 1], colors=LINE),
    dict(drawings=["head-a-eyes-*"], rect=[5, 4, 1, 1], colors=LINE),
    # the eyes (pupil, brown iris, gray reflection, catchlight) and the shut lids
    dict(drawings=["head-a-eyes-*"], rect=[2, 1, 3, 4], colors=EYE),
    dict(drawings=["head-a-eyes-*"], rect=[10, 3, 4, 3], colors=EYE),
]
# the pale patch on the forehead is few pixels; left out of the row it stayed pale on a face gone dark
KEEP_TOP = ["short fur"]
