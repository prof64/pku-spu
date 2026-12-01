# Many sprites at once, with agents

Gen 1 and Gen 2 (290 sprites with the Unown) were lit by agents working in parallel, and the moves
samples were made the same way. What worked:

- **One agent per evolution line for lighting** (the line must agree), **one per sprite for moves**
  (the poses need care). Larger groups made agents rush.
- **The brief is this skill.** Each agent gets a short task: read `SKILL.md` and the reference for its
  work; its sprites; its own folder; the finished files to match (the same line, the same kind of body);
  for a redo, what the owner said and what of the earlier version stays.
- **Check the machine first**: free memory, memory pressure, other sessions. Each agent runs Smeargle
  work and renders. Start a few, watch, then more; lighting ran 20 at once, moves are heavier.
- **Each agent works only in its own folder**: no commits, no queue, never deleting anything outside its
  folder (one agent once cleared other sessions' files in /tmp), `smeargle close` for every file it
  opened. It returns a few lines: per sprite, ok or what is still off.
- **Review every result yourself** before it joins a batch: the lit sheets, the poses enlarged, the
  looks. Send an agent back with the exact faults (it keeps its context) rather than starting over.
- **Costs, as measured**: lighting about 150k tokens a sprite; moves 250k to 450k tokens a sprite with
  one agent, plus about $0.30 to $0.60 of drawings (the OpenRouter account's credit limits how many).
- **Order**: a sample at any new bar first; then a section at a time (a generation's part), batched
  for the owner by section.
