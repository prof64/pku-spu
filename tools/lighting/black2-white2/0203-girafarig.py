# Girafarig: a giraffe's sleek coat, yellow in front and dark brown behind, with brown spots on the yellow
# and yellow patches on the brown; a white blaze down the face and two white knobbed horns; a pink muzzle,
# pink ear insides and a row of pink spikes down the neck and back; gray hooves; and a tail that ends in a
# small brown head with a yellow eye and white teeth ("The head on its tail contains a small brain", Black 2/
# White 2). The painted art shades every part flat and soft, with no highlight anywhere: all of it is matte.
SOURCE = "sources/black2-white2/0203-girafarig.spu"
# Palette: 1 2 pinks; 3 4 5 6 the yellow coat (3 its contour); 7 8 9 10 browns (7 also the dark line drawn
# round the yellow parts); 11 12 slate (hooves, the white's contour, the pupils); 13 pale blue-gray, 14 white
# (blaze, horns, teeth, eyes); 15 black. The unused first color is a blue.
SHORT = dict(finish=-0.2, body=0.05)
YELLOW, BROWN, WHITE, PINK = [3, 4, 5, 6], [7, 8, 9, 10], [12, 13, 14], [1, 2]
MATERIALS = [
    # black; the dark brown line drawn round the yellow head, neck and forelegs, between the neck and the
    # spikes and between one spike and the next (as the yellow's darkest shade it would be a jump of four
    # steps); and the slate line round the white blaze and horns: as the white's darkest shade it went
    # black in the field and was lit away under the lamp, leaving the horns without an edge (the pale-coat
    # rule in docs/materials.md)
    dict(name="outline", shades=[15, 7, 8, 9, 10, 11], finish=0.1, body=0),
    # the yellow coat, and the yellow patches on the brown hindquarters. The front view paints it in 6,
    # the back view in 4. Base is the step between: with 6 the forelegs went olive in the field
    dict(name="short fur", shades=YELLOW, base=2, **SHORT),
    # from behind the whole coat is painted in 4: with the front's base the neck and chest went olive in
    # the field, so the back view has its own row (as Togetic)
    dict(name="short fur, seen from behind", shades=YELLOW, base=1, **SHORT),
    # the brown hindquarters, hind legs, tail and tail head, and the brown spots on the yellow: one coat
    # in a second color (as Furret's bands). Both views paint it in 8
    dict(name="short fur, brown", shades=BROWN, base=1, **SHORT),
    # the white blaze down the face and the two horns that rise from it (a giraffe's are covered in the
    # coat; the art paints them flat, with no highlight)
    dict(name="short fur, white", shades=WHITE, base=2, **SHORT),
    dict(name="short fur, ear insides", shades=PINK, base=1, **SHORT),
    # the bare pink muzzle: painted flat (as Tauros's)
    dict(name="hide, muzzle", shades=PINK, base=1, finish=0.25, body=0.08),
    # the pink spikes down the neck and back: flat pink with a darker base, no highlight (as the crests
    # of the Totodile line)
    dict(name="spines", shades=PINK, base=1, finish=0.4, body=0),
    # hooves: hard horn, painted in flat planes with no highlight (as Tauros's)
    dict(name="hooves", shades=[11, 12], base=0, finish=0.4, body=0),
    # the tail head's teeth: white, with the pale blue-gray as their shade
    dict(name="claws and teeth", shades=[13, 14], base=1, finish=0.7, body=0.05),
    # the eye: white, its gray shade, the slate iris, the black pupil, its dark brown lash line; and the
    # tail head's eye: yellow with a slate and black pupil and a white catchlight
    dict(name="eye (line art)", shades=[15, 11, 7, 10, 13, 14, 5, 6], finish=0.9, body=0),
]
def to(name, colors): return {c: name for c in colors}
LINE, EYE, FUR_W = "outline", "eye (line art)", "short fur, white"
COLORS = {15: LINE, **to("short fur", YELLOW), **to("short fur, brown", BROWN), **to(FUR_W, [13, 14]),
          **to("hooves", [11, 12]), **to("spines", PINK)}
def rects(view, drawings, colors, *boxes): return [dict(view=view, drawings=drawings, rect=list(b), colors=colors) for b in boxes]
FRONT_EYE = to(EYE, [7, 10, 15, 11, 14, 13])
BACK_EYE = to(EYE, [7, 10, 15, 14, 13])
TAIL_EYE = to(EYE, [5, 6, 11, 14, 15])
RULES = [
    dict(view="back", colors=to("short fur, seen from behind", YELLOW)),
    # the head: the white's shade and its slate line; the browns are the line round the yellow (ears, jaw,
    # brow, the lid of the shut eye); the pink is the muzzle
    dict(drawings=["head*"], colors={12: FUR_W, **to(LINE, [7, 8, 10, 11]), **to("hide, muzzle", PINK)}),
    dict(view="front", drawings=["head"], rect=[21, 13, 5, 5], colors=to("short fur, ear insides", PINK)),
    dict(view="back", drawings=["head1"], rect=[18, 12, 5, 3], colors=to("short fur, ear insides", PINK)),
    # the eye, on the strip that lies over the head and on the head under it
    *rects("front", ["head-eyes-open"], FRONT_EYE, [3, 1, 2, 1], [2, 2, 4, 1], [1, 3, 5, 1], [1, 4, 4, 1], [1, 5, 4, 1], [1, 6, 4, 1]),
    *rects("front", ["head"], FRONT_EYE, [16, 16, 2, 1], [15, 17, 4, 1], [14, 18, 5, 1], [14, 19, 4, 1], [14, 20, 4, 1], [14, 21, 4, 1]),
    *rects("back", ["head1-eyes-open"], BACK_EYE, [3, 1, 1, 1], [3, 2, 2, 1], [2, 3, 3, 1], [2, 4, 3, 1], [3, 5, 2, 1], [3, 6, 2, 1]),
    *rects("back", ["head1"], BACK_EYE, [20, 16, 1, 1], [20, 17, 2, 1], [19, 18, 3, 1], [19, 19, 3, 1], [20, 20, 2, 1], [20, 21, 2, 1]),
    # the neck: its dark contour, and the line between it and the spikes and between the spikes
    dict(drawings=["neck", "neck1"], colors=to(LINE, [7, 9])),
    *rects("front", ["neck"], {8: LINE}, [13, 3, 1, 3], [14, 6, 1, 1], [15, 5, 1, 1], [16, 9, 1, 1], [15, 10, 1, 1], [17, 15, 1, 1]),
    *rects("back", ["neck1"], {8: LINE}, [9, 11, 1, 1], [7, 16, 1, 1]),
    # the body, front: the lines between the back and the spikes and under the yellow belly
    dict(view="front", drawings=["body", "body-female"], colors={7: LINE}),
    dict(view="front", drawings=["body", "body-female"], rect=[14, 2, 1, 1], colors={8: LINE}),
    # the body, back: the contour of the yellow chest (the brown haunch keeps its own)
    dict(view="back", drawings=["body1", "body1-female"], rect=[26, 0, 14, 32], colors=to(LINE, [7, 9])),
    # the yellow forelegs: their dark contour
    dict(drawings=["leg-f*", "foot-f*"], colors=to(LINE, [7, 8])),
    # the tail head: teeth, and the eye
    dict(drawings=["tail-head*", "tail-b1*"], colors=to("claws and teeth", [13, 14])),
    dict(view="front", drawings=["tail-head"], rect=[7, 4, 4, 5], colors=TAIL_EYE),
    dict(view="front", drawings=["tail-head-2"], rect=[7, 3, 4, 5], colors=TAIL_EYE),
    dict(view="back", drawings=["tail-b1"], rect=[12, 7, 4, 5], colors=TAIL_EYE),
    dict(view="back", drawings=["tail-b1-2"], rect=[12, 6, 4, 5], colors=TAIL_EYE),
]
