# Lugia: a white sea guardian shaped like a bird, with hand-like wings, a pale blue belly, navy plates down the
# back and tail and a navy spike over each eye. No Pokédex entry describes a surface; the Silver Wing that calls
# it is "A strange, silvery feather that sparkles", so the covering is plumage. The painted art shades all of it
# softly with no highlight anywhere: matte, as on Articuno.
# Colors: 6 black; 5 the white's gray contour, then 4 3 2 1 its blues up to white; a 9 8 7 the belly blues
# (from behind a and 9 are also the back plates); f e d the navy plates and eye spikes; c b the mouth.
SOURCE = "sources/black2-white2/0249-lugia.spu"
FEATHERS = dict(finish=-0.2, body=0.05)
MATERIALS = [
    # black; the white's gray contour, and in the hands the gray lines between the fingers. The gray is
    # a long step below the white's blues: as the plumage's darkest shade the far tail, the legs and the whole
    # back went flat gray in the field and with the sun behind.
    dict(name="outline", shades=[6, 5], finish=0.1, body=0),
    # The white plumage is painted in broad flat zones: white (head, the wings' tops, from behind the tail), the
    # palest blue (the front of the body, the wings' undersides), the middle blue (the whole back from behind)
    # and the deepest (haunch, legs, far tail). Each zone is the same plumage with the shade it is painted in as
    # its base: as one row, whatever was painted below the base turned from the sun and fell to dark slate in
    # the field (haunch, legs, far tail, then a whole wing), and with a base below white the white went pale
    # blue under the studio lamp.
    dict(name="feathers", shades=[2, 1], base=1, **FEATHERS),
    dict(name="feathers, palest blue", shades=[3, 2, 1], base=1, **FEATHERS),
    dict(name="feathers, middle blue", shades=[4, 3, 2], base=1, **FEATHERS),
    dict(name="feathers, deepest blue", shades=[4, 3], base=0, **FEATHERS),
    dict(name="feathers, belly", shades=[10, 9, 8, 7], base=2, **FEATHERS),
    # the navy plates of the back and tail and the spikes over the eyes: the same covering in another color
    dict(name="feathers, navy plates", shades=[15, 14, 13], base=0, **FEATHERS),
    # from behind the plates are painted in other blues
    dict(name="feathers, navy plates, seen from behind", shades=[10, 9, 14], base=0, **FEATHERS),
    dict(name="feathers, eye spikes, seen from behind", shades=[15, 9], base=1, **FEATHERS),
    dict(name="claws and teeth", shades=[2, 1], base=1, finish=0.7, body=0.05),
    dict(name="mouth", shades=[12, 11], base=1, finish=0.8, body=0),
    # gray drawn inside the white (folds of the thighs, the dither on the legs): tinted, never a crease
    dict(name="seams and wrinkles", shades=[], finish=0, body=0),
    dict(name="eye (line art)", shades=[6, 4, 1], finish=0.9, body=0),
]
INNER = "seams and wrinkles"
def to(name, colors): return {c: name for c in colors}
LINE, WHITE, BELLY, PLATE, PLATE_B, SPIKE_B, EYE = (
    "outline", "feathers", "feathers, belly", "feathers, navy plates", "feathers, navy plates, seen from behind",
    "feathers, eye spikes, seen from behind", "eye (line art)")
COLORS = {6: LINE, 5: LINE, 1: WHITE, 2: "feathers, palest blue", 3: "feathers, middle blue", 4: "feathers, deepest blue", **to(BELLY, [10, 9, 8, 7]), **to(PLATE, [15, 14, 13]),
          **to("mouth", [12, 11])}
# each zone can still climb to the next one's shade where it turns to the light
KEEP_TOP = ["feathers, palest blue", "feathers, middle blue"]
RULES = [
    dict(interior={5: ([4, 3, 2, 1], INNER)}),
    # (the hands: the gray lines between the fingers are creases, by COLORS; their paler ends, drawn in the
    # deepest blue, stay plumage: as line they stayed pale on a wing gone dark with the sun behind)
    # from behind: the plates along the back (the belly's edge shows lower down, in its own blues)
    dict(view="back", drawings=["body01"], rect=[0, 0, 48, 18], colors=to(PLATE_B, [10, 14])),
    dict(view="back", drawings=["tail03"], colors=to(PLATE_B, [10, 9])),
    dict(view="back", drawings=["head012*"], colors=to(SPIKE_B, [15, 9])),
    # front head: the two teeth of the lower jaw, then the eye (white, black pupil, pale lid edge)
    dict(view="front", drawings=["head012"], rect=[14, 32, 4, 1], colors={1: "claws and teeth"}),
    dict(view="front", drawings=["head012"], rect=[15, 20, 2, 5], colors=to(EYE, [1, 4, 6])),
    dict(view="front", drawings=["head012"], rect=[13, 24, 4, 2], colors=to(EYE, [1, 4])),
    dict(view="front", drawings=["head012-eyes-open"], rect=[8, 5, 2, 5], colors=to(EYE, [1, 4, 6])),
    dict(view="front", drawings=["head012-eyes-open"], rect=[6, 9, 4, 2], colors=to(EYE, [1, 4])),
]
