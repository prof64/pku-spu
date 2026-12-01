# Examples

Every picture here is a move's key frames, front view above and back view below, lit in the field.

## Approved

The owner, on all six: "These are all fantastic. This is the level of quality I want."

| Picture | What it shows |
|---|---|
| [approved-pikachu-attack.png](approved-pikachu-attack.png) | Quick Attack: crouches with its cheeks crackling, drops onto all fours (a drawn pose) and dashes in, hops back up |
| [approved-pikachu-faint.png](approved-pikachu-faint.png) | eyes shut, sways, slumps (drawn), falls flat on its belly (drawn) |
| [approved-charmander-attack.png](approved-charmander-attack.png) | Ember: rears back, opens its mouth wide, a glowing burst of flame |
| [approved-charmander-faint.png](approved-charmander-faint.png) | slumps with its head hanging, lies flat; the tail flame keeps flickering, low |
| [approved-growlithe-attack.png](approved-growlithe-attack.png) | springs off in a puff of dust, leaps with its jaws wide open, bites, hops back |
| [approved-growlithe-faint.png](approved-growlithe-faint.png) | legs buckle, slumps, collapses with its tongue out |

Their motion files are `tools/motion/black2-white2/0025-pikachu.py`, `0004-charmander.py` and
`0058-growlithe.py`; their pose drawings and prompts are in `tools/motion/black2-white2/poses/<id>/`.
One fix came with the approval: "Pikachu's ass crack is a little too pronounced" (a crease on its rump in
the back view's dash, softened by hand before filing).

Then all six animations (Attack, Special, Hit, Faint, Sleep): Pikachu (Special: charges up with its cheeks
crackling, then throws its arms wide; Sleep: curled up) and Gengar (Special: hands together, then a thrust;
Faint: tongue lolling; Sleep: chin on its arms) were approved. Their motion files and poses are filed the
same way.

## Rejected

| Picture | What the owner said | Why |
|---|---|---|
| [rejected-pikachu-attack-hand-drawn.png](rejected-pikachu-attack-hand-drawn.png) | "The attack animation is bad, Pikachu looks very strange." | the all-fours body drawn by hand, pixel by pixel |
| [rejected-charmander-faint-hand-drawn.png](rejected-charmander-faint-hand-drawn.png) | "Faint animation is weird." | a hand-drawn lying body |
| [rejected-pikachu-faint-tipped-over.png](rejected-pikachu-faint-tipped-over.png) | "the fainting could be more convincing" | the standing pose turned onto its side, rigid |

Sent back in the round that added Special and Sleep: a Bulbasaur whose drawn Special and Sleep poses
"look different" from it, and that smiled in its Hit; a Pidgeot whose Sleep "makes it look a little
fatter"; a Gyarados Special that cut "too quickly between the two poses"; and Pikachu's first Sleep, which
"looks like he's flying" because its tail was drawn under it.

Before those, moves that only moved the art's own parts were "not ambitious enough" for sprites like
Pikachu, though fine for others: the approved Charizard, Arbok and Magnemite collapse onto the ground
with every part following, which needs no drawing.

Lighting has its own approved examples: every file in `tools/lighting/black2-white2/` was approved
(start with `0008-wartortle.py` and `0003-venusaur.py`).
