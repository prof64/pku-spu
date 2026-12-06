# Lighting: what every pixel is made of

Lighting gives every pixel of a sprite a material row, and Smeargle then works out which way each pixel
faces. You write one small Python file per sprite, `tools/lighting/<game>/<id>.py`, saying what every
pixel is made of; `tools/light.py` applies it through Smeargle. The owner sent earlier work back because
materials were not thought through part by part, and because sprites looked shiny or oiled.

Read first, fully: `docs/materials.md` (the sections "The standard materials" and "What every pixel is:
shades, lines and marks", then the "Part 1, continued" sections: each holds a generation's lessons), the
docstring of `tools/light.py` (the file format), and two finished files:
`tools/lighting/black2-white2/0008-wartortle.py` (fur, shell, one white shared by four surfaces) and
`0003-venusaur.py` (plants, markings, a female look, the unused palette color as a white's shade).

## The tool

    L=tools/light.py
    python3 $L plan  sources/black2-white2/0011-metapod.spu plan.png     # every drawing, each pixel's color number on it
    python3 $L apply 0011-metapod.py 0011-metapod.spu                  # builds and checks it: must print ok
    python3 $L sheet 0011-metapod.spu 0011-metapod.png                 # both views in every place, the material map, a legend
    python3 $L check 0011-metapod.spu

In the file, `SOURCE = "sources/black2-white2/0011-metapod.spu"` (relative to the repository). For
exact pixels: `smeargle call <file> read_picture '{"drawing":"<id>","view":"battle-front"}'`;
`smeargle call <file> overview` lists views, drawings, palettes (normal and shiny) and looks.

## Deciding a material (the owner's rule)

For every part the sprite draws (body, belly, markings, wings, fur, shell, claws, beak, teeth, eyes,
mouth, spines...), decide what it IS and how it LOOKS, in this order:

1. **The official painted art and the 3D model.** Download each into a new folder of its own:
   `https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/other/official-artwork/<dex>.png`
   (Sugimori art) and `.../other/home/<dex>.png` (Pokémon HOME render), and look at them. The painted
   art shows sheen as light patches and highlights; flat soft shading means matte. The HOME render
   shades everything softly, so it shows shape and color, never sheen. Never give a part a sheen because
   the real animal or plant has one.
2. **The Pokédex text** of every game: `curl -s https://pokeapi.co/api/v2/pokemon-species/<dex>/`
   (`flavor_text_entries`, English). Quote real text only.
3. **A standard material** from the table in `docs/materials.md`, its name and dials exactly. Read the
   finished files of related Pokémon (its evolution line, the same kind of body) and reuse their row
   names and dials for the same kind of surface. Where the painted art contradicts a starting value,
   follow the art and say so. Glow only where a Pokédex entry says that part shines, glows or burns at
   rest (electric cheeks and psychic powers do not glow at rest).

## Rules that are easy to get wrong

- One color number is usually several things. Assign by drawing (`RULES` with `drawings=[...]`) or by
  region (`rect`, `FLOODS`), never by color alone.
- A surface's dark contour color is its darkest shade (in its row), not line art; black is the outline.
  Exception: where the palette has no step between a pale coat (or white bone or shell) and its dark
  contour, the contour is outline, or the whole surface speckles dark or turns olive.
- `base` is the shade a surface facing the viewer shows, both views together; not always the most-used
  shade. Where one base cannot serve both views, the back gets its own row with the same dials, named
  "<row>, seen from behind" (a rule with `view="back"`).
- A row's shades are only the colors the art paints that surface with. A white with no gray in the
  palette takes the palette's unused first color (0) as its shade if that is a pale gray in both the
  normal and shiny palettes; never black.
- Every pixel of an eye (white, iris, pupil, ring) goes in one row, `eye (line art)`.
- Mouths: 0.8 / 0 broke big open mouths and tongues into specks: 0.5, or matte hide when the art paints
  them flat. Hard things (shell, beak, claws, spines) body 0 (claws 0.05); skin and fur body at most 0.15.
- Markings (stripes, spots, cheek patches, belly rings) get their own row with the dials of what they
  sit on (`short fur, cheeks`), with the colors the marking is painted in.
- Lines between overlapping pieces (feather layers, wing segments) are creases: `thin_all={color:
  "outline"}`; black seams wholly inside one hard surface go in a `seams and wrinkles` row via
  `interior` (Blastoise's file).
- Fur at -0.7 turns grainy on anything bigger than a tuft: -0.1 for a mane, a big tail, a whole coat.
  A wing membrane starts at 0.3 / 0.3. A row whose name contains "gas" or "mist" gets no shape: use
  another word.
- Leave the animations exactly as they are.

## How the renderer treats materials

- Matte rows (finish below 0.6, not metal, not clear) are lit nearly flat, their roundness from the
  painted shading; polished (0.6 and up), metal (body -1) and clear (body near 1) rows keep a full round
  shape and show highlights that move. Polished, metal or clear only where a source says so.
- Rare highlight colors leave a row by themselves; `KEEP_TOP` keeps one (right when a pale glint must
  stay on a surface gone dark).
- Light stops at a row's own darkest and lightest shade.

Unusual materials (keep the names): Metal 0.9 / -1 (mirrors the place; dull or old 0.6); Rock 0 / 0;
Crystal, gem 1 / 0.6; Hard shell 0.2 / 0 (pearl 0.9 / 0.1); Sludge 0.7 / 0.2; Jelly, clear body
0.6 / 0.45; Gas -0.5 / 0.75; Flame 0 / 0 with glow 180 to 255 (`job.flicker([...])` when its drawings
change); Light organ 0.5 / 0.5 with glow; Lava 0.5 / 0.5 with glow 120 to 200; Ice 0.8 / 0.8; Snow
-0.5 / 0.5; Wax 0.3 / 0.5; Clay 0 / 0; Old bronze 0.6 / -1. A faint glow is 3 to 6; a lamp-like part
80 to 150 on a few pixels; 26 on a whole body lit a whole cave.

## Finish line

1. `apply` prints ok: 0 misses in every look.
2. The sheet: in the material map every part is the row you meant, front and back agreeing. In the lit
   columns nothing glows in the cave, goes black, washes out or looks slick; eyes keep their color;
   white claws, teeth and bellies darken with the body around them. The cave column shows most
   mistakes; the field and studio show metal and gloss; "sun behind" shows what lets light through.
3. Compared with the painted art once more: would the owner say "that surface is wrong"?

Keep an evidence table per line (Surface | Made of | Material | Evidence: the quoted entry and its game,
what the painted art shows | Confidence) and file it in `docs/evidence/<generation>/`.
