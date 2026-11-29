# Typhlosion: a short coat, dark blue down the back and cream in front, a collar of fire, an open mouth with
# two fangs. "This Pokémon is fully covered by nonflammable fur" (Quilava, Silver); "It rubs its blazing fur
# together to cause huge explosions" (Silver). The painted art shades the coat flat and soft.
SOURCE = "sources/black2-white2/0157-typhlosion.spu"
SF = dict(finish=-0.2, body=0.05)
MATERIALS = [
    # black line (14 in this palette); the shut eye's lid in the cream's brown; a few tan flecks drawn in the fire
    dict(name="outline", shades=[14, 9, 8], finish=0.1, body=0),
    # the blue back, head top and tail: its navy contour is its darkest shade. The back view is painted almost
    # wholly in 4, so that is the base; the pale blue is the lit top of the head
    dict(name="short fur", shades=[5, 4, 3, 2], base=1, **SF),
    # face, chest, belly and limbs: the same coat in cream, its brown contour its darkest shade. Most of it is
    # painted in 6 (the whole front); with the back view's 7 as base the front went tan under the lamp
    dict(name="short fur, cream", shades=[9, 8, 7, 6], base=3, **SF),
    # the fangs: white with no gray in the palette, so the unused first color is their shade
    dict(name="claws and teeth", shades=[0, 1], base=1, finish=0.7, body=0.05),
    # the open mouth: red inside, orange tongue. A big open mouth: at 0.8 it went near black under the lamp
    dict(name="mouth", shades=[13, 12], base=0, finish=0.5, body=0),
    dict(name="flame", shades=[13, 12, 11, 10], base=1, finish=0, body=0),
    # black pupil and rim, brown lid, white, red iris with its orange lower part
    dict(name="eye (line art)", shades=[14, 9, 1, 13, 12], finish=0.9, body=0),
]
def to(name, colors): return {c: name for c in colors}
COLORS = {14: "outline", **to("short fur", [5, 4, 3, 2]), **to("short fur, cream", [9, 8, 7, 6]),
          1: "claws and teeth", **to("flame", [13, 12, 11, 10])}
EYE = to("eye (line art)", [14, 9, 1, 13, 12])
RULES = [
    # the fire: only its own colors
    dict(drawings=["ef0*"], colors={8: "outline"}),
    dict(view="front", drawings=["jaw01"], colors=to("mouth", [13, 12])),
    # the eye, on the head and on the strip that lies over it; shut, it is a drawn line
    dict(view="front", drawings=["head01"], rect=[12, 16, 4, 4], colors=EYE),
    dict(view="front", drawings=["head01-eyes-open"], rect=[8, 7, 4, 4], colors=EYE),
    dict(view="front", drawings=["head01-eyes-closed"], rect=[8, 7, 4, 4], colors={9: "outline"}),
    dict(view="back", drawings=["head01-eyes-open"], rect=[2, 3, 4, 4], colors=EYE),
    dict(view="back", drawings=["head01-eyes-closed"], rect=[2, 3, 4, 4], colors={9: "outline"}),
]
# the pale blue is few of the coat's pixels but a broad painted band along the top of the head, not a glint
KEEP_TOP = ["short fur"]
# The collar's two drawings are the same size and swap every 3 ticks: one has the yellow core, the other
# does not, so the glow by color already follows the drawn flicker
GLOW = [
    dict(material="flame", colors=[10], glow=245, intent="the fire's yellow core is the brightest"),
    dict(material="flame", colors=[11], glow=220, intent="the fire's orange middle"),
    dict(material="flame", colors=[12], glow=195, intent="the fire's orange-red body"),
    dict(material="flame", colors=[13], glow=180, intent="the fire's red tongues are the dimmest"),
]
