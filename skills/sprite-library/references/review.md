# Review and filing

The owner looks at sprites in batches: a card in the queue (console.prof64.net) opens Smeargle's review
page, where each sprite plays lit, in every move and look, and gets Good or Redo with a note.
`tools/batch.py` does all of it (its docstring has the details); it needs the `spu` command (`--spu`
or `$SPU`; built in the spu repository at `target/release/spu`).

    python3 tools/batch.py add <batch> <group>/<id> <file.spu> --by "public name" --origin "source and revision" --note "..." [--about "..."]
    python3 tools/batch.py send <batch>       # commits and pushes the batch, asks in the queue
    python3 tools/batch.py answer <batch>     # what the owner said
    python3 tools/batch.py land <batch>       # files the good ones; the rest stay in the batch to redo
    python3 tools/batch.py land <batch> --said-good <group>/<id>    # approved somewhere else

- Use the actual contributor or tool. Keep names and origin notes public. The last
  Smeargle edit can supply the contributor, and a recorded input can supply the origin.
  Preserve authors, source credits, licence details and edit history. Before changing
  a displayed credit, inspect `python3 tools/provenance.py compare <group>/<id> <file.spu>`
  and use `--review` to explain the decision at submission and approval. Edit size
  alone cannot decide attribution. Include the resulting history files in the commit.
- **What goes in**: only sprites that passed the checks and your own look at the lit sheets. When the
  bar is new, a sample of two or three first; the rest after the owner's verdict.
- **Notes**: a few words per sprite on what to look at ("Faint redone: slumps, then lies flat, tail
  flame low"); the about line says what the batch is. No process, no tool names.
- **Rounds**: a redone sprite is added again to the same batch (`add` replaces it) and `send` asks the
  next round of the same question.
- **Read every note**, the batch's and each sprite's, before redoing or filing; a Good can come with a
  small fix ("a little too pronounced"): make it before filing.

## Filing approved work

Work on a branch of the repository (a worktree), then merge it once it is clean:

1. File the motion script at `tools/motion/<game>/<id>.py`. Keep each selected pose's
   `.png`, `.prompt.txt` and `.provenance.json` together under one stem in
   `tools/motion/<game>/poses/<id>/`. Lighting: the lighting file to `tools/lighting/<game>/<id>.py`,
   the evidence to `docs/evidence/`.
2. Rebuild each sprite from the filed files and compare it with what the owner saw, frame for frame
   (`render` the moves of both); a sprite must be rebuildable from what is filed.
3. `add` the rebuilt files to the batch again, then `land` it: the sprites move into the library, their
   thumbnails are drawn, `index.json` and the front page's sections are updated.
4. Commit with what changed and why (the owner's verdict), push, open a pull request and merge it.
   smeargle.prof64.net shows the library from the repository: nothing else to deploy.
5. Write down what the verdict taught (`docs/materials.md`, or this skill).
