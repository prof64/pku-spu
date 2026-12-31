# Reviewing portrait cutouts

Start with the original [PMD Sprite Collab](https://github.com/PMDCollab/SpriteCollab)
PNGs. A previous cutout can be missing an eye highlight, tooth or entire limb.
Using it as the only input would make that paint impossible to recover.

The first full review uses `4492902b5df3232a4be51b1f1bfef91a422e2361`.
The library records that revision, the form key and the artists in each sprite.
Use the matching checkout with its tracker, portrait files and Git metadata.
Python 3.12 with NumPy and Pillow is sufficient for proposals, previews and
replay. Building files also needs Smeargle. Filing needs the `spu` command.

## Scope and checks

The active copy is the published sprite if there is one, otherwise the entry
in `sources/`. A published sprite and its older source count once. Pending
animation batches retain the exact files submitted for review. Start new
edits from the active version so that earlier art and edit history survive.

The full pass spans 1,025 official species, 1,438 entries and 16,529 drawings.
There are 1,438 neutral portraits, 73 additional female portraits and 15,018
other expressions. The regular and shiny results are checked separately even
if an expression reuses the regular art for its shiny look.

```sh
python3 tools/portrait_review.py verify ../SpriteCollab --strict-code
python3 tools/portrait_review.py verify ../SpriteCollab --only gen1/0005-charmeleon
python3 tools/provenance.py check
```

Verification matches the upstream revision, drawing list, original PNG hashes,
model and recipe, editor event and reviewer. It replays each reviewed mask
and compares every saved RGBA pixel of both looks. With `--strict-code` the
recorded tool sources must also match byte for byte. Replay can detect a file
change. It cannot judge whether a particular spot belongs to a cheek or the
sky. That takes visual review.

### Reopening the full comparison

Recreate the original gallery from a checkout of the reviewed release and
the Git commit that held its inputs. The gallery reads the earlier files
directly from Git and checks them against the input recorded for each sprite.

```sh
python3 tools/portrait_gallery.py ../SpriteCollab ../gallery --before 529bee22
```

Open `../gallery/index.html` in a browser. Add `--only gen1/0005-charmeleon`
to build a smaller gallery. No temporary candidates are required.

Use **Pixel checks** on saved drawings or proposals. Green marks identify
transparent pixels. Inspect enclosed gaps up to 16 pixels separately from
those with a diagonal path to the edge. **Gaps at the frame** checks openings
up to 64 pixels for colors shared by the foreground. **Cuts within one color**
marks a divided swatch in pink. **Detached pixels** finds isolated groups of
one or two pixels, treating diagonal contact as connected. Aligned drawings
use both palettes to distinguish swatches. A separately drawn shiny has its
own checks. If just one palette has marks, the gallery shows it automatically.

**Ink in another pose** compares expressions within the same form. It finds
transparent pixels where the original color and nearby strokes match a solid
detail in another expression. For enclosed cuts up to 32 pixels the palette
can change. A large color change requires at least two matching poses with
solid ink and more votes for paint than for a gap. This reveals details like
a yellow forehead marking that shares a color with a yellow background.
At the frame edge, the gallery also checks for tips cut off where the
artist reused a background color. The same swatch must continue into
opaque paint in each pose, with other strokes lining up nearby.
**Gap in another pose** checks the reverse.
It marks solid pixels that share a color with the removed background where
another expression shows an opening beside the same lines. The gallery
also compares 9 × 9 patches of dark strokes at offsets up to eight pixels
to find features that shift independently from the rest of the face.
Even when a whole band of background survives the cut, this check can
find it by comparing the surrounding strokes. At least two other drawings
must show the opening and more must show the opening than the same paint.
Compare the source to rule out moving details such as tears or flashes.

**Changes with the sky** finds small patches still present in two poses.
It checks for the same local outline enclosing a different color in each
pose, with at least one color also visible in the original background.
Each color must be identical in regular and shiny art. This can reveal sky
behind a shoulder even when earlier crops filled the opening every time.
Eye reflections, teeth and some shadows also match. Inspect both originals
before removing a pixel.

Open a match in any of the three filters to see the other pose in the
second panel, zoomed to the same feature even if it moved. **Show before**
switches that panel back to the previous crop.

**Outline changes** compares expressions on the same pixel grid. When
the visible paint mostly matches, it marks a region missing in one pose
in green, or extra paint in pink. Most of the comparable poses must agree,
with at least six marked pixels and very few changes in the other direction.
The second panel shows the reference pose. This can catch a silhouette
that lost a whole section to the background color. A raised hand or a
different expression can also explain a change.

**Gaps beside matching paint** narrows the small enclosed gaps to ones
with matching foreground color within two pixels. Check for missing
teeth, highlights and reflections before assuming these are openings.

**Solid ends of soft edges** marks opaque pixels next to faded ones of
the same original color. It checks small patches when the color also
appears in the removed backdrop or mostly occurs on soft edges. Inspect
for a strip of the original background trapped between two strokes.

**Corners matching the sky** checks for an opaque pixel that matches a
transparent neighbor diagonally. The tip of a narrow gap can be missed
when two dark strokes almost touch. Look at the same spot in another pose
before removing a pixel. Tears and highlights can share the sky color.

**Dither on edge** marks the visible part of a two-color checkerboard that
crosses the current cut. It also checks each palette for repeating bright
tiles that cross a translucent edge and share a color with the background.
Look for a patch of backdrop that continues past the outline. Alternating
colors can also belong to intentional shading.

**Similar background colors** looks at the frame in both palettes. It can
catch a gradient where one version nearly matches the removed sky and the
other is a shade away. A large patch might be part of the character, so
compare it to the original before clearing it.

**Partial recolors** looks for a patch at the frame that stayed the same
or nearly the same while other pixels of its color changed in the shiny
palette. Switch to the regular and shiny comparison to check it. A piece of
sky can share an exact shade with the body in one palette. Some real details
also keep their color.

**Other forms** compares the same expression in forms of the same species.
It looks for matching edges in the original art despite differences in color.
Pink marks indicate solid pixels that disappear in the other forms, or gaps
where the other forms show solid paint. The second panel shows a matching
form. Check that the shape should be the same before changing it. The filter
can also show legitimate differences such as a longer horn.

**Drop highlights** looks for a very short white stroke next to removed blue
paint. It can catch a sweat drop even when the sky and drop share every
color. Compare against the other eye or another pose before restoring paint.
**Recovered soft edges** shows faint strokes that use a color from a distant
part of the background. Look at these on both light and dark surfaces.

Open a marked portrait to zoom in without the marks. **Next detail** visits
other marked areas. Click any enlarged view to see the whole drawing. Click
again to enlarge that spot in all four views. Coordinates start at the upper
left with x and y both zero. Many gaps are intentional. The checks leave the
artwork untouched.

## Reviewing new drawings

Use fresh output directories outside both repositories. These examples take
`ID` from an unreviewed entry. Pass several IDs after `--only` for a batch.
A completed review is protected from automatic replacement.

```sh
python3 tools/portrait_review.py propose ../SpriteCollab ../plan --only "$ID"
python3 tools/portrait_gallery.py ../SpriteCollab ../preview --decisions ../plan/decisions.jsonl
```

Open `../preview/index.html` locally. Keep its `images/` folder with the page.
Click a face for the original, current library crop and proposed result over
dark and light backgrounds. Arrow keys step through its expressions. Switch
palettes and check several backgrounds. Random sampling uses the national
number and skips earlier neutral selections. Shuffling skips species already
shown in that round, even when they have many forms.

* Check eyes, highlights and bellies against the original. They may have the
  exact same colors as the sky. A clear region enclosed in ink could also be a
  real gap between a head and an arm.
* Check curved strokes, colored antennae, tears and detached details on dark
  and light backgrounds. The original background often contributes color at a
  corner even when the outside row has already been removed.
* Check repeated artwork across expressions. A shifted feature can remain
  recognizable when the background and the expression change. Keep drawn
  effects such as tears. Remove patterns that recur behind unrelated subjects.
* The proposal gallery can mark uncertain pixels, openings, shared colors,
  checkerboards, suspect background patches, thin colored tips and differences
  between expressions. Pink marks are prompts for inspection. Open the detail
  view to hide the marks. Check the unmarked drawings too.

### Recording a decision

Each line of `decisions.jsonl` describes one sprite. It binds every drawing to
the input sprite, model and original regular and shiny pixels. Keep these
bindings. Edit the masks in a copy of that file, leaving the
original PNGs and sprites alone. Record a short public reason for corrections.
For example, given a particular drawing record `item` and a verified point
`(x, y)` shared by both looks, the following restores its source color.

```python
from tools.portrait_review import pack, unpack

shape = unpack(item["foreground"])
accent = unpack(item["accents"])
shape[:, y, x] = True
accent[:, y, x] = True
item.update(foreground=pack(shape), accents=pack(accent))
item["notes"].append("Restored a highlight visible in both original eyes.")
```

Each plane is 40 × 40 in row order, regular first and shiny second. Set the
foreground alone to recover normal contour treatment. An accent also protects
the original color from edge correction. Clear both bits for background.
Use the individual plane when outlines differ. For translucent reflections,
each region uses a source pixel from the same drawing and an opacity byte.
The two looks may require different coverage.

If `soft_edges` is present, it marks a subset of the foreground shared by
both looks. To reject a proposed edge, clear that position in both
`foreground` and `soft_edges`. To convert it to ordinary paint, clear it
only in `soft_edges`. Remove the field when empty. Recheck the soft edges
after changing the rest of the silhouette. The builder rejects any that
no longer have the right ink or background beside them.

A prior neutral selection defaults to `preserve_selection=true`. Changing it
requires a new review, setting the flag to false and recording the reason.
The earlier selection and its attribution remain in `previous_matte`.

### Saving, comparing and filing

```sh
python3 tools/portrait_review.py build ../SpriteCollab ../saved \
  --decisions ../plan/decisions.jsonl --reviewer "$REVIEWER"
python3 tools/portrait_gallery.py ../SpriteCollab ../comparison \
  --manifest ../saved/manifest.json
```

Smeargle edits disposable copies. The editor verifies unrelated drawings,
animation, lighting, existing palette entries, credits and history, then
reopens the file and checks every rendered portrait. Inspect the saved
comparison before filing. The gallery expects the original library as the
comparison target and checks each candidate's digest.

Each generation has a separate batch. Stage and land one batch at a time on
a clean branch. Use the exact batch name and only the IDs approved for it.
When review was delegated, name the actual reviewer. The ordinary owner
approval path can omit `--reviewer`.

```sh
python3 tools/portrait_batch.py ../saved/manifest.json --batch "$BATCH" --spu "$SPU"
python3 tools/batch.py --spu "$SPU" land "$BATCH" --in-place \
  --reviewer "$REVIEWER" --said-good "$ID"
python3 tools/portrait_review.py verify ../SpriteCollab --strict-code --only "$ID"
```

The batch tool commits and pushes when filing. An in-place portrait review
keeps unfinished sources where they started. A stale input, changed credits
or lost editor history needs investigation before filing.

## Background trapped in an opening

**Filled background gaps** flags a review that filled a predicted opening
using only colors from the nearby backdrop in both looks. A highlight that
changes color on the shiny is left alone. A mouth can reuse a sky color in
both looks, so inspect each alert before accepting it.

```sh
python3 tools/portrait_openings.py ../SpriteCollab
python3 tools/portrait_openings.py ../SpriteCollab --only "$ID:$DRAWING" \
  --output ../openings --reviewer "$REVIEWER"
python3 tools/portrait_gallery.py ../SpriteCollab ../comparison --manifest ../openings/manifest.json
```

The second command accepts one or more explicit sprite and drawing pairs.
It edits Smeargle copies only, keeps the prior receipt and training label,
and limits changes to the selected openings and their immediate outlines.
Inspect **Reopened background gaps** and use the normal batch steps to file.

## Outlines against the picture border

When an antialiased line touches the crop, its middle can be fully opaque
even when both ends were softened. Check **Opaque pixels on a soft border**
in the gallery. This compares both palettes on all four sides, using nearby
sky and the ink directly behind the line. Bright highlights, protected
accents, independent silhouettes and linked palettes need separate review.

Run the first command for a read-only scan. The second creates disposable
Smeargle candidates for the selected entries. The ordinary import and
review commands still protect finished art.

```sh
python3 tools/portrait_frame.py ../SpriteCollab
python3 tools/portrait_frame.py ../SpriteCollab --only "$ID" --output ../borders --reviewer "$REVIEWER"
python3 tools/portrait_gallery.py ../SpriteCollab ../border-gallery --manifest ../borders/manifest.json
```

Compare **Repaired border pixels** in both looks against the previous
version. Follow the same batch steps above with the generated manifest.
The tool retains the original review under `previous_review` and records
its own digest as `frame_tool_sha256`. The reviewed result uses the existing
v7 translucency layers so it replays with the original renderer. Where
a soft edge was present, both kinds of coverage are encoded in the same
explicit layer. The tool checks that every pixel away from the repair
stays identical. The gallery accepts either exact input recorded in this
history when comparing a corrected entry.

## How the model works

`portrait_model.py` uses a compact residual convolutional network. It works at
40 × 40 without resizing. The features include color, repeated background bands
and the position of common colors in each expression. It compares both
palettes when the drawings align. Independently drawn shinies are evaluated
separately. The model has no species-ID rules. At the frame, a short
two-tone feature can resemble a gap. Preserve uncertain paint there only
with solid backing, matching ends, and support from the model.

`portrait_cutout.py` treats shape and opacity separately. It estimates edge
coverage from nearby paint and exposed background, using an actual ink color
from the same drawing. It follows repeated colors into an inside corner
and distinguishes dark features with a glint inside a closed opening from
bright, detached drops in the open air.
New palette pairs are appended only where necessary. A sprite with extra
linked palettes must be representable with its existing colors.

A thin stroke can reuse the exact color of a different band of the sky.
`portrait_edges.py` estimates the missing opacity only where nearby exposed
sky is uniform and both palettes support the same neighboring ink. The
extra layer leaves every previously visible pixel alone. It cannot fill
enclosed holes or seal open channels. Linked palettes, independent drawings,
preserved selections and special scenes skip this step.

The portable weights and recipe live in `tools/portrait_model.npz` and
`tools/portrait_model.json`. The recipe excludes 172 complete species and
every special expression from training. It uses 13,738 drawings and 12,000
synthetic examples that deliberately reuse sky colors in foreground paint.
Some held-out cases guided development. The final masks include visual
corrections and are available directly from the receipts.

Only retraining needs PyTorch. Use the original checkout and library revision
for the recorded split and frozen labels. An earlier label that differs from
the final one is stored in `training_foreground`. The recipe checks the digest
of the training set before fitting. Hardware and numerical libraries may
affect the trained weights. The shipped weights are sufficient for inference.

```sh
python3 tools/portrait_train.py ../SpriteCollab ../retrained.npz \
  --recipe tools/portrait_model.json --device mps
```

For a new experiment use `--holdout ../species.json` instead of `--recipe`,
with a JSON array of national numbers. This uses the latest reviewed labels,
excluding the separate soft edge layer that is applied after prediction.
Measure changes on whole unseen species across both looks, then look at
individual disagreements. One wrong eye can be a fraction of a percent of
the pixels in a picture.

## Checking future predictions

Measure fresh automatic cutouts against the saved review without changing
any sprites. The benchmark uses the species excluded by the weights' own
training recipe. It includes every form with art, ignores earlier selections
when predicting, and reports special scenes separately.

```sh
python3 tools/portrait_benchmark.py ../SpriteCollab
python3 tools/portrait_benchmark.py ../SpriteCollab --weights ../experiment.npz --details
python3 tools/portrait_benchmark.py ../SpriteCollab --only gen1/0005-charmeleon --details
```

`exact_both` counts drawings whose entire visible shape agrees in both
palettes. A pixel counts as visible at any nonzero opacity. The average
counts each palette as one image. `--details` lists the largest differences
first, with missing and extra pixels in regular, shiny order. These are
comparisons to reviewer judgment. They do not measure color spill or
opacity differences between two visible pixels.

Compare two models using the same held-out IDs. Keep both the weights and
the adjacent JSON recipe from each training run. Use the gallery to inspect
any changed outlines.
