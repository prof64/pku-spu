SOURCE = "sources/black2-white2/0205-forretress.spu"
# Forretress: a lumpy two-part steel shell ("It is encased in a steel shell", Black 2/White 2), and in the
# gap between its halves a red body with four red tubes and two ringed eyes in a black band.
# Palette: 3 4 5 6 7 the shell's lavender grays; 10 11 12 13 the reds; 2 15 the eyes; 1 black.
SHELL, RED = [3, 4, 5, 6, 7], [10, 11, 12, 13]
METAL, INSECT, EYE = "metal", "insect shell", "eye (line art)"
MATERIALS = [
    # black: the outline, the lines around the shell's lumps (they stand proud of one another), and the
    # dark gap between the two halves seen from behind
    dict(name="outline", shades=[1], finish=0.1, body=0),
    # both halves of the shell: steel by every entry since Ruby, but the art paints it pitted and softly
    # shaded with no hard highlight, so it is dull metal (0.6, as Magnemite's magnets and Bronzong), not
    # polished like Steelix (0.9). Its dark purple (3) is its own darkest shade: crater rims, shadow.
    dict(name=METAL, shades=SHELL, base=2, finish=0.6, body=-1),
    # the red body in the gap and the four tubes: a bug's hard shell, the art gives each tube one soft
    # pale streak (Insect shell, as Metapod's). Its dark red (10) is its contour and shadow shade.
    dict(name=INSECT, shades=RED, base=1, finish=0.45, body=0),
    # white rings, their gray corners, the black pupils and the black band they sit in
    dict(name=EYE, shades=[1, 2, 15], finish=0.9, body=0),
]
def to(name, colors): return {c: name for c in colors}
COLORS = {1: "outline", **to(METAL, SHELL), **to(INSECT, RED), 2: EYE, 15: EYE}
RULES = [
    # the black band and sockets around the eyes (the art draws the eyes as rings in one black visor)
    dict(view="front", drawings=["head01"], rect=[11, 6, 26, 10], colors={1: EYE}),
    dict(drawings=["head01-eyes-*"], colors={1: EYE}),
]
# The pale pink (13) is the streak along the top of each tube, a few pixels. Left out of the row, the
# streaks stayed pale on tubes gone dark in the cave and with the sun behind; kept, they darken with them.
KEEP_TOP = [INSECT]
