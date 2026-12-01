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

- **Attack** is the species' own strike: a bite, a punch, a charge, a dive, drawn where the art has no
  such pose (Pikachu drops onto all fours to dash in).
- **Special** is the species gathering and releasing power from where its moves come from (the mouth,
  the cheeks, a horn, the hands, the wings), braced against the recoil, without the beam or projectile.
- **Hit** is a flinch: eyes squeezed shut, knocked back, back to rest.
- **Faint** is a real collapse: the knees give, it slumps, and it lies limp on the ground, eyes shut.
- **Sleep** is the Pokémon asleep as its kind sleeps (curled up, lying down, a bird with its head
  tucked in, a floater sunk low), eyes shut, breathing slowly.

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
