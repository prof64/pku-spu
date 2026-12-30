---
name: sprite-library
description: Bring Pokémon battle sprites in the pku-spu sprite library up to the owner's approved bar and file them - every pixel lit with the right material, its animations (Attack, Special, Hit, Faint, Sleep, and moves of its own) whose new poses an image model draws from the sprite itself, its looks (shiny, female, eyes closed), review through the owner's queue, and filing. Use for lighting or animating library sprites, drawing a new whole-body pose for a sprite, redoing a sprite the owner sent back, or running any of that across a generation with agents.
---

# The sprite library

The library is the repository `~/source/pk-mono/pku-spu`: finished sprites by game
(`gen1/0025-pikachu.spu`, ...), unlit starting points in `sources/`, the tools in `tools/`,
what was learned in `docs/`. smeargle.prof64.net shows it. A sprite is an `.spu`: change one only
through Smeargle (its engine: the `smeargle` command, or these tools, which use it). The
`smeargle-gen5` skill covers Smeargle itself.

Every sprite names the PKU schema, which says what it must hold (the README's "One schema"): its two
battle views are `battle-front` and `battle-back` (the motion and lighting files still say `front`
and `back` for them), and map views and a portrait are still to be made for all of them.
`smeargle call <file> gaps` lists what one sprite lacks; the site and the indexes show it for every
sprite, and `tools/batch.py gaps` rewrites the indexes after work that did not go through a batch.

## The bar, in the owner's words

- **Lighting**: materials thought through part by part, from the painted official art and the
  Pokédex. The complaint was always "shiny" or "oiled", never too matte: when unsure, matte.
- **Moves**: "These are all fantastic. This is the level of quality I want." That was Pikachu
  dropping onto all fours to dash in, and Pikachu, Charmander and Growlithe slumping and falling into a
  drawn lying pose. Rejected on the way there: moving only the art's own parts ("not ambitious
  enough"), poses drawn by hand pixel by pixel ("weird", "Pikachu looks very strange"), the standing
  pose tipped onto its side ("could be more convincing"), and impact effects in the sprite ("should be
  put in via the game engine rather than each spu file").

`examples/` shows both, side by side.

## What to read

| Task | Read |
|---|---|
| Light a sprite (what every pixel is made of) | [references/lighting.md](references/lighting.md) |
| Give a sprite its animations (Attack, Special, Hit, Faint, Sleep, a move of its own), redo them, draw a new pose | [references/moves.md](references/moves.md); the set itself: `docs/animations.md` |
| Send sprites to the owner, read the answer, file them | [references/review.md](references/review.md) |
| A line, a section or a generation at once, with agents | [references/agents.md](references/agents.md) |
| What approved and rejected work looks like | [examples/README.md](examples/README.md) |

## Rules that hold everywhere

1. Start from the library's sprite (lighting from scratch: from `sources/`). Its Idle and its looks
   stay as they are.
2. A pose the art cannot reach by moving its parts is drawn by `tools/pose.py` from the sprite itself,
   then snapped to its pixels and colors. Hand-placed pixels only for small changes (eyes squeezed
   shut, a mouth opened, a crease softened).
3. No impact effects in a sprite (hit flashes, impact stars, generic hit sparks): the game draws those.
   Effects that belong to the creature stay: its flame's flicker, its own sparks, a breath of fire,
   dust it kicks up.
4. Both views do the same move on the same ticks. Every look (shiny, female, eyes closed...) shows
   right in every new pose.
5. Before anything goes to the owner: `tools/light.py check` prints ok with 0 misses,
   `tools/animate.py check` prints ok, and you have looked at the lit sheets and every new drawing
   enlarged, yourself.
6. Show the owner batches in chat unless session cards are on. Keep the previous credits,
   saved edit history, lighting and motion files, and each selected pose with its matching
   prompt and provenance record. Follow the [filing instructions](references/review.md).
7. After a verdict, write down what it taught: `docs/materials.md` for lighting, this skill for the
   method.
