SPRITE = "black2-white2/0058-growlithe.spu"
# Growlithe: a puppy on four legs. Attack: it crouches, springs off its hind legs in a puff of dust, flies at
# the foe stretched out with its jaws wide open (a Bite), snaps them shut on it, and hops back. Hit: struck in
# the face, it yelps with its eyes squeezed shut and is knocked back onto its hind legs. Faint: its eyes shut,
# it sways, its legs buckle and it slumps with its head hanging, then it drops and lies knocked
# out cold: on its side, legs out limp, head flat on the ground, tongue lolling, eyes shut tight.
# The slumping and lying poses are whole-body drawings (POSES), drawn by tools/pose.py from the sprite itself
# and snapped to its pixels and colors; the moves into them use the art's own parts. Impact effects (a flash
# or a star where a blow lands) are the game engine's to draw, not the sprite's.


def art(x, y, text):
    """A picture written as hex digits (0-f), "." empty, top-left at (x, y) in the part's coordinates."""
    rows = [r for r in text.strip("\n").split("\n")]
    rows = [r.split()[0] if r.strip() else "" for r in rows]
    w = max(len(r) for r in rows)
    return dict(rows=[" ".join("." if c == "." else str(int(c, 16)) for c in r.ljust(w, ".")) for r in rows], x=x, y=y)


GROUPS = {
    # the whole Pokemon (effects stay where they were made: they follow no group)
    "whole": dict(front=[], back=[], pivot=dict(front=(4, -3), back=(0, -2))),
    # everything the legs carry
    "upper": dict(front=["karada", "atam", "munage", "o01"],
                  back=["karada1", "karada2a", "karada2b", "kata", "ke", "atama", "shippo", "r-asi1a", "p-u-foot-l1"],
                  pivot=dict(front=(4, -3), back=(0, -2)), parent="whole"),
    "head": dict(front=["atam"], back=["atama"], pivot=dict(front=(2, -24), back=(10, -26)), parent="upper"),
    "ruff": dict(front=["munage"], back=["ke"], pivot=dict(front=(-2, -20), back=(16, -22)), parent="upper"),
    "tail": dict(front=["o01"], back=["shippo"], pivot=dict(front=(17, -28), back=(-7, -23)), parent="upper"),
    # the lower legs stay on the floor and shorten as the body sinks
    "ffeet": dict(front=["asi01"], back=["r-asi2", "l-asi2"], pivot=dict(front=(-2, -3), back=(8, -6)), parent="whole"),
    "hfeet": dict(front=["asi02"], back=["r-asi1b", "p-u-foot-l2"], pivot=dict(front=(22, -9), back=(-10, -1)), parent="whole"),
}
# a whole-body pose squashes about the feet
PIVOT = dict(front=(7, -2), back=(-3, 0))

# the dust its hind feet kick up on take-off: its own, shown only during the Attack
PARTS = {"dust": dict(name="Dust", z=dict(front=1, back=1), at=dict(front=(27, -6), back=(-8, 1)))}

# the faint's whole-body poses: slumping (legs buckled, head hanging), then knocked out on its side, legs out
# limp, tongue lolling. The slump sits where its crest and head line up with the last pose before it
POSES = {
    "slump": dict(front="poses/0058-growlithe/slump-front.png", back="poses/0058-growlithe/slump-back.png",
                  at=dict(front=(1, 3), back=(0, 2))),
    "down": dict(front="poses/0058-growlithe/down-front.png", back="poses/0058-growlithe/down-back.png",
                 at=dict(front=(-2, 0), back=(2, 0))),
}

DRAWINGS = {
    # the front legs stretched out ahead in the leap
    "asi01-leap": dict(front=art(-19, -16, """
.................dddddddddddd...
...............dddddddddddddddd.
.............eddddddddddddcccddd
............fddddddddddddcccccdd
.......ffffeeddddddddddddccccdef
...fffffffffffddddddddffccd3fff.
.f2eddddddeffffdddddf3333ffff...
f2eddddddddeff..fdddf3333fdf....
fffeedddddff...fccd3333ffdf.....
..ffffffff....fcdd333ffddf......
.............fcdddddddddf.......
...........ffcddddddddf.........
.........f1eeddeedddf...........
........f1ff11ffddf.............
.........fff..fff...............
""")),
    # the hind leg stretched out behind in the leap
    "asi02-leap": dict(front=art(-6, -16, """
ddddddef..............
ddddddddef............
dddddddfffe...........
ddddddffffef..........
ddddddefffedf.........
edddddddeffddff.......
fddddddddeffddfff.....
.fddddddddeefddeff....
..ffdddddddddddddef...
....ffeddddddddddddf..
.......ffeedddddddddf.
..........fffedededddf
.............fdfdfddf.
..............ffffff..
""")),
    # the eye squeezed shut against the blow (over the yelping head)
    "atam-2-eyes-squeeze": dict(front=art(-8, -12, """
bbbbbccc
bbbbbffc
bbcffccc
cffcccdc
cccffccc
ecccffcc
78aaaaac
7777777f
""")),
    # jaws wide open for the bite: the lower jaw swung right down, both fangs bared
    "atam-bite": dict(front=art(-16, -23, """
............99a...........
.........99977a..aaa......
.......9977777aaa77f......
......977777777777f.......
.....a777777777778f.......
.....a77777777778aaa......
....a777777777888888a.....
....a77777788888888fff....
...ea7777888afff8eebbbf...
..eba7778affccddeccdeebf..
.ebaea78fccccccecceaaaecf.
.ebafbafbbbccccdceaaaaacf.
ecafbbbbbbbbccccceaaaaaecf
ecafbbbbbbbffecccdaaa99ecf
ecfccbbbbcf312ccccea999ecf
.efccccccf1f31ccccce99eccf
..fffeedceff312cccccccccf.
.f1fff77efff312cccceffff..
a7fff77778aaaaaccccddde...
a77777777777777fccddddd...
a777777777777778fddddd....
.a8aaaa877777788faaddd....
..f166666ff78a88888fd.....
..f2555556ff88888fa.......
..f55555556f8888888.......
...f5544456f888888........
...f5444445f888888........
....f14444f88888888.......
....f8ff1f888888888fa.....
....a87778888888afff......
.....a8888aaffff..........
......ffff................
""")),
    # the eye squeezed shut against the blow
    "atam-eyes-squeeze": dict(front=art(-8, -11, """
bbbbbccc
bbbbbffc
bbcffccc
cffcccdc
cccffccc
ecccffcc
78aaaaac
7777777f
""")),
    # dust kicked up as the hind feet push off: a puff, a cloud, wisps
    "fx-dust-1": dict(front=art(-3, -5, """
..2112.
.212222
2222229
.29299.
"""),
        back=dict(copy=("fx-dust-1", "front"), mirror="horizontal")),
    "fx-dust-2": dict(front=art(-6, -7, """
.....211....
...2211122..
..221111222.
.2221122222.
222222222229
.22292222299
..999.9999..
"""),
        back=dict(copy=("fx-dust-2", "front"), mirror="horizontal")),
    "fx-dust-3": dict(front=art(-6, -8, """
.21.......21.
2112.....2112
.22.......22.
....212......
...22122.....
....9299.....
"""),
        back=dict(copy=("fx-dust-3", "front"), mirror="horizontal")),
    # the near front leg reaching ahead in the leap
    "karada2b-leap": dict(back=art(-6, -5, """
........de.........
....ddddde.........
ddddddddddde.......
edddddddddddde.....
.eddddddddddddf....
..eddddddddddddf...
...edddddddddddcf..
....fddddddddddccf.
.....fdddddddddccf.
......ffddddddddcc3
........ffdddddc13.
..........fffffff..
""")),
    # the head from behind with the jaws wide open: the lower jaw drops clear of the cheek, a fang shows
    "l-asi2-bite": dict(back=art(-8, -19, """
............aa..........
........aa..f7a.........
........f7aaf77a........
......faf777af7a........
....aaf7a7777777a.......
....f77777777777a.......
.....fa7777799777a......
...aa779779999997a......
..a777999999eeeee7a.....
.ecfff9999eedddddee.....
.ecceca99edddddeecce....
ecceca99fdddddeccccce...
ececca9fddddddddddcce...
edeccafddddddddddddcf...
efcccccdddddddddddddf...
.fdcccdddddddddddddfaa..
..dddddddddddedddddf77ff
..dddddddddddfddddf9777a
....ddddddddddfddfe9977a
.....ddddddddddffde9f1ff
......ddddddddddde6655f.
.......ddddddddddf9555f.
.......dddddddddf99999f.
........dddddddf99999f..
.........dddffffffff....
""")),
    # the far front leg reaching ahead in the leap
    "p-u-foot-l1-2-leap": dict(back=art(-5, -9, """
..ddddde.......
edddddddde.....
eddddddddde....
.eddddddddde...
..edddddddddf..
...eddddddddf..
....edddddddf..
.....fddddddef.
......fdddddddf
.......ffddddef
.........ffff..
""")),
    # the far hind leg stretched out behind in the leap
    "p-u-foot-l1-leap": dict(back=art(-21, -9, """
....................eddd.
...................eddddd
...................eddddd
...................eddddd
..................edddddd
..................edddddd
................eddddddd.
...............eddddddd..
..............eddddddd...
............edddddddd....
...........ffddddddd.....
..........fffddddddf.....
........eddeeddddf.......
.......ffedddddf.........
.....effffdddf...........
....edefddddf............
...eddddddf..............
..fddddddf...............
.fddddddf................
.fddddddf................
fddddddf.................
ffdddef..................
.ffff....................
""")),
    # the near hind leg stretched out behind in the leap
    "r-asi1a-leap": dict(back=art(-17, -8, """
...........ddddddd......
..........ddddddddddd...
.........dddddddddddddd.
.........eddddddddddddd.
.........eddddddddddddde
..........edddddddddddde
..........edddddddddddde
.........effeddddddddf..
.........fffffddddddf...
........ffffffedddf.....
.......fddeffffddf......
.....edddddefddf........
....fffedddddf..........
...fffffedddf...........
...fdeffeddf............
..fdddddddf.............
..fdddddddf.............
.fddddddce..............
.fdddddcce..............
fddddddcf...............
ffddddf.................
.ffff...................
""")),
}

# The new pixels are lit like the drawings they stand in for (tools/lighting/black2-white2/0058-growlithe.py):
# the same rules, named for the new drawings; the dust is a matte puff.
def to(name, colors): return {c: name for c in colors}
MUZZLE, STRIPES = "short fur, muzzle", "short fur, stripes"
EYE = to("eye (line art)", [15, 3, 2, 1])
NOSE = to("nose", [15, 2, 1])
TUFTS = {10: ([7, 8, 9, 15], "outline")}
LIGHTING = dict(
    MATERIALS=[dict(name="dust", shades=[9, 2, 1], base=1, finish=-0.6, body=0.05)],
    RULES=[
        # the head redrawn with its jaws open: muzzle, mouth line, inside of the ear, eye and nose where the head's own are
        dict(view="front", drawings=["atam-bite"], rect=[0, 19, 32, 16], colors=to(MUZZLE, [10, 9, 8, 7])),
        dict(view="front", drawings=["atam-bite"], interior=TUFTS),
        dict(view="front", drawings=["atam-bite"], rect=[20, 11, 7, 7], colors=to("short fur, ear inside", [10, 9])),
        dict(view="front", drawings=["atam-bite"], rect=[13, 15, 6, 5], colors=EYE),
        dict(view="front", drawings=["atam-bite"], rect=[5, 18, 5, 3], colors={15: "nose", 1: "nose"}),
        # legs stretched out in the leap keep their stripes
        dict(drawings=["asi01-leap", "asi02-leap", "r-asi1a-leap", "p-u-foot-l1-leap"], colors={15: STRIPES}, thin_all={15: "outline"}),
        dict(view="back", drawings=["karada2b-leap"], colors={3: "claws and teeth"}),
        # long fur in clumps
        dict(drawings=["l-asi2-bite"], interior=TUFTS),
        # the dust
        dict(drawings=["fx-dust-*"], colors={9: "dust", 2: "dust", 1: "dust"}),
        # the drawn poses (rect: the PNG's own pixels). Black wider than a line is stripe, one-pixel strokes the
        # drawn line; a dark stroke inside the cream is a line between clumps of fur
        dict(drawings=["pose-*"], colors={15: STRIPES}, thin_all={15: "outline"}),
        # the cream of the jaw is the muzzle (the crest, ruff and tail stay long fur)
        dict(view="front", drawings=["pose-slump*"], rect=[0, 18, 18, 9], colors=to(MUZZLE, [10, 9, 8, 7])),
        dict(view="front", drawings=["pose-down*"], rect=[2, 18, 14, 6], colors=to(MUZZLE, [10, 9, 8, 7])),
        dict(drawings=["pose-*"], interior=TUFTS),
        # the shut eye's olive lid line, the tan inside of the ears, the nose with its glint, the claws (the lolling
        # tongue is drawn in the mouth's own red: the mouth)
        dict(view="front", drawings=["pose-slump*"], rect=[2, 12, 7, 5], colors={10: "outline"}),
        dict(view="front", drawings=["pose-slump*"], rect=[19, 12, 5, 6], colors=to("short fur, ear inside", [10, 9])),
        dict(view="front", drawings=["pose-down*"], rect=[18, 9, 5, 6], colors=to("short fur, ear inside", [10, 9])),
        dict(view="front", drawings=["pose-down*"], rect=[2, 11, 3, 4], colors=to("short fur, ear inside", [10, 9])),
        dict(view="back", drawings=["pose-down*"], rect=[36, 13, 6, 4], colors=to("short fur, ear inside", [10, 9])),
        dict(view="front", drawings=["pose-slump*"], rect=[1, 19, 5, 4], colors=NOSE),
        dict(view="front", drawings=["pose-down*"], rect=[3, 19, 5, 3], colors={**NOSE, 3: "nose"}),
        dict(view="back", drawings=["pose-down*"], rect=[52, 23, 4, 2], colors={15: "nose", 3: "nose"}),
        dict(view="back", drawings=["pose-slump*"], rect=[51, 35, 3, 3], colors={3: "claws and teeth"}),
        dict(view="back", drawings=["pose-down*"], rect=[52, 31, 3, 2], colors={3: "claws and teeth"}),
    ])

SWAPS = {
    "mouth": dict(front=("atam", {"shut": "atam", "open": "atam-2", "bite": "atam-bite"}),
                  back=("atama", {"shut": "l-asi2", "open": "l-asi2-2", "bite": "l-asi2-bite"})),
    "eyes": dict(front=("atam-overlay", {"open": "atam-eyes-open", "closed": "atam-eyes-closed",
                                         "bark": "atam-2-eyes-open", "bark-closed": "atam-2-eyes-closed",
                                         "squeeze": "atam-eyes-squeeze", "bark-squeeze": "atam-2-eyes-squeeze"})),
    # the legs: standing or stretched out in the leap (a whole leg drawn on its upper part, the foot hidden)
    "fore": dict(front=("asi01", {"stand": "asi01", "reach": "asi01-leap"}),
                 back=("r-asi2", {"stand": "karada2b", "reach": "karada2b-leap"})),
    "fore2": dict(back=("l-asi2", {"stand": "p-u-foot-l1-2", "reach": "p-u-foot-l1-2-leap"})),
    "hind": dict(front=("asi02", {"stand": "asi02", "push": "asi02-leap"}),
                 back=("r-asi1a", {"stand": "r-asi1a", "push": "r-asi1a-leap"})),
    "hind2": dict(back=("r-asi1b", {"stand": "r-asi1b", "push": None})),
    "hind3": dict(back=("p-u-foot-l1", {"stand": "p-u-foot-l1", "push": "p-u-foot-l1-leap"})),
    "hind4": dict(back=("p-u-foot-l2", {"stand": "p-u-foot-l2", "push": None})),
    "dust": dict(front=("dust", {"none": None, "1": "fx-dust-1", "2": "fx-dust-2", "3": "fx-dust-3"}),
                 back=("dust", {"none": None, "1": "fx-dust-1", "2": "fx-dust-2", "3": "fx-dust-3"})),
}


def sink(d, **more):
    """The body lowered d pixels on bending legs."""
    s = max(0.4, 1 - d / 12)
    return {"upper": dict(d=d, **more), "ffeet": dict(sy=s), "hfeet": dict(sy=s)}
def head(f=0, d=0): return {"head": dict(f=f, d=d), "ruff": dict(f=f * 0.5, d=d * 0.5)}
def tail(a): return {"tail": dict(turn=a)}
def whole(f=0, d=0): return {"whole": dict(f=f, d=d)}
# a whole-body pose, moved along the line to the foe (the back view travels less, to stay in its frame)
def body(name, f=0, d=0, sx=1.0, sy=1.0, back_share=0.6):
    return {"body": name, "all": dict(front=dict(f=f, d=d, sx=sx, sy=sy), back=dict(f=round(f * back_share), d=d, sx=sx, sy=sy))}
REST = {}
SHUT = {"eyes": "closed"}
BARK = {"mouth": "open", "eyes": "bark"}
YELP = {"mouth": "open", "eyes": "bark-squeeze"}
SQUEEZE = {"eyes": "squeeze"}
BITE = {"mouth": "bite", "eyes": "bark"}
STRETCHED = {"fore": "reach", "fore2": "reach", "hind": "push", "hind2": "push", "hind3": "push", "hind4": "push"}
PUSH = {"hind": "push", "hind2": "push", "hind3": "push", "hind4": "push"}

MOVES = {
    "Attack": dict(length=47, what="crouches, springs off its hind legs in a puff of dust, flies at the foe with its jaws wide open, bites, and hops back", poses=[
        (0, REST),
        (3, {**sink(2), **whole(-1), **tail(8)}),
        (7, {**sink(4), **whole(-3), **head(-1, 1), **tail(16)}),
        (13, {**whole(2, -3), **PUSH, "fore": "reach", "fore2": "reach", **BARK, **tail(4), "dust": "1",
              "hfeet": dict(front=dict(y=3), back=dict(y=2))}),
        (16, {**whole(9, -8), **STRETCHED, **BITE, **head(1, 0), **tail(-14), "dust": "2"}),
        (20, {**whole(15, -4), **STRETCHED, **BITE, **head(2, 0), **tail(-22), "dust": "3"}),
        (23, {**sink(2), **whole(16), **head(1, 1), **tail(-8)}),
        (29, {**sink(1), **whole(15), **head(2, 2), **tail(-4)}),
        (34, {**whole(7, -4), **tail(8)}),
        (39, {**sink(2), **whole(1), **tail(4)}),
        (43, REST)]),
    "Hit": dict(length=28, what="struck in the face: it yelps with its eyes squeezed shut and is knocked back, front paws off the floor, then steadies", poses=[
        (0, REST),
        (2, {**whole(-3), **head(-2, -2), **YELP, **tail(16)}),
        (5, {**sink(2), **whole(-7), **head(-3, -3), **YELP, **tail(26), "ffeet": dict(y=-2)}),
        (9, {**sink(1), **whole(-6), **head(-2, -1), **SQUEEZE, **tail(18)}),
        (14, {**sink(2), **whole(-5), **head(-1, -1), **SHUT, **tail(12)}),
        (19, {**whole(-2), **tail(4)}),
        (23, REST)]),
    "Faint": dict(length=66, what="its eyes shut, it sways, its legs buckle and it slumps with its head hanging, then it drops onto its side, knocked out, tongue lolling", poses=[
        (0, REST),
        (4, {**SHUT, **head(0, 1), **tail(-4)}),
        (9, {**whole(-2), **head(-1, 1), **SHUT, **tail(-8)}),
        (14, {**whole(1), **sink(1), **head(1, 2), **SHUT, **tail(-16)}),
        (19, {**sink(2), **head(1, 2), **SHUT, **tail(-28)}),
        (23, body("slump", sx=1.02, sy=0.97)),
        (29, body("slump", f=1, d=1, sx=1.04, sy=0.93)),
        (33, body("down", f=2, sx=1.05, sy=0.86)),
        (36, body("down", f=2, d=-1)),
        (39, body("down", f=2, sx=1.02, sy=0.96)),
        (42, body("down", f=2))]),
}
