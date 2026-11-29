# Umbreon: a sleek black coat ("With its black fur, it blends into the darkness", Moon) with yellow rings on
# the forehead, ears, legs and tail. The painted art shades the coat flat and soft with no highlight: Short
# fur (as on Eevee and Jolteon). The rings are pigment in the same coat, and they give off a faint light
# (Black 2/White 2: "When exposed to the moon's aura, the rings on its body glow faintly"; Silver: "When
# darkness falls, the rings on the body begin to glow"): enough to show in a cave, not to light it.
SOURCE = "sources/black2-white2/0197-umbreon.spu"
SHORT = dict(finish=-0.2, body=0.05)
COAT, RING = [4, 3, 2], [9, 8, 7]
MATERIALS = [
    # black: the line, the nose, the lid of the shut eye
    dict(name="outline", shades=[1], finish=0.1, body=0),
    # the coat: blue-grays; nearly all of both views is painted in 3, the far legs and the underside in 4
    dict(name="short fur", shades=COAT, base=1, **SHORT),
    # the rings: their olive edge at the silhouette is their darkest shade
    dict(name="short fur, rings", shades=RING, base=1, **SHORT),
    # red iris, dark red, the cream catchlight, the black pupil
    dict(name="eye (line art)", shades=[1, 13, 12, 10], finish=0.9, body=0),
]
# the lightest gray is the top of the head, ears and back: a shade, not a glint; the rings' bright yellow too
KEEP_TOP = ["short fur", "short fur, rings"]
def to(name, colors): return {c: name for c in colors}
RINGS, EYE = "short fur, rings", "eye (line art)"
COLORS = {1: "outline", **to("short fur", COAT), **to(RINGS, RING), **to(EYE, [13, 12, 10])}
RULES = [
    # the near eye's pupil and lid, on the strip that lies over the head
    dict(view="front", drawings=["head-eyes-open"], rect=[7, 3, 5, 3], colors={1: EYE}),
]
GLOW = [
    dict(material=RINGS, colors=[8, 7], glow=12, intent="the rings on its body glow faintly"),
    dict(material=RINGS, colors=[9], glow=4, intent="the rings' dark edge glows less"),
]
