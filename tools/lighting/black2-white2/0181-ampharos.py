# Ampharos: bare yellow skin (the wool is gone), a white belly, black bands on the ears, neck and tail, a white
# claw on each foot, a red orb on the forehead and one at the tail's tip. The tail's orb gives off light
# (Black 2/White 2: "The tip of its tail shines so brightly it can be used to send sea-navigation beacons to
# distant foreign shores"); no entry says the forehead's does. The painted art shades skin and belly flat and
# soft and puts a hard white highlight on both orbs only.
SOURCE = "sources/black2-white2/0181-ampharos.spu"
H = dict(finish=0.25, body=0.08)
MATERIALS = [
    # black line; the belly's dark gray edge, and the gray round the claw seen from behind
    dict(name="outline", shades=[10, 9], finish=0.1, body=0),
    # the yellow skin: its brown contour is its darkest shade (as on Pikachu and Electabuzz)
    dict(name="hide", shades=[5, 4, 3, 2], base=2, **H),
    # the white belly with its gray shading
    dict(name="hide, belly", shades=[8, 7, 1], base=2, **H),
    # the black bands on ears, neck and tail: drawn in the line's own black, gray where the art lights them
    dict(name="hide, black stripes", shades=[10, 9, 8, 7], base=0, **H),
    # the white claw on each foot; the palette's unused pale gray is its shade
    dict(name="claws and teeth", shades=[0, 1], base=1, finish=0.7, body=0.05),
    # the orb at the tail's tip: the light itself, with its painted white highlight
    dict(name="light organ", shades=[15, 14, 13, 12, 1], base=2, finish=0.5, body=0.5),
    # the orb on the forehead: the same body, not lit
    dict(name="orb, forehead", shades=[14, 13, 12, 1], base=1, finish=0.5, body=0.5),
    dict(name="eye (line art)", shades=[10, 9, 1], finish=0.9, body=0),
]
def to(name, colors): return {c: name for c in colors}
STRIPES, ORB = "hide, black stripes", "orb, forehead"
COLORS = {10: "outline", **to("hide", [5, 4, 3, 2]), **to("hide, belly", [8, 7, 1]), 9: STRIPES,
          **to("light organ", [15, 14, 13, 12])}
BANDS = to(STRIPES, [10, 9, 8, 7])
EYE = to("eye (line art)", [10, 9, 1])
RULES = [
    # ears, neck and tail: black wider than a line is band, a one-pixel stroke stays the drawn line
    dict(drawings=["head01", "neck01"], colors=BANDS, thin_all={10: "outline"}),
    dict(view="back", drawings=["tail01"], colors=BANDS, thin_all={10: "outline"}),
    # (front view: below its last band the tail's underside is drawn with a thick black line)
    dict(view="front", drawings=["tail01"], rect=[0, 0, 32, 23], colors=BANDS, thin_all={10: "outline"}),
    dict(drawings=["tail01"], colors={1: "light organ"}),
    # the forehead's orb
    dict(drawings=["head01"], colors=to(ORB, [14, 13, 12, 1])),
    # the eye: black round a white pupil (and a gray pixel seen from behind)
    dict(view="front", drawings=["head01"], rect=[13, 12, 3, 3], colors=to("eye (line art)", [10, 1])),
    dict(view="front", drawings=["head01-eyes-open"], rect=[10, 1, 3, 3], colors=to("eye (line art)", [10, 1])),
    dict(view="back", drawings=["head01"], rect=[17, 11, 3, 1], colors=EYE),
    dict(view="back", drawings=["head01-eyes-open"], rect=[9, 3, 3, 1], colors=EYE),
    # the belly's dark gray edge
    dict(drawings=["body01"], colors={9: "outline"}),
    # the claws
    dict(drawings=["*-leg01", "*-foot01"], colors={1: "claws and teeth", 9: "outline"}),
]
KEEP_TOP = ["light organ", ORB]
# Only the tail's orb gives off light; brightest at its white core.
GLOW = [
    dict(material="light organ", colors=[1], glow=255, intent="the tail's tip shines brightly: its white core"),
    dict(material="light organ", colors=[12], glow=230, intent="the orb's bright orange"),
    dict(material="light organ", colors=[13], glow=190, intent="the orb's red"),
    dict(material="light organ", colors=[14, 15], glow=120, intent="the orb's dark rim shines least"),
]
