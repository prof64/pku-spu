# pku-spu

Animated Pokémon battle sprites as editable [SPU](https://github.com/prof64/spu)
files: drawings, parts, animations, shiny colors and lighting in one `.spu`
each. [Smeargle](https://smeargle.prof64.net) shows this library on its front
page.

| Folder | What is in it |
| --- | --- |
| `gen1/` … `gen9/`, `tandor/`, `torren/` | The library: finished sprites, each looked over before it was filed here, grouped as below. `index.json` lists them, `thumbs/` has a picture of each. |
| `batches/` | Sprites made and waiting to be looked over, by batch. Smeargle shows them too, marked "In review". |
| `sources/` | Where new sprites start, in the same groups: every sprite of Pokémon Black 2 & White 2 (750, as the game stores them), Pokémon Uranium (334) and Pokémon Insurgence (50), as parts and animation without lighting. `sources/index.json` lists them, `sources/thumbs/` has a picture of each. Smeargle shows the ones the library does not have yet, so every sprite is there with what it still lacks. |
| `tools/` | `consolidate.py`, which brings another source of sprites into the library (below); `batch.py` (below, and `batch.py gaps`: what every sprite lacks); `light.py`, which lights a sprite from a small file in `tools/lighting/` saying what every pixel is made of; `animate.py`, which gives a sprite more animations (Attack, Hit, Faint) from a motion file in `tools/motion/`, written once for both views; and `pose.py`, which has an image model draw a pose the art does not have from the sprite itself, snapped to its own pixels and colors (kept in `tools/motion/<game>/poses/`). |
| `skills/` | `sprite-library`: how an agent brings sprites up to the library's bar (lighting, moves, review, filing), with approved and rejected examples. |
| `docs/` | What each surface of a Pokémon is made of, and how to set its material: [materials.md](docs/materials.md), with [material-hints.md](docs/material-hints.md) listing the surfaces easy to get wrong for every Pokémon in the sources. The animations every sprite has, and how a game picks one: [animations.md](docs/animations.md). |

The artwork belongs to its original creators and the teams behind each game;
nothing here grants a license to it. The portraits and map sprites are from the PMD Sprite
Collab, under CC BY-NC 4.0, credited artist by artist in each sprite. The rigging and animation were made for
this library.

## Groups

A sprite's id is `<group>/<file name>` (`gen1/0025-pikachu`, `tandor/001-orchynx`), and its
file is at that path in the library, in `sources/` and in a batch.

- **Official Pokémon** are grouped by generation, `gen1` to `gen9`, by the species' national
  dex number. A form, mega or regional variant sits with its species; the Pokéstar Studios
  props and the eggs are in `gen5`.
- **A fan game's** are grouped by its region, with the game that introduced it: `tandor`
  (Pokémon Uranium), `torren` (Pokémon Insurgence).

A game is where a part of a sprite came from, not where the Pokémon is filed. `tools/batch.py`
lists the groups (`GROUPS`), and `index.json` describes each that has sprites under
`collections`.

## Sources, consolidated

A Pokémon is one sprite, and its parts may come from different places: battle views from a
game, the portrait and map views from the [PMD Sprite Collab](https://sprites.pmdcollab.org/).
`tools/consolidate.py` brings a source in (its head says how each is read, and how to add one):

```sh
tools/consolidate.py pmd-collab ~/SpriteCollab      # a checkout of PMDCollab/SpriteCollab
tools/batch.py gaps                                 # check every sprite again, rewrite the indexes
```

- A Pokémon the library has gets the parts in every file of it (finished, in `sources/`, waiting
  in a batch). **One it does not have gets a stub**: `sources/<group>/<number>-<name>.spu`,
  holding only what the source gives. No source skips a Pokémon.
- **Credits** live in the `credits.json` extra for each part (battle, map,
  portrait, lighting, animation, looks), who made it, the game or collection it is taken from,
  and what it was redrawn from. Smeargle shows them. The collab's art is CC BY-NC 4.0 and asks
  for that credit; each artist is named in the sprite.
- Reimporting replaces only the collection's parts. Inspect earlier art and use
  `--review` to explain a replacement if the imported pieces have changed or predate the checks.

### Portrait review

[Review portraits](docs/portraits.md) at their original 40 × 40 resolution.
A local segmentation model proposes a foreground for each expression. A
separate step recovers the outline color and opacity. Use the offline gallery
to compare the original, earlier crop and both palettes over light and dark
backgrounds. A random sample draws each species at most once per pass.

The review covers the active copy of each sprite, with a finished entry
taking precedence over its source. The saved sprite records the source
files, mask, reviewer, model and exact output pixels by hash. With the
matching SpriteCollab checkout, run the following to replay the review.

```sh
python3 tools/portrait_review.py verify ../SpriteCollab --strict-code
```

### Portrait names and missing expressions

The [portrait catalog](docs/portrait-labels.json) lists shared names and their
meanings. PMD’s four Special slots are local to each form. Search by what a
portrait shows, even when the same idea appears in several slots.

```sh
python3 tools/portrait_catalog.py --tag powered-down
python3 tools/portrait_catalog.py --tag shadowed --tag grin
python3 tools/portrait_catalog.py --missing
python3 tools/portrait_catalog.py --missing --forms
python3 tools/portrait_catalog.py --check
```

- Tags describe the artwork. They leave the original look, drawing, credits
  and PMD source untouched. A Ditto-like face in a portrait says nothing about
  the available battle or map views. Several tags can describe one drawing,
  and several drawings can share the same tags.
- Use an existing name whenever it fits. For a new shared term, define it
  once under `labels`. Keep the species-specific detail in a short `note`.
  Under `portraits`, key each record by full library ID and original drawing
  ID. An empty `tags` list marks a drawing that still needs interpretation.
  Run `--check` after an import to find new slots and outdated references.
- `--tag` searches Specials and requires every requested tag. `--missing`
  counts the neutral portrait and 15 standard emotions on the primary form
  of each species. Add `--forms` to check every form separately. A Special
  tagged `happy` cannot fill a missing standard Happy slot. A shiny palette
  or a sex variant does not add an emotion.

## Coverage and history

`python3 tools/coverage.py` counts official species by generation and feature.
Use `--entries` for forms, fan games, props and eggs or `--json` for individual
expressions and map actions. A feature counts once if at least one form has it.

```sh
python3 tools/provenance.py show gen1/0025-pikachu --pieces
python3 tools/provenance.py show gen1/0025-pikachu --piece drawing/portrait/portrait
python3 tools/provenance.py compare gen1/0025-pikachu ~/work/pikachu.spu
python3 tools/provenance.py check
```

Smeargle saves the edit history in each file. The library separately records the
contributor, origin, credits, input and output hashes, changed pieces and related
recipe hashes in `provenance/<group>/<id>.jsonl`. The batch and import tools
append these records. Commit the records with the sprites. For a new source or
an in-place edit made with Smeargle, run
`python3 tools/provenance.py record <file.spu> --by "public name" --origin "source and revision"`.
Keep names and source notes suitable for publication. Include licence details in the credits.

Use `compare` before changing displayed credits. It reports removed credits, unchanged
pieces, matching drawings even under new names, and matching visible palette indices
and opacity for same-sized drawings. Check palettes, linked parts and earlier versions
with `show --piece`. A match count cannot decide authorship. Keep relevant attribution
and document any change with `--review` when submitting and approving. History keeps
earlier names and the reason for changing the display.

The starting inventory at `741f7dc5` pins all 2,183 existing files. Four older Uranium
source files have embedded source material without structured credits. Git can show
committed versions where available. A commit author may be the person filing a sprite.
Missing artist names, individual edits before tracking began and unreadable versions
remain unknown. The checks verify consistency with recorded facts. They cannot verify
the identity of a contributor or reconstruct missing details.

## One schema: PKU

Every sprite here, finished or not, names the PKU schema,
<https://smeargle.prof64.net/schemas/pku/1.json>, which says what a sprite
must hold ([the SPU format](https://github.com/prof64/spu/blob/main/docs/schemas.md)
says what a schema is):

- **Views**: `battle-front` and `battle-back`; the map views `map-down`,
  `map-down-right`, `map-right`, `map-up-right` and `map-up` (the three facing
  left may be left out: a game mirrors the right-facing ones); and `portrait`,
  40 × 40. All but the portrait are lit.
- **Animations**: Idle, Attack, Special, Hit, Faint and Sleep in the battle
  views, Walk on the map, and others a sprite may add (Frozen, Paralyzed,
  Enter...), with what a game plays when one is missing. How each loops and
  its cues: [docs/animations.md](docs/animations.md).
- **Looks**: shiny and eyes closed; female and the emotions where a sprite
  has them.

No sprite has all of it yet: the map views and portraits come from the PMD Sprite Collab, unlit
and without an eyes-closed look, and most battle views still lack moves. The three
indexes say what each sprite still lacks, as short codes (`view:portrait`,
`animation:sleep`, `cue:attack:strike`, and `layout:scale` and the like where
it is not laid out as below), and Smeargle shows it: six marks on each tile, a
count over each game, and the list on a sprite's page. `tools/batch.py gaps`
checks every sprite again and rewrites them (`land` and `add` do it for the
sprites they touch); `spu check <file>` or `smeargle call <file> gaps` lists
one sprite's in sentences.

## One layout: Gen 5's

Every sprite in the library is laid out the way Black 2 and White 2 lay
theirs out, whichever game it comes from:

- **Real size.** One pixel of art is one pixel of the file. At rest a sprite
  fits Gen 5's 96 × 96 cell (the largest Gen 5 sprite is 111 across); a view's
  canvas is larger only where an animation reaches outside it.
- **A whole back.** The back shows the whole body, not the top half.
- **One scale.** Front and back are drawn at the same scale, so the two are
  about the same size.

The Gen 5 sources already are. The other two games' are not, and are redone
in this layout when they are made into library sprites:

| Sources | In the layout | What is different |
| --- | --- | --- |
| Black 2 & White 2 (750) | 717 | The 33 Pokéstar Studios props have only a placeholder back |
| Uranium (334) | none | 320 backs are drawn about 1.9 times as large as their fronts; 14 have no back |
| Insurgence (50) | 12 (the Deltas redone on Gen 5 rigs) | Most are kept at twice their size, and 34 backs are cut off at the bottom |

`tools/batch.py` checks this: `add` refuses a sprite that is not in the
layout, and `land` does not file one, unless it was added with `--as-is`.
Smeargle's review page says the same beside the sprite.

## Looking at sprites before they join

A person reviews each sprite before it enters the library unless the owner
explicitly delegates a portrait review. Batches wait in `batches/<name>/`,
and `tools/batch.py` moves them along.

```sh
tools/batch.py add first-six gen1/0001-bulbasaur ~/work/bulbasaur.spu --by "public name" --origin "source and revision" --note "what to look at"
tools/batch.py send first-six     # commit, push, and ask in the queue at console.prof64.net
tools/batch.py answer first-six   # what was answered
tools/batch.py land first-six     # file the good ones in the library, keep the rest to redo
tools/batch.py remove first-six <id>   # take one sprite back out
tools/batch.py drop first-six     # give the batch up: withdraw its question, delete it
```

A batch asked about again (redone after what was said) is the next round of
the same question, so the queue shows one thing with its rounds: `send`
follows the batch's earlier question by itself (`--again` if that one is
still waiting, which the next round closes), and `send --follows <question>`
does when the redo has another name. `answer --wait` holds until the batch
has been looked at. `land --said-good <id>` files a sprite the owner called
good somewhere other than the queue's page, and leaves the rest waiting.
For a [delegated portrait review](docs/portraits.md), add
`--reviewer "public name"` to that command so the approval is attributed
to the actual reviewer.

`send` and `land` commit and push the branch they are run on: work on a branch
and merge it (with a merge commit, so the commit a review points at stays).
The question shows `https://smeargle.prof64.net/?review=<name>&at=<commit>`:
every sprite of the batch lit and moving, to mark Good or Redo with a note.
Anyone can open that address to look.

The waiting sprites are listed, with thumbnails, in `batches/index.json`,
which the tool rewrites; the library itself is `index.json`.

The tool needs the `switchboard` command (to ask in the queue) and the `spu`
command from [the format's repository](https://github.com/prof64/spu) (to
check files and draw thumbnails).
