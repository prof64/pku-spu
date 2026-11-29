# Gligar: plain bare skin all over (Hide, as Crobat and Aerodactyl), a thin blue wing membrane from arm to
# leg (pink on its outer side, seen from behind), a thick barb at the end of the tail, a long tongue hanging
# out, two fangs. The painted art shades all of the pink softly, pincers and claws included: matte.
SOURCE = "sources/black2-white2/0207-gligar.spu"
PINK, BLUE = [3, 4, 5, 7], [9, 10, 11]
MATERIALS = [
    # black, and the slate line round the fangs
    dict(name="outline", shades=[14, 1], finish=0.1, body=0),
    # head, ears, body, arms and pincers, legs and clawed feet, the tail's segments, the lower jaw, the pink
    # finger at each wing's tip; the maroon is its contour on the lit side
    dict(name="hide", shades=PINK, base=2, finish=0.25, body=0.08),
    # the barb at the end of the tail (bulb and point), in the hide's own pink; smaller on the female. The
    # trace of body a claw has: fully solid, the bulb went near black with the sun behind, darker than the tail
    dict(name="spines, stinger", shades=PINK, base=1, finish=0.4, body=0.05),
    # the thin blue skin of the wings, seen from the front; its dark blue is its drawn edge and folds
    dict(name="wing membrane", shades=BLUE, base=1, finish=0.3, body=0.3),
    # the wings seen from behind: two pink sheets that meet down the middle of the back and cover the lower
    # body, with only the top of the body drawn over them. No more light through than the hide: at
    # Aerodactyl's 0.2 the sheets lit up with the sun behind and left the body's top as a dark half disc
    # with a flat lower edge
    dict(name="wing membrane, outer side", shades=[3, 4, 5], base=2, finish=0.3, body=0.08),
    # the tongue: big and painted with soft shading, so below the mouth's 0.8 (as Lickitung's)
    dict(name="tongue", shades=[3, 12, 13], base=1, finish=0.5, body=0),
    # the two fangs: white and the palette's light gray
    dict(name="claws and teeth", shades=[2, 15], base=0, finish=0.7, body=0.05),
    # white, its gray, the slate rim and pupil, the black pupil and brow; shut, the lid's line
    dict(name="eye (line art)", shades=[14, 3, 1, 2, 15], finish=0.9, body=0),
]
def to(name, colors): return {c: name for c in colors}
COLORS = {14: "outline", **to("hide", PINK), **to("wing membrane", BLUE), **to("tongue", [12, 13]),
          **to("eye (line art)", [1, 2, 15])}
STING = to("spines, stinger", PINK)
PUPIL = {14: "eye (line art)"}
FANG = {2: "claws and teeth", 15: "claws and teeth", 1: "outline"}
RULES = [
    dict(view="back", drawings=["r-parts01", "l-parts01"], colors=to("wing membrane, outer side", [3, 4, 5])),
    dict(drawings=["ton01"], colors={3: "tongue"}),
    # the barb: front, the right-hand bulb and its point
    dict(view="front", drawings=["tail01", "tail01-female"], rect=[16, 3, 16, 11], colors=STING),
    # back, the big bulb at the left and its point (the lines of black and maroon part it from the next segment)
    dict(view="back", drawings=["tail01"], rect=[4, 7, 15, 15], colors=STING),
    dict(view="back", drawings=["tail01"], rect=[19, 9, 1, 13], colors=STING),
    dict(view="back", drawings=["tail01-female"], rect=[7, 8, 11, 14], colors=STING),
    dict(view="back", drawings=["tail01-female"], rect=[18, 9, 2, 13], colors=STING),
    dict(view="back", drawings=["tail01", "tail01-female"], rect=[20, 10, 1, 12], colors=STING),
    dict(view="back", drawings=["tail01", "tail01-female"], rect=[21, 10, 1, 7], colors=STING),
    # eyes: the black pupil and brow of each
    dict(view="front", drawings=["head01"], rect=[6, 23, 5, 5], colors=PUPIL),
    dict(view="front", drawings=["head01"], rect=[17, 21, 6, 6], colors=PUPIL),
    dict(drawings=["head01-eyes-open"], rect=[2, 7, 5, 5], colors=PUPIL),
    dict(drawings=["head01-eyes-open"], rect=[13, 5, 6, 6], colors=PUPIL),
    # shut: the lid's line (black, a maroon pixel at its end)
    dict(drawings=["head01-eyes-closed"], rect=[2, 9, 5, 3], colors={14: "eye (line art)", 3: "eye (line art)"}),
    dict(drawings=["head01-eyes-closed"], rect=[14, 9, 5, 2], colors={14: "eye (line art)", 3: "eye (line art)"}),
    # the fangs under the lip
    dict(view="front", drawings=["head01"], rect=[8, 30, 3, 2], colors=FANG),
    dict(view="front", drawings=["head01"], rect=[18, 28, 4, 3], colors=FANG),
]
# the palest pink is the broad lit side of the head, ears and pincers: shading, not a glint
KEEP_TOP = ["hide", "spines, stinger"]
