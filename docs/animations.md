# Animations

Every sprite in the library has the same animations, so a game, Smeargle or any renderer can play any
sprite the same way. Each is in both views, on the same ticks.

| Animation (id) | A game plays it | Plays |
| --- | --- | --- |
| Idle (`idle`) | while the Pokémon is in battle | loops; the game's own animation |
| Attack (`attack`) | for a physical move | from rest back to rest |
| Special (`special`) | for a special move, and a status move | from rest back to rest |
| Hit (`hit`) | when it takes damage | from rest back to rest |
| Faint (`faint`) | when it faints | from rest; holds its last pose |
| Sleep (`sleep`) | while it is asleep | loops |
| Fall Asleep (`fall-asleep`) | when it falls asleep, before Sleep | from rest to Sleep's first frame |
| Wake Up (`wake-up`) | when it wakes up, after Sleep | from Sleep's first frame back to rest |

- **Attack** is the species' own strike: a bite, a punch, a charge, a dive, drawn where the art has no
  such pose (Pikachu drops onto all fours to dash in).
- **Special** is the species gathering and releasing power from where its moves come from (the mouth,
  the cheeks, a horn, the hands, the wings), braced against the recoil, without the beam or projectile.
- **Hit** is a flinch: eyes squeezed shut, knocked back, back to rest.
- **Faint** is a real collapse: the knees give, it slumps, and it lies limp on the ground, eyes shut.
- **Sleep** is the Pokémon asleep as its kind sleeps (curled up, lying down, a bird with its head
  tucked in, a floater sunk low), eyes shut, breathing slowly.

## How the animations connect

Idle is the hub. Every animation starts on the Idle's first frame (its rest pose), and the moves end on it,
so a game can go from any animation to any other through Idle without a jump and without blending: when a
move ends, it is back at rest and Idle carries on; the next one starts from rest.

Two animations are places of their own rather than moves:

- **Faint** ends lying down and holds there. It is the last thing a sprite plays in a battle; the game
  decides what follows (it may sink or fade the sprite).
- **Sleep** loops in its sleeping pose, reached only through **Fall Asleep** (rest to Sleep's first frame)
  and left only through **Wake Up** (Sleep's first frame back to rest). A game that must play something
  else while the Pokémon sleeps plays Wake Up first; when it is hit and stays asleep, the game may shake
  the sleeping sprite instead.

So a game needs only this: play Idle; to play anything, start it (it begins at rest); when it ends, go back
to Idle, except after Faint (stay) and Fall Asleep (loop Sleep until Wake Up). The file holds no state
machine: the shared rest pose and these names are the whole contract.

## Animations of a sprite's own moves

A sprite may have an animation for a particular move, named after it: "Roar of Time", id
`roar-of-time` (the move's name in lowercase, words joined by hyphens, other punctuation dropped, the
way PokeAPI names moves: "King's Shield" is `kings-shield`). When a Pokémon uses a move, a game plays
the sprite's animation for that move if there is one, in place of its usual one AND the game's own
effect for that move; otherwise it plays Attack for a physical move or Special for a special or status
move, and draws the move's effect itself.

## What the game draws, and what the sprite draws

A sprite draws the creature and what belongs to it: a flame's flicker, its own sparks, a breath of fire
from its mouth, dust it kicks up, a part of it that glows. A game draws everything else: impact flashes,
hit sparks and stars, beams and projectiles, what a move does to the target, "Zzz", status effects. Only
an animation of a sprite's own move draws that move's effect, when the effect is part of the creature's
performance.

How these are made: `tools/animate.py` and `tools/pose.py`, and the `sprite-library` skill
(`skills/sprite-library/references/moves.md`).
