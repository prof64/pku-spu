SOURCE = "sources/black2-white2/0709-unown-z.spu"
# Unown Z: the same matte solid body and eye as Unown A (tools/lighting/black2-white2/0201-unown.py);
# no Pokédex entry names what it is made of.
BODY = [9, 8, 7, 4]
MATERIALS = [
    dict(name="outline", shades=[6], finish=0.1, body=0),
    dict(name="solid body", shades=BODY, base=0, finish=0.1, body=0.05),
    dict(name="eye (line art)", shades=[6, 9, 8, 7, 4, 5], finish=0.9, body=0),
]
def to(name, colors): return {c: name for c in colors}
COLORS = {6: "outline", **to("solid body", BODY), 5: "eye (line art)"}
RULES = [
    dict(drawings=["eye01"], colors=to("eye (line art)", [4, 5])),
    dict(drawings=["eye01-eyes-*"], colors=to("eye (line art)", [4, 5, 6, 7, 8, 9])),
]
KEEP_TOP = ["solid body"]
