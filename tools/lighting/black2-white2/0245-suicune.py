# Suicune: a sleek blue coat with white diamonds, a white muzzle and underside, a long purple mane, two white
# ribbon tails, and the tall blue crest on its forehead. No Pokédex entry says what any part is made of, and
# nothing is said to shine or glow ("It races around the world to purify fouled water. It dashes away with the
# north wind", Black 2/White 2). The painted art shades coat, mane and ribbons flat and soft; only the crest
# is painted with crisp pale streaks along its ridges, so it alone has a sheen.
SOURCE = "sources/black2-white2/0245-suicune.spu"
SHORT = dict(finish=-0.2, body=0.05)
BLUE = [5, 4, 3, 2]
WHITE = [13, 12, 11, 1]
RIBBON = [13, 12, 1]
MATERIALS = [
    # black line; the dark gray that stands in for it round the muzzle, the underside and the mouth, and along
    # the ribbon tails (as a shade of those thin white ribbons it turned them dark gray in daylight)
    dict(name="outline", shades=[15, 14], finish=0.1, body=0),
    # the blue coat: its navy contour is its darkest shade. From the front it is painted in 3
    dict(name="short fur", shades=BLUE, base=2, **SHORT),
    # the back view is painted a step darker, almost wholly in 4
    dict(name="short fur, seen from behind", shades=BLUE, base=1, **SHORT),
    # the diamonds, the muzzle and the underside: the same coat in white, gray where it turns away
    dict(name="short fur, white", shades=WHITE, base=3, **SHORT),
    # from behind the white shows in shade: the underside and the far diamonds in light gray
    dict(name="short fur, white, seen from behind", shades=WHITE, base=1, **SHORT),
    # the two ribbon tails: white, shaded in two grays
    dict(name="short fur, ribbon tails", shades=RIBBON, base=2, **SHORT),
    # from behind the far loops are painted wholly in light gray
    dict(name="short fur, ribbon tails, seen from behind", shades=RIBBON, base=1, **SHORT),
    # the mane: long and soft. From the front it is painted mostly in 7, with pale streaks along its top
    dict(name="fur, mane", shades=[9, 8, 7, 6], base=2, finish=-0.1, body=0.05),
    # from behind it is painted a step darker, mostly in 8
    dict(name="fur, mane, seen from behind", shades=[9, 8, 7, 6], base=1, finish=-0.1, body=0.05),
    # the crest: hard, with a sheen; light and dark faces, navy grooves
    dict(name="crest", shades=[5, 4, 3], base=1, finish=0.5, body=0),
    # red iris, white, and the gray under it
    dict(name="eye (line art)", shades=[10, 1, 13, 11], finish=0.9, body=0),
]
KEEP_TOP = ["short fur", "short fur, seen from behind", "short fur, white", "short fur, white, seen from behind",
            "short fur, ribbon tails", "short fur, ribbon tails, seen from behind", "fur, mane", "fur, mane, seen from behind", "crest"]
def to(name, colors): return {c: name for c in colors}
BACK, W, WBACK, TAILS, MANE, EYE = ("short fur, seen from behind", "short fur, white", "short fur, white, seen from behind",
                                    "short fur, ribbon tails", "fur, mane", "eye (line art)")
COLORS = {15: "outline", 14: "outline", **to("short fur", BLUE), **to(W, WHITE), **to(MANE, [9, 8, 7, 6]), 10: EYE}
RULES = [
    dict(view="back", colors={**to(BACK, BLUE), **to(WBACK, WHITE), **to(MANE + ", seen from behind", [9, 8, 7, 6])}),
    dict(drawings=["head02"], colors=to("crest", [5, 4, 3])),
    dict(view="front", drawings=["l-parts*", "r-parts*"], colors=to(TAILS, RIBBON)),
    dict(view="back", drawings=["l-parts*", "r-parts*"], colors=to(TAILS + ", seen from behind", RIBBON)),
    # the eye: the white beside the iris and the gray under it (the rest of the white there is the muzzle)
    dict(view="front", drawings=["head01-eyes-open"], rect=[5, 2, 1, 2], colors={1: EYE}),
    dict(view="front", drawings=["head01-eyes-open"], rect=[3, 4, 2, 1], colors={13: EYE}),
    dict(view="back", drawings=["head01-eyes-open"], rect=[3, 4, 2, 2], colors={11: EYE, 1: EYE}),
]
