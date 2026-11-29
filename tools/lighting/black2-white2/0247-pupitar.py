# Pupitar, the "Hard Shell Pokémon": one blue-gray shell all over (the spiked head mask, the ringed body, the
# two nubs), and the eyes deep in their black sockets.
SOURCE = "sources/black2-white2/0247-pupitar.spu"
SHELL = [5, 4, 3]
MATERIALS = [
    # black: the silhouette, the eye sockets, the gaps under the spikes
    dict(name="outline", shades=[15], finish=0.1, body=0),
    # the shell ("Its shell is as hard as sheet rock", Gold; "its solid shell", Crystal): dull and hard, the
    # art paints it flat with soft broad pale streaks and no highlight. The dark blue (5) is its contour on the
    # lit side, its shadow side from behind, and the grooves between the body's rings and along the plates'
    # edges (as creases in the outline row they stayed blue on a body gone dark with the sun behind); base is
    # the mid blue (4), most of the body and of the back view
    dict(name="hard shell", shades=SHELL, base=1, finish=0.2, body=0),
    # the pale band (2) along the top of the long spike and down the lit edges of the crest: the same shell at
    # its most lit, in its own row so it darkens with the head (as Rhyhorn's edge light and Onix's snout)
    dict(name="hard shell, edge light", shades=SHELL + [2], base=1, finish=0.2, body=0),
    # white, the gray ring around it, the red pupil; shut, the lid lines drawn in gray and dark blue on the black
    dict(name="eye (line art)", shades=[5, 10, 7, 9, 1], finish=0.9, body=0),
]
def to(name, colors): return {c: name for c in colors}
EYE = to("eye (line art)", [1, 7, 9, 10])
COLORS = {15: "outline", **to("hard shell", SHELL), 2: "hard shell, edge light", **EYE}
RULES = [
    # the shut eye: the lid lines inside the socket
    dict(view="front", drawings=["head01-eyes-closed"], rect=[13, 8, 6, 2], colors={5: "eye (line art)"}),
]
