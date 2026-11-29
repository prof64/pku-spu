# Stantler: a deer in a short tan coat with a cream chest and belly and two cream spots on the flank, a round
# tail in the same coat, a dark bare nose, dark hooves with small white dewclaws, and pale yellow antlers
# that each hold a black orb ("The round balls found on the fallen antlers", Crystal; "the black orbs",
# Legends: Arceus). The painted art shades coat, cream, antlers and hooves flat and soft; only the two orbs
# (a small pale dot each) and the nose (a pale patch) carry a highlight. Nothing glows: the entries give the
# antlers a bewitching power, not light.
# Colors: 15 black; 5-2 the coat (5 its dark contour); 8 and 7 the cream; 10 and 9 the antlers (contour and
# shadow in 5 and 4); 11 the nose; 14-12 grays (orbs, hooves, the nose's glint); 1 white (eye, dewclaws).
SOURCE = "sources/black2-white2/0234-stantler.spu"
SHORT = dict(finish=-0.2, body=0.05)
def to(name, colors): return {c: name for c in colors}
COAT, FAR, BELLY, SPOTS = "short fur", "short fur, far legs", "short fur, belly", "short fur, spots"
ANTLER, ORB, NOSE, HOOF, DEW, EYE, LINE = "bone, antlers", "antler orbs", "hide, nose", "hooves", "claw and tooth, dewclaws", "eye (line art)", "outline"
MATERIALS = [
    # black; the brow and lid lines of the eye, drawn in the coat's dark brown (as on Tauros)
    dict(name=LINE, shades=[15, 5], finish=0.1, body=0),
    # the tan coat, as Tauros's: head, ears, neck, body, legs, the round tail. Its dark brown contour is its
    # darkest shade. The head is painted in 2, the body and the whole back view in 3, the neck under the
    # head in 4
    dict(name=COAT, shades=[5, 4, 3, 2], base=2, **SHORT),
    # the legs on the far side and (from behind) the far ear, each painted in one flat dark tan: the same
    # coat in the body's shadow
    dict(name=FAR, shades=[5, 4], base=1, **SHORT),
    # the cream chest and the underside of the belly
    dict(name=BELLY, shades=[8, 7], base=0, **SHORT),
    # the two cream spots on the flank: a marking, with the coat's dials
    dict(name=SPOTS, shades=[8, 7], base=1, **SHORT),
    # antlers: bone, painted flat pale yellow with no highlight, so dull and solid. Brown (5) is their
    # contour, dark tan (4) the shaded side of each branch
    dict(name=ANTLER, shades=[5, 4, 10, 9], base=2, finish=0.2, body=0),
    # the black orb in each antler: the art paints a small pale dot on each, the sprite one light gray
    # pixel. A hard polished ball, solid (Voltorb's casing has the same dials); 0.6 is the least that is
    # lit as a round ball
    dict(name=ORB, shades=[14, 13, 12], base=0, finish=0.6, body=0),
    # the bare dark nose with its two-pixel glint
    dict(name=NOSE, shades=[11, 12], base=0, finish=0.25, body=0.08),
    # hooves: hard horn, painted flat (as Tauros's)
    dict(name=HOOF, shades=[14, 13], base=0, finish=0.4, body=0),
    # the white dewclaw above three of the hooves, one pixel each. The palette has no gray that stays gray
    # in the shiny look, so its shade is the unused first color (lavender gray; pale olive gray when shiny)
    dict(name=DEW, shades=[0, 1], base=1, finish=0.7, body=0.05),
    # white and pupil
    dict(name=EYE, shades=[15, 1], finish=0.9, body=0),
]
COLORS = {15: LINE, **to(COAT, [5, 4, 3, 2]), **to(BELLY, [8, 7]), **to(ANTLER, [10, 9]), **to(NOSE, [11, 12]),
          **to(HOOF, [14, 13]), 1: DEW}
ANT = {**to(ANTLER, [5, 4]), **to(ORB, [14, 13, 12])}
RULES = [
    # antlers and their orbs. From behind they are drawn in one picture with the head
    dict(view="front", drawings=["tuno-*"], colors=ANT),
    dict(view="back", drawings=["atama"], rect=[0, 0, 40, 20], colors=ANT),
    dict(view="back", drawings=["atama"], rect=[12, 20, 1, 1], colors={5: ANTLER}),
    dict(view="back", drawings=["atama"], rect=[26, 21, 1, 1], colors={5: ANTLER}),
    # the far legs and the far ear
    dict(view="front", drawings=["arm-r-a", "leg-r-a", "leg-foot-r-a", "arm-hiza-r-b"], colors=to(FAR, [5, 4])),
    dict(view="back", drawings=["leg-l-u", "foot-l-u", "leg-l-m", "foot-l-m", "image-11", "mimi-l"], colors=to(FAR, [5, 4])),
    # the cream spots on the flank
    dict(view="front", drawings=["body-a"], rect=[19, 14, 7, 5], colors={7: SPOTS}),
    dict(view="back", drawings=["body"], rect=[10, 18, 7, 5], colors={7: SPOTS}),
    # the eyes (only the front view shows them): the brow and lid lines; white and pupil when open
    dict(view="front", drawings=["head-a-eyes-*"], rect=[7, 1, 5, 5], colors={5: LINE}),
    dict(view="front", drawings=["head-a-eyes-open"], colors={15: EYE, 1: EYE}),
]
