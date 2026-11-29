SOURCE = "sources/black2-white2/0193-yanma.spu"
# Yanma is a dragonfly: a red shell (crest and horns, jaws, thorax, a long ringed tail with two fins), two huge
# green compound eyes that make up most of the head, slate legs, four clear wings with a colored band, and two
# small white spikes on the ball of the tail.
# Colors: 10 black; 1 2 3 4 5 the reds, dark brown to pale (5 is also the wings' band); 6 7 8 9 the eyes'
# greens; 11 12 13 the legs' grays; 13 14 15 the wings' pale blues and white.
RED = [1, 2, 3, 4, 5]
GREEN = [6, 7, 8, 9]
WING = dict(finish=0.4, body=0.3)       # Insect wing, as Beedrill and Scyther
MATERIALS = [
    # black; the dark brown where it parts one ring of the tail or plate of the thorax from the next
    dict(name="outline", shades=[10, 1, 11], finish=0.1, body=0),
    # the painted art puts a pale patch, some with a small white dot, on the crest, each jaw, each ring of the
    # tail and its ball: the hard sheen of Beedrill's and Scyther's shell. The dark brown contour is its darkest
    # shade; base is the dark red nearly all of both views is painted in
    dict(name="insect shell", shades=RED, base=1, finish=0.45, body=0),
    # legs: the same shell, slate with a paler lit side (Beedrill's row)
    dict(name="insect shell, limbs", shades=[11, 12, 13], base=0, finish=0.45, body=0),
    # "so thin that one can see clear through them": white, with no dark line anywhere, so the blue-gray rim is
    # their darkest shade
    dict(name="insect wing", shades=[13, 14, 15], base=2, **WING),
    # the band across each wing: color in the same sheet
    dict(name="insect wing, bands", shades=[5], base=0, **WING),
    # the two white spikes on the ball of the tail
    dict(name="claws and teeth", shades=[13, 15], base=1, finish=0.7, body=0.05),
    # the compound eyes, whole: the green domes, their dark green rim, the black pupil, its white catchlight
    # and gray reflection (as Venonat's and Butterfree's)
    dict(name="eye (line art)", shades=[10, 6, 7, 8, 9, 11, 12, 15], finish=0.9, body=0),
]
def to(name, colors): return {c: name for c in colors}
COLORS = {10: "outline", **to("insect shell", [1, 2, 3, 4]), 5: "insect wing, bands",
          **to("eye (line art)", GREEN), **to("insect shell, limbs", [11, 12]),
          **to("insect wing", [13, 14, 15])}
PUPIL = {10: "eye (line art)"}
RULES = [
    # head: the palest red is the glint on the crest; every gray and white there is a pupil's reflection
    dict(drawings=["head", "head-eyes-*"], colors={5: "insect shell", **to("eye (line art)", [11, 12, 15])}),
    # the pupils' black (shut: the lid line)
    dict(view="front", drawings=["head"], rect=[19, 19, 4, 6], colors=PUPIL),
    dict(view="front", drawings=["head"], rect=[6, 18, 2, 4], colors=PUPIL),
    dict(view="front", drawings=["head-eyes-*"], rect=[19, 2, 4, 6], colors=PUPIL),
    dict(view="front", drawings=["head-eyes-*"], rect=[6, 1, 2, 4], colors=PUPIL),
    dict(view="back", drawings=["head"], rect=[23, 16, 3, 6], colors=PUPIL),
    dict(view="back", drawings=["head-eyes-*"], rect=[3, 4, 3, 6], colors=PUPIL),
    # thorax and tail: the dark lines inside the red part one plate or ring from the next (creases)
    dict(drawings=["body*", "tail-*"], interior={1: ([2, 3, 4], "outline")}),
    # legs
    dict(drawings=["leg-*", "foot-*"], colors=to("insect shell, limbs", [11, 12, 13])),
    # the ball of the tail: its two white spikes; one gray pixel under it is line
    dict(drawings=["tail-c", "body-3"], colors={**to("claws and teeth", [13, 15]), 11: "outline"}),
]
# the palest gray is the lit knee of the near legs (about 5% of the legs): left out of the row it stayed pale
# blue on legs gone dark with the sun behind
KEEP_TOP = ["insect shell, limbs"]
