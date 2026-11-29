# Unown: a flat, thin glyph of one matte dark-gray stuff around one huge eye. Nothing says what it is
# made of ("Its flat, thin body is always stuck on walls", Silver); the art paints it in flat gray with a
# soft paler streak along each limb and no highlight, so it is a matte solid, like Porygon.
SOURCE = "sources/black2-white2/0201-unown.spu"
BODY = [9, 8, 7, 4]
MATERIALS = [
    dict(name="outline", shades=[6], finish=0.1, body=0),
    # ring, stalk and legs. The charcoal (9) is most of both views and the front ring's contour; the pale
    # gray (4) is the painted light along the ring's and the limbs' lit edge
    dict(name="solid body", shades=BODY, base=0, finish=0.1, body=0.05),
    # the whole eye: the white disc and its gray edge pixels, the pupil with its light, the shut eye's line
    dict(name="eye (line art)", shades=[6, 9, 8, 7, 4, 5], finish=0.9, body=0),
]
def to(name, colors): return {c: name for c in colors}
COLORS = {6: "outline", **to("solid body", BODY), 5: "eye (line art)"}
RULES = [
    # the disc: white, its gray edge pixels; the charcoal pixels round its upper left are the ring's inner edge
    dict(drawings=["eye01"], colors=to("eye (line art)", [4, 5])),
    dict(drawings=["eye01-eyes-*"], colors=to("eye (line art)", [4, 5, 6, 7, 8, 9])),
]
# the pale gray is the painted light on the ring and limbs, a real shade: left out of the row its pixels
# stayed near white on a body gone dark (sun behind, cave)
KEEP_TOP = ["solid body"]
