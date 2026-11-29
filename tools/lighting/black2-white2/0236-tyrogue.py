# Tyrogue: bare lilac skin (Hide) on the head, torso, arms and legs; it wears brown trunks and brown shoes (the
# game's own drawings are named "pantu", pants, and "shoes") and white bandage wraps on its waist and wrists.
SOURCE = "sources/black2-white2/0236-tyrogue.spu"
H = dict(finish=0.25, body=0.08)          # Hide: plain bare skin (the painted art shades it flat, no highlight)
CLOTH = dict(finish=-0.2, body=0)         # woven cloth: matte, a faint soft edge; solid (as Hitmonchan's tunic)
SHOE = dict(finish=0.1, body=0)           # soft dull shoe (as Hitmonchan's)
SKIN = [6, 5, 4, 3]
BROWN = [10, 9, 8, 7]
MATERIALS = [
    # black, and the dark magenta strokes (6) where the torso and legs meet the trunks and shoes
    dict(name="outline", shades=[15, 6], finish=0.1, body=0),
    # the skin: its dark magenta contour (6) is its darkest shade
    dict(name="hide", shades=SKIN, base=2, **H),
    # the palest pixels (2) along the lit edge of the head and on the hands: the same skin at its most lit.
    # In their own row so they go dark with the body instead of staying pale as painted glints
    dict(name="hide, lit patches", shades=SKIN + [2], base=2, **H),
    # the trunks: their dark brown contour (10) is their darkest shade
    dict(name="cloth", shades=BROWN, base=2, **CLOTH),
    dict(name="shoes", shades=BROWN, base=2, **SHOE),
    # the bandage wraps on the waist and wrists: white with gray turns
    dict(name="cloth, bandages", shades=[14, 13], base=0, **CLOTH),
    # the small open mouth
    dict(name="mouth", shades=[12, 11], base=1, finish=0.8, body=0),
    dict(name="eye (line art)", shades=[12, 1], finish=0.9, body=0),
]
def to(name, colors): return {c: name for c in colors}
COLORS = {15: "outline", **to("hide", SKIN), 2: "hide, lit patches", **to("cloth", BROWN),
          **to("cloth, bandages", [14, 13]), **to("mouth", [12, 11]), 1: "eye (line art)"}
RULES = [
    # the shoes share the trunks' browns (the back view's legs carry a few pixels of the shoe below them)
    dict(drawings=["shoes-*", "foot-l", "foot-r", "leg-l", "leg-r"], colors=to("shoes", BROWN)),
    # skin-contour pixels drawn alone on the trunks and shoes: the line where the body meets them
    dict(drawings=["body-2-a", "pantu", "shoes-*"], colors={6: "outline"}),
    # the eyes: their dark orange sits beside the white; the same color is the mouth lower down
    dict(drawings=["head-a"], rect=[0, 12, 32, 4], colors={12: "eye (line art)"}),
    dict(drawings=["head-a-eyes-*"], colors={12: "eye (line art)"}),
]
