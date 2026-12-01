# Moves: Attack, Special, Hit, Faint, Sleep, Fall Asleep, Wake Up

Every library sprite has the game's Idle and the same five more animations (`docs/animations.md`: what
each is for, how a game picks one, and animations of a sprite's own moves, named after the move). They
come from a motion file, `tools/motion/<game>/<id>.py`, which `tools/animate.py` builds onto a copy of
the library sprite (the tool's docstring is the file format). Read the approved examples before
writing one:

- `tools/motion/black2-white2/0025-pikachu.py`: drawn whole-body poses (on all fours, slumping, lying
  down), their female and eyes-closed versions, small hand edits (squeezed eyes), its own sparks.
- `tools/motion/black2-white2/0004-charmander.py`: a tail flame that keeps flickering on its own part
  through the drawn poses; Ember, a burst of flame from the mouth.
- `tools/motion/black2-white2/0058-growlithe.py`: a four-legged leap and bite; a knocked-out sprawl.

Their pose drawings, with the prompts that made them, are in `tools/motion/black2-white2/poses/<id>/`.

## What each animation should be

- **Attack**: the species' own strike, in three beats. Anticipation with the art's parts (a crouch:
  squash the torso, ears back, cheeks crackling). The strike: where the art cannot reach the pose
  (down on all fours, a leap with jaws wide open, a fist drawn back), a drawn whole-body pose moved
  toward the foe; where it can, the parts themselves. Recovery back to rest. A breath or burst that is
  the creature's own (Ember) may be an effect part; an impact star where it lands may not.
- **Special**: power gathered and released from where the species' moves come from (the mouth for a
  beam or breath, Pikachu's cheeks, a horn, the hands, the wings, Bulbasaur's bulb). Gathering: the body
  draws back and braces, parts flare, its own glowing parts brighten (a flame flares, cheeks crackle).
  Release: the firing pose (often drawn: mouth wide open, head thrust forward, wings swept), a small
  recoil, held about as long as a beam would play (10 to 20 ticks). Then back to rest. No beam, no
  projectile: the game draws those.
- **Hit**: a flinch that reads: eyes squeezed shut (a small hand edit of the eye drawing), mouth open,
  the body knocked back, limbs and ears thrown; then back to rest. No flash.
- **Faint**: the eyes shut, a sway or two, the knees give (squash), then a drawn SLUMP (sagging, head
  hanging, eyes shut), then a drawn DOWN pose, landing with a small squash and settling; it holds to the
  end. DOWN must read knocked out, not asleep: on its side or its belly, the face showing, eyes shut
  tight, mouth open (a dog's tongue lolling), limbs and tail lying limp on the ground. A curled pose
  with closed eyes and a smile read as sleep and was sent back.
- **Fall Asleep** and **Wake Up**: the bridges between rest and Sleep (`docs/animations.md`: Idle is the
  hub; Sleep is reached and left only through these). Fall Asleep: eyes drooping shut, a nod or a sway, the
  body sinking (squash), then the sleeping pose, settling with a small squash; it ends on Sleep's first
  frame exactly. Wake Up: a stir in the sleeping pose, the body pushing up into the rest pose with its eyes
  still shut, a blink open, maybe a small stretch or shake; it ends on rest. One in-between drawing (an
  `edit` of the sleep pose: "lifting its head, eyes still shut") smooths either. 30 to 50 ticks each.
  The owner, seeing Sleep without them: "is there any animation to sleeping or does it just happen?"
- **Sleep**: a loop, in a drawn pose of the species asleep the way its kind sleeps: curled up or lying
  down, a bird with its head tucked into its wing, a floater sunk low and drifting, a serpent coiled.
  Eyes shut, peaceful (this is where the calm, curled pose belongs). It breathes: the whole pose rises
  and falls a little (`sy` 0.97 to 1.0, held steps over 60 to 120 ticks); an ear or tail may twitch once.
  Its own glow burns low. No "Zzz": the game draws that.

Gen 5 style: held poses, each held 2 to 10 ticks; the fast part of a strike 3 to 6 ticks; no smooth
tweening. Both views do the same move on the same ticks. Between two very different drawn poses, do not
cut straight from one to the other: hold the first a moment, pass through an in-between (an `edit` of one
of them, or the art's own parts), then the second; and come back to rest the same way. The owner, on a
Gyarados special that jumped from rearing up to the lunge: "a little strange... it animates too quickly
between the two poses. Or abruptly."

A kept Hit must show pain: where the art's own face smiles (Bulbasaur), give the Hit a pained face (eyes
squeezed shut, a grimace): "it shouldn't be smiling during getting hit".

## Keeping what is already good

Most sprites already have Attack, Hit and Faint, made from the art's own parts. The owner, having gone
through them: "a lot of them are good, especially hits and, for a lot of them, the attack, but the faints
for a lot of them are weird. For some, they are actually fine." So look at each before redoing it:

- **Hit**: keep it, minus any flash or impact star.
- **Attack**: keep it when it already reads as the species' own strike; redo it when only a drawn pose
  would make it read (a Pokémon that should drop to all fours, open its jaws wide, rear up).
- **Faint**: keep it only when it already reads as a real collapse: every part slumping onto the ground
  with gravity, as the approved Charizard, Arbok and Magnemite do; or a rigid body that naturally tips or
  rolls over (a cocoon, a ball). The standing pose tipped onto its side, rigid, is the "weird" one:
  redo it with drawn poses.
- **Special** and **Sleep** are new for every sprite.

## Drawing a pose: tools/pose.py

    export GEMINI_API_KEY=...          # the owner's Gemini key (Google asked directly); the credentials skill finds it
                                       # (OPENROUTER_API_KEY works too, through OpenRouter)
    P=tools/pose.py; S=black2-white2/<id>.spu
    uv run -q $P draw $S front g/down-front --n 4 --pose "..."
    uv run -q $P draw $S back  g/down-back  --n 4 --like g/down-front-2.png --pose "..."
    uv run -q $P edit $S front poses/<id>/down-front.png e/down-front-female --look female --n 2 --change "..."
    uv run -q $P rest $S front rest-front.png        # the art at rest, to edit a pose close to standing from
    uv run -q $P snap $S g/down-front-3.model.png out.png --ref g/down-front.ref.png
    uv run -q $P numbers $S poses/<id>/down-front.png

`draw` shows the model the sprite at rest in that view and asks for the same creature in the pose
described, a few times at once; each answer is snapped to the sprite's pixel grid and to the colors the
art uses, and `-sheet.png` puts the sprite at rest beside every candidate at the same pixel size.

- **Describe the pose as an animator would**: what touches the ground; where the head, each limb, the
  tail and the ears are; the face ("both eyes shut, drawn as short dark curved lines"; "mouth hanging
  open, tongue lolling out"). The prompts kept beside the approved poses are good starting points.
- **Front first.** Then the back view with `--like` the chosen front drawing, so the two are one pose;
  describe it as seen from behind ("we see its back with the two brown stripes").
- **A part that animates on its own** (a tail flame) is left out of the drawing ("the tail drawn
  WITHOUT its flame") and kept: POSES `keep`, moved by its group onto the drawn tail's tip in each pose.
- **Keep the creature itself.** Every drawn pose must be the same individual as the art: the same face
  (eye shape and size, the mouth), head size, body proportions, markings. The owner sent back a Bulbasaur
  that "looks different in the middle of its special and also kind of its sleep", and a Pidgeot whose
  sleep "makes it look a little fatter". Compare each candidate with the sprite at rest at the same pixel
  size, silhouette and face, and reject any that drift. For a pose close to standing (a bulb opening,
  wings spreading, settling down to sleep), start from the art itself: `pose.py rest` gives the sprite at
  rest as a picture, and `pose.py edit` changes one thing in it, which keeps the likeness far better than a
  fresh drawing.
- **On the ground.** A body at rest on the floor touches it: nothing drawn under it that lifts it ("Pikachu
  looks like he's flying in the air when he sleeps because of how you placed the tail under him"). A
  fainted body lies flat on the floor, not propped or tilted ("the faint is weird because it's like it's
  not laying flat on the ground", on a Pidgeot).
- **Its features keep their shape.** A distinctive part keeps its size and shape in every pose and every
  frame, whole: the owner on a Caterpie whose red antenna came out the wrong size in the attack and lost
  its left side in the faint ("not proportionally correct").
- **The face acts.** In Attack and Special the expression changes at least a little (eyes narrowed, mouth
  open, a shout): a strike made with the resting face reads as blank ("Bulbasaur's expression should
  change when it attacks/specials, at least a little").
- **Choose by looking**: the same creature, the same size (the head as wide as at rest), the pose asked
  for, nothing odd. Then look at the one you chose enlarged. Faults seen so far: a candidate too big or
  too small (the grid was misread: `snap --ref` it again, or drop it); the model ignoring the pose (it
  drew it standing); a tail or limb changed or added; a crease drawn too hard (the owner: "Pikachu's
  ass crack is a little too pronounced"; soften such a line into the fur's middle shades by hand); a
  stray or pink pixel. If none is right, describe the pose better and ask again.
- **Looks**: when a look changes something a pose shows (a female's tail or head; closed eyes, for a
  pose with open eyes), `edit --look <look> --change "..."` makes that look's version; list it in POSES
  `looks`. The build prints a note for every look without one: fine only when the pose does not show
  what the look changes (eyes already shut). Edits sometimes change more than asked: compare.
- **Cost**: about $0.04 a drawing with the default model. Ask for 3 or 4 candidates, 2 for an edit.
- Keep each chosen PNG with its `.prompt.txt` in `poses/<id>/` next to the motion file.

## The motion file

`SPRITE`; `GROUPS`, parts that move together, with a pivot per view; `PIVOT`; `POSES`, the drawn
whole-body poses (a PNG per view, `at` to move it, `keep`, `looks`); `PARTS`, new effect parts hidden at
rest; `SWAPS`, named drawing states (eyes open, closed, squeezed); `DRAWINGS`, small hand edits (a PNG
or rows of color numbers); `LIGHTING`, rules for the new drawings; `MOVES`. A pose `{"body": "down"}`
shows that drawing and hides the art's parts except `keep`; `"all": dict(f=...)` moves everything along
the line to the foe (front view: left and down; back view: right and up); `sx`/`sy` squash it (a
landing). `python3 tools/animate.py rest <sprite>` prints every part and where it is at rest.

## Lighting the new drawings

The build lights the whole sprite again from its lighting file (`tools/lighting/<game>/<id>.py`) plus the
motion file's `LIGHTING`. Whatever the lighting file decides by drawing or by region needs the same for
each pose drawing: `RULES` with `drawings=["pose-<name>*"]` and `rect=[x, y, w, h]` in the PNG's own
pixels (`pose.py numbers` prints them with column and row numbers). Usually: the eyes and closed-eye
lines as `eye (line art)`; an open mouth as `mouth`; stripes and markings in their own row (a stripe
left in the fur row lightens into the fur in bright light); the colored part of a tail or limb. An
effect gets its own material with no shades, and `GLOW`.

## Build, look, check

    python3 tools/animate.py build <id>.py <id>.spu      # the lighting line must say ok, misses 0
    python3 tools/animate.py check <id>.spu              # loose pieces, frame edges, floor, start and end on rest
    python3 tools/animate.py sheet <id>.spu Faint faint.png --lit field

Look at every animation lit; render the new poses in every look (Smeargle's `render` with `variants`);
the Idle's first tick must render as it did. Then ask what the owner would: is that a real faint, a
real sleep, its own kind of special move, the creature itself in every frame, in both views?

## A move of its own

An animation for one move ("Roar of Time" for Dialga) is made the same way and named after the move
(`docs/animations.md`); a game plays it instead of Attack or Special and instead of its own effect, so it
may draw the move's effect when that effect is part of the performance.
