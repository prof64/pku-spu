# Quilava: a short coat, dark blue above and cream below, fire on the head and the rump, red inside the ears.
# "This Pokémon is fully covered by nonflammable fur" (Silver). The painted art shades the coat flat and soft.
SOURCE = "sources/black2-white2/0156-quilava.spu"
SF = dict(finish=-0.2, body=0.05)
MATERIALS = [
    dict(name="outline", shades=[15], finish=0.1, body=0),
    # the blue back, head top and ears: its navy contour is its darkest shade. Half of it is painted in each blue
    dict(name="short fur", shades=[5, 4, 3], base=1, **SF),
    # face, belly and legs: the same coat in cream, its brown contour its darkest shade. The belly and forelegs
    # are painted in 7, the hindquarters and hind legs a step darker
    dict(name="short fur, cream", shades=[9, 8, 7, 6], base=2, **SF),
    # inside the ears: one flat red, edged in navy where the hollow meets the rim (front view). With the red
    # alone the hollow stayed bright red on a head gone dark
    dict(name="short fur, ear insides", shades=[5, 13], base=1, **SF),
    dict(name="flame", shades=[13, 12, 11, 10], base=1, finish=0, body=0),
    # black rim, white, red iris with its orange lower part, gray corner, brown under-lid
    dict(name="eye (line art)", shades=[15, 14, 1, 13, 12, 9], finish=0.9, body=0),
]
def to(name, colors): return {c: name for c in colors}
COLORS = {15: "outline", **to("short fur", [5, 4, 3]), **to("short fur, cream", [9, 8, 7, 6]),
          **to("flame", [13, 12, 11, 10])}
EYE = to("eye (line art)", [15, 14, 1, 13, 12, 9])
RULES = [
    dict(drawings=["ear01", "r-ear01"], colors={13: "short fur, ear insides"}),
    dict(view="front", drawings=["ear01"], rect=[6, 7, 3, 4], colors={5: "short fur, ear insides"}),
    # the eye, on the head and on the strip that lies over it; shut, it is black line on the blue
    dict(view="front", drawings=["head01"], rect=[11, 11, 4, 6], colors=EYE),
    dict(view="front", drawings=["head01-eyes-open"], rect=[3, 1, 4, 6], colors=EYE),
    dict(view="back", drawings=["head01"], rect=[17, 9, 4, 5], colors=EYE),
    dict(view="back", drawings=["head01-eyes-open"], rect=[2, 1, 4, 5], colors=EYE),
]
# Each fire has two drawings of the same size that swap every 3 ticks: one has the yellow core, the other
# does not, so the glow by color already follows the drawn flicker
GLOW = [
    dict(material="flame", colors=[10], glow=245, intent="the fire's yellow core is the brightest"),
    dict(material="flame", colors=[11], glow=220, intent="the fire's orange middle"),
    dict(material="flame", colors=[12], glow=195, intent="the fire's orange-red body"),
    dict(material="flame", colors=[13], glow=180, intent="the fire's red tongues are the dimmest"),
]
