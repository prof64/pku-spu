SOURCE = "sources/black2-white2/0176-togetic.spu"
# Togetic: a white coat all over (head with its three spikes, long neck, body, arms, feet, the two small
# wings), red and blue shapes on the belly. Diamond: "It is said to appear in front of kindly people to
# scatter a glowing down called 'joy dust.'" The painted art shades all of it softly, with broad pale bands
# and no highlight: matte. Nothing glows at rest (the dust glows, not the body).
MATERIALS = [
    # black line, and the gray line (2) drawn along the lit side, between the head's spikes, inside the wings,
    # between the toes and for the shut mouth: it is one pixel wide everywhere, and the palette has no step
    # between the pale coat and it (as the coat's darkest shade it grayed and speckled the lit side)
    dict(name="outline", shades=[1, 2], finish=0.1, body=0),
    # the coat: painted white in front and in its soft gray-green (3) from behind; 3 is most of it, both views
    # together, and with a lighter base the back fell to dark slate in a field
    dict(name="short fur", shades=[3, 4, 5], base=1, finish=-0.2, body=0.05),
    # the back view is painted a step darker than the front: the same coat, with the back's own main shade
    # as its base (one base for both made the front gray or left slate patches on the back)
    dict(name="short fur, seen from behind", shades=[3, 4, 5], base=0, finish=-0.2, body=0.05),
    # the red and blue shapes on the belly: pigment in the coat
    dict(name="short fur, red marks", shades=[11, 10], base=0, finish=-0.2, body=0.05),
    dict(name="short fur, blue marks", shades=[8, 7], base=0, finish=-0.2, body=0.05),
    dict(name="eye (line art)", shades=[1, 2, 3], finish=0.9, body=0),
]
def to(name, colors): return {c: name for c in colors}
COLORS = {1: "outline", 2: "outline", **to("short fur", [3, 4, 5]),
          **to("short fur, red marks", [11, 10]), **to("short fur, blue marks", [8, 7])}
EYES = to("eye (line art)", [1, 2, 3])
def eye(drawing, *rects): return [dict(view="front", drawings=[drawing], rect=list(r), colors=EYES) for r in rects]
RULES = [
    dict(view="back", colors=to("short fur, seen from behind", [3, 4, 5])),
    # each eye is one pixel wide: a gray top over two black pixels (the far eye sits on the head's edge)
    *eye("head-b", [3, 13, 1, 3], [9, 14, 1, 3]),
    *eye("head-b-eyes-open", [3, 3, 1, 3], [9, 4, 1, 3]),
    # shut: a short lid line
    *eye("head-b-eyes-closed", [3, 4, 1, 2], [9, 5, 1, 2], [10, 6, 1, 1]),
]
