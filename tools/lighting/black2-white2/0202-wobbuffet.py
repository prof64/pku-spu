# Wobbuffet: one smooth blue body with a flat pitch-black tail that carries two eyes ("It desperately tries to
# keep its black tail hidden", Black 2/White 2; "it inflates its body", Gold). No entry says what the skin is
# made of. The painted art shades body, arms, feet and tail flat and soft with no highlight anywhere: plain
# bare skin (Hide, as Slowpoke), not the faint sheen of Ditto, whose art carries a dot of light on each bump.
SOURCE = "sources/black2-white2/0202-wobbuffet.spu"
# Palette: 2 the dark red inside of the mouth; 4 5 the tongue (4 also the female's lipstick); 6 7 8 9 10 the
# blue skin (6 its contour); 12 black; 13 the tail; 14 gray and 15 white, the eyes on the tail.
# 0 1 3 11 are used by nothing.
H = dict(finish=0.25, body=0.08)
BLUE = [6, 7, 8, 9, 10]
MATERIALS = [
    dict(name="outline", shades=[12], finish=0.1, body=0),
    # the body: its dark blue contour is its darkest shade. The front view paints the head in 9 and 10 and
    # the rest in 7; the back view is nearly all 7
    dict(name="hide", shades=BLUE, base=1, **H),
    # the black tail: the same skin, painted in one dark gray inside its black line. With the gray in its
    # row the "pitch-black" tail was lit to a mid gray and stayed pale in the cave
    dict(name="hide, tail", shades=[13], base=0, **H),
    # the short gray streak along the top of the tail (front view): the tail at its most lit, in its own
    # row so that it goes dark with the tail and does not spread over it (as the lit patch on Jynx's lip)
    dict(name="hide, tail, lit streak", shades=[13, 14], base=1, **H),
    # the female's lipstick mark above and below the mouth: pigment on the skin, one color
    dict(name="hide, lipstick", shades=[4], base=0, **H),
    # the wide open mouth: far larger than most and painted flat in the art, so 0.5 as Haunter's and
    # Meganium's (the standard 0.8 breaks a mouth this size into specks)
    dict(name="mouth", shades=[2], base=0, finish=0.5, body=0),
    dict(name="tongue", shades=[4, 5], base=1, finish=0.5, body=0),
    # the squinting eyes on the face (black strokes, one dark gray pixel) and the two round eyes on the
    # tail (white, their gray edge, a dark pupil)
    dict(name="eye (line art)", shades=[12, 13, 14, 15], finish=0.9, body=0),
]
def to(name, colors): return {c: name for c in colors}
EYE, LIP = "eye (line art)", "hide, lipstick"
COLORS = {12: "outline", **to("hide", BLUE), 13: "hide, tail", 14: "hide, tail, lit streak", 15: EYE,
          2: "mouth", 4: "tongue", 5: "tongue"}
RULES = [
    # the face's eyes: on the strip that lies over the head, and the same strokes on the head under it
    dict(drawings=["head-eyes-*"], colors=to(EYE, [12, 13])),
    dict(view="front", drawings=["head"], rect=[13, 8, 4, 3], colors=to(EYE, [12, 13])),
    dict(view="front", drawings=["head"], rect=[24, 9, 5, 3], colors=to(EYE, [12, 13])),
    # the tail's eyes, front: whites and their gray edge, and the one dark pupil
    dict(view="front", drawings=["tail"], rect=[11, 6, 8, 3], colors=to(EYE, [14, 15])),
    dict(view="front", drawings=["tail"], rect=[15, 7, 1, 1], colors={13: EYE}),
    # from behind: every gray is an eye's edge; the two pupils are black
    dict(view="back", drawings=["tail"], colors={14: EYE}),
    dict(view="back", drawings=["tail"], rect=[10, 13, 1, 1], colors={12: EYE}),
    dict(view="back", drawings=["tail"], rect=[13, 15, 1, 1], colors={12: EYE}),
    # the female's lipstick: above the mouth and under it (the same orange between them is the tongue)
    dict(drawings=["mouth-female", "mouth-2-female"], rect=[3, 1, 21, 2], colors={4: LIP}),
    dict(drawings=["mouth-female"], rect=[3, 11, 21, 3], colors={4: LIP}),
    dict(drawings=["mouth-2-female"], rect=[3, 8, 21, 2], colors={4: LIP}),
    dict(drawings=["mouth-3-female"], colors={4: LIP}),
]
