SOURCE = "sources/black2-white2/0212-scizor.spu"
# Scizor: one hard red shell (head, thorax, abdomen, limbs, pincers, the red leading edge of each wing), charcoal
# plates on the chest, abdomen and neck, an eye pattern on each pincer, gray toe claws, pale wings, yellow eyes.
# "SCIZOR has a body with the hardness of steel" (Ruby); "The shell covering its body has been shown to be
# stronger than forged steel" (Legends: Arceus). The painted art gives the pincers, shoulders, head and thighs
# crisp pale highlight patches on a saturated red: a polished shell, not a mirror (as true metal the red went
# pink under the sky and brown over the grass).
RED = [5, 4, 3, 2]
WING = [14, 13, 12, 1]
SHELL, PLATES = "insect shell, steel-hard", "belly plate, charcoal"
PATTERN, RIM = "insect shell, eye pattern", "insect shell, eye pattern rim"
CLAW, WINGS, EYE = "claws and teeth", "insect wing", "eye (line art)"
MATERIALS = [
    # black (also the black inside of each pincer), and the dark red lid line over the eye
    dict(name="outline", shades=[15, 5], finish=0.1, body=0),
    # the dark red contour is the shell's darkest shade; base is the red (4) most of both views is painted in;
    # the pale red (2) is the highlight the art paints on the pincers, shoulders, head crests and thighs.
    # Harder and more polished than Scyther's shell (0.45): Ball shell's finish, where highlights turn hard
    dict(name=SHELL, shades=RED, base=1, finish=0.6, body=0),
    # the charcoal chest, abdomen and neck plates: painted flat, solid
    dict(name=PLATES, shades=[14, 13], base=1, finish=0.15, body=0),
    # "eye-patterned pincers" (Gold): the yellow spot with its brown shade, and its charcoal rim; pigment in
    # the pincer's shell, the shell's dials
    dict(name=PATTERN, shades=[9, 7], base=1, finish=0.6, body=0),
    dict(name=RIM, shades=[14], base=0, finish=0.6, body=0),
    # the toe claws and heel spurs: pale gray, the dark gray contour their darkest shade
    dict(name=CLAW, shades=[14, 12], base=1, finish=0.7, body=0.05),
    # the same dials as Scyther's and Beedrill's wings; the dark gray edge is the sheet's darkest shade
    dict(name=WINGS, shades=WING, base=2, finish=0.4, body=0.3),
    dict(name=EYE, shades=[15, 7, 1], finish=0.9, body=0),
]
def to(name, colors): return {c: name for c in colors}
COLORS = {15: "outline", **to(SHELL, RED), **to(PLATES, [14, 13]), **to(WINGS, [12, 1]), **to(PATTERN, [9, 7])}
RULES = [
    dict(drawings=["wing-*"], colors=to(WINGS, WING)),
    dict(drawings=["foot-*"], colors=to(CLAW, [14, 12])),
    # pincers: the rim of the eye pattern
    dict(drawings=["hand-*"], colors={14: RIM}),
    # the eye: yellow, its white, the black pupil; the dark red lid line over it (and the closed eye's line)
    dict(drawings=["head-eyes-open"], colors={**to(EYE, [15, 7, 1]), 5: "outline"}),
    dict(drawings=["head-eyes-closed"], colors={5: "outline"}),
]
