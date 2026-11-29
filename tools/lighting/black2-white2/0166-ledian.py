SOURCE = "sources/black2-white2/0166-ledian.spu"
RED = [5, 4, 3, 2]
WHITE = [14, 13, 12, 1]
MATERIALS = [
    # black, and stray gray pixels on a black edge
    dict(name="outline", shades=[15, 14], finish=0.1, body=0),
    # head, back, the tops of the wing cases and the feet: one hard red shell; the dark brown contour is its darkest shade
    dict(name="insect shell", shades=RED, base=1, finish=0.45, body=0),
    # the black spots on the forehead, the back of the head and the wing cases: pigment in the same shell, drawn
    # flat black. No shades, so light only tints them (the forehead spot's two gray pixels stay as painted)
    dict(name="insect shell, spots", shades=[], finish=0.45, body=0),
    # antennae, neck, arms and legs: the same hard shell, thin, drawn black with a gray lit side
    dict(name="insect shell, limbs", shades=[15, 14], base=0, finish=0.45, body=0),
    # the yellow underside and face: painted flat
    dict(name="insect body, belly", shades=[9, 8, 7], base=2, finish=0.2, body=0.05),
    # the pale inside of the raised wing cases: the matte underside of a hard shell, solid
    dict(name="wing case underside", shades=[9, 8], base=1, finish=0.15, body=0),
    # the four white fists: painted flat, soft gray shading
    dict(name="insect body, hands", shades=WHITE, base=1, finish=0.2, body=0.05),
    # the same dials as Beedrill's and Scyther's wings
    dict(name="insect wing", shades=WHITE, base=1, finish=0.4, body=0.3),
    dict(name="seams and wrinkles", shades=[], finish=0, body=0),   # the line down the belly: tinted, never a crease
    dict(name="eye (line art)", shades=[15, 14, 13, 11, 10, 1], finish=0.9, body=0),
]
INNER = "seams and wrinkles"
def to(name, colors): return {c: name for c in colors}
LIMB = to("insect shell, limbs", [15, 14])
SPOT = to("insect shell, spots", [15, 14])
COLORS = {15: "outline", 14: "outline", **to("insect shell", RED), **to("insect body, belly", [9, 8, 7]),
          **to("insect body, hands", [13, 12, 1]), **to("eye (line art)", [11, 10])}
HEADS = ["head", "head-female"]
BACKS = ["atama", "atama-female"]
RULES = [
    # front head: the eyes' catchlights and the far eye at the left edge; the antennae; the forehead spot
    dict(view="front", drawings=HEADS + ["head*-eyes-*"], colors={1: "eye (line art)"}),
    dict(view="front", drawings=HEADS, rect=[6, 21, 3, 7], colors=to("eye (line art)", [13, 14])),
    dict(view="front", drawings=HEADS, rect=[0, 0, 32, 19], colors=LIMB),
    dict(view="front", drawings=HEADS, rect=[11, 19, 3, 5], colors=SPOT),
    dict(view="front", drawings=["head*-eyes-*"], rect=[5, 4, 3, 7], colors=to("eye (line art)", [13, 14])),
    dict(view="front", drawings=["head*-eyes-*"], rect=[10, 3, 3, 4], colors=SPOT),
    # back head: the eye at the right edge; the antennae
    dict(view="back", drawings=BACKS, rect=[23, 17, 3, 7], colors=to("eye (line art)", [1, 13, 14])),
    dict(view="back", drawings=["atama*-eyes-*"], colors=to("eye (line art)", [1, 13, 14])),
    dict(view="back", drawings=BACKS, rect=[0, 0, 32, 8], colors=LIMB),
    dict(view="back", drawings=BACKS, rect=[21, 8, 6, 6], colors=LIMB),
    dict(view="back", drawings=BACKS, rect=[9, 8, 2, 1], colors=LIMB),
    # the neck, on top of the body picture
    dict(view="front", drawings=["body"], rect=[8, 2, 5, 4], colors=LIMB),
    dict(view="back", drawings=["body"], rect=[9, 4, 4, 4], colors=LIMB),
    # the line down the middle of the belly is a seam on one surface
    dict(view="front", drawings=["body"], interior={9: ([7, 8], INNER)}),
    # wings
    dict(drawings=["hane-*"], colors=to("insect wing", WHITE)),
    # wing cases: the pale inside, and the spots on the outside (the black along the silhouette stays the outline)
    dict(drawings=["hanekara-*"], colors=to("wing case underside", [9, 8])),
    dict(view="back", drawings=["kara-l"], rect=[11, 8, 6, 4], colors={15: "insect shell, spots"}),
    dict(view="back", drawings=["kara-r"], rect=[3, 6, 7, 5], colors={15: "insect shell, spots"}),
    dict(view="back", drawings=["kara-r"], rect=[14, 6, 4, 4], colors={15: "insect shell, spots"}),
    # fists: the gray lines between the fingers and along the lit edge; then the black arm each one sits on
    dict(drawings=["arm-*", "hand-*"], colors={14: "insect body, hands"}),
    dict(view="front", drawings=["arm-rue"], rect=[13, 8, 5, 5], colors=LIMB),
    dict(view="front", drawings=["arm-lue"], rect=[3, 9, 7, 4], colors=LIMB),
    dict(view="front", drawings=["arm-rshi"], rect=[4, 4, 7, 5], colors=LIMB),
    dict(view="front", drawings=["arm-lshi"], rect=[13, 4, 5, 5], colors=LIMB),
    dict(view="back", drawings=["hand-l1"], rect=[5, 10, 8, 4], colors=LIMB),
    dict(view="back", drawings=["hand-l2"], rect=[10, 9, 3, 3], colors=LIMB),
    dict(view="back", drawings=["hand-r1"], rect=[6, 8, 9, 6], colors=LIMB),
    dict(view="back", drawings=["hand-r2"], rect=[5, 4, 6, 3], colors=LIMB),
    dict(view="back", drawings=["hand-r2"], rect=[7, 7, 7, 3], colors=LIMB),
    # legs, above each foot
    dict(view="front", drawings=["foot-r"], rect=[12, 3, 9, 7], colors=LIMB),
    dict(view="back", drawings=["foot-r"], rect=[2, 5, 6, 5], colors=LIMB),
]
FLOODS = [
    dict(view="back", drawing="atama", seeds=[[11, 12]], through=[15], colors={15: "insect shell, spots"}),
    dict(view="back", drawing="atama-female", seeds=[[11, 12]], through=[15], colors={15: "insect shell, spots"}),
]
# the pink on top of the head, along the lit edge of the back and on the wing cases is the broad lit side the art
# paints (under 7% of the shell): left out of the row it stayed pink on a head gone dark with the sun behind
KEEP_TOP = ["insect shell"]
