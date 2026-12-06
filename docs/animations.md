# Animations

Every sprite in the library has the same animations, so a game, Smeargle or any renderer can play any
sprite the same way. Each is in both battle views (`battle-front` and `battle-back`), on the same ticks.
The library's schema (<https://smeargle.prof64.net/schemas/pku/1.json>) is where this is written for
programs: it lists these animations, how each loops and its cues, the ones a sprite may add (Frozen,
Paralyzed, Confused, Weak, Enter, Happy, Eat, Hop, Nod, and Walk in the map views) and what a game plays
when a sprite does not have one. How a renderer plays an animation and moves
from one to the next (loops, the base, settling, cues) is part of the SPU format: its specification's
section "Playing animations". This page says what each animation is for.

| Animation (id) | A game plays it | Its loop | Cues |
| --- | --- | --- | --- |
| Idle (`idle`) | while the Pokémon is in battle | all of it: it is the base | |
| Attack (`attack`) | for a physical move | none | `strike`: the blow lands |
| Special (`special`) | for a special or status move | none, or a hold for a charging move | `release`: the power leaves it |
| Hit (`hit`) | when it takes damage | none | |
| Faint (`faint`) | when it faints | from the end of the collapse to the end: it holds | `down`: it hits the ground |
| Sleep (`sleep`) | while it is asleep | the breathing, between falling asleep and waking up | |

- **Attack** is the species' own strike: a bite, a punch, a charge, a dive, drawn where the art has no
  such pose (Pikachu drops onto all fours to dash in).
- **Special** is the species gathering and releasing power from where its moves come from (the mouth,
  the cheeks, a horn, the hands, the wings), braced against the recoil, without the beam or projectile.
- **Hit** is a flinch: eyes squeezed shut, knocked back, back to rest.
- **Faint** is a real collapse: the knees give, it slumps, and it lies limp on the ground, eyes shut,
  and stays there.
- **Sleep** is one animation in three parts: it falls asleep (the way in), breathes slowly in its sleeping
  pose for as long as it sleeps (the loop), and wakes up (the way out), back to rest.

Every animation starts in the pose of the Idle's first tick, and every one that ends (all but Faint)
ends in it, so moving between them never jumps.

**Cues** tell a game when things happen, so it never times anything by an animation's length, which
varies from sprite to sprite: on `strike` it applies the damage and starts the target's Hit, on
`release` it sends the beam, on `down` it plays the thud.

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
