#!/usr/bin/env python3
"""Send a batch of rebuilt sprites to be looked at, and file the ones that are good.

A sprite joins the library once a person has looked at it. A batch of them is put in
the queue at console.prof64.net, where each is shown lit and moving (Smeargle's review
page) and marked good or redo, with a note.

    tools/batch.py add first-six gen1/0001-bulbasaur ~/work/bulbasaur.spu --by "..." --origin "..." --note "..."
    tools/batch.py send first-six       commit, push, and ask in the queue
    tools/batch.py answer first-six     what was answered, once it has been (--wait: held until it is)
    tools/batch.py land first-six       file the good ones in the library; keep the rest to redo
    tools/batch.py land first-six --said-good <id>    file one the owner called good somewhere else
    tools/batch.py land portraits --in-place --said-good <id>    file a reviewed edit where it started
    tools/batch.py remove first-six <id>    take one sprite back out
    tools/batch.py drop first-six       give the batch up: withdraw its question, delete it
    tools/batch.py shelve               rewrite the library's groups in its index (land does it too)
    tools/batch.py gaps                 check every sprite against the schema again, and say in the indexes what each lacks

A batch is the folder batches/<name>/: batch.json, and each sprite at the path it will
have in the library (<group>/<file>.spu: gen1/0025-pikachu.spu, tandor/001-orchynx.spu). Its page is
https://smeargle.prof64.net/?review=<name>&at=<commit>, which anyone can open to look.

For edits to one part, land --in-place checks Smeargle's latest input digest
against the current library version, or the source if still unfiled. It updates
that version only, keeping an unfinished source in sources/. Use exact IDs.

Asking again about a batch (redone after what was said about it) is the next round of the
same question, not a new one: `send` follows the batch's earlier question by itself, and
`send --follows <question>` does when the redo has another name. The queue closes a round
still waiting when the next is asked.

Needs the `switchboard` command (to ask in the queue) and, to check files and draw their
thumbnails, the `spu` command from https://github.com/prof64/spu (--spu, or $SPU).

Every sprite of the library is laid out as Gen 5's are (the README says how). `add` refuses one
that is not, and `land` does not file one, unless it was added with --as-is.

Every sprite names the library's schema, PKU (SCHEMA below), which says what it must hold: its
views, animations, cues and looks. What a sprite still lacks is written into the three indexes
(index.json, batches/index.json, sources/index.json), which Smeargle's front page shows: `gaps`
lists every different list of gaps once, and each sprite names its list by position. A gap is a
short code: the ones `spu check` gives (view:portrait, animation:attack, cue:attack:strike) and
layout:<what> where the sprite is not laid out as Gen 5's are. To check against a copy of the
schema on this computer, not the one at its address: $PKU_SCHEMA, or Smeargle's checkout beside
this one.
"""
import argparse, collections, concurrent.futures, json, os, re, shutil, struct, subprocess, sys, tempfile, zlib
from datetime import datetime, timezone
from pathlib import Path

if __package__:
    from . import provenance
else:
    import provenance

ROOT = Path(__file__).resolve().parent.parent
BATCHES = ROOT / "batches"
LIBRARY = ROOT
PAGE = "https://smeargle.prof64.net/?review={name}&at={at}"
SCHEMA = "https://smeargle.prof64.net/schemas/pku/1.json"
MAGIC = bytes([0x89, 0x53, 0x50, 0x55, 0x0D, 0x0A, 0x1A, 0x0A])
# The library's groups, in the order Smeargle shelves them: a generation for official Pokémon (by the
# species' national dex number; a form, mega or regional variant sits with its species), and for a
# fan game its region, with the game that introduced it. `samples`: three numbers to picture it.
GROUPS = {
    "gen1": {"name": "Generation 1", "region": "Kanto", "numbers": (1, 151), "samples": [1, 4, 7]},
    "gen2": {"name": "Generation 2", "region": "Johto", "numbers": (152, 251), "samples": [152, 155, 158]},
    "gen3": {"name": "Generation 3", "region": "Hoenn", "numbers": (252, 386), "samples": [252, 255, 258]},
    "gen4": {"name": "Generation 4", "region": "Sinnoh", "numbers": (387, 493), "samples": [387, 390, 393]},
    "gen5": {"name": "Generation 5", "region": "Unova", "numbers": (494, 649), "samples": [495, 498, 501]},
    "gen6": {"name": "Generation 6", "region": "Kalos", "numbers": (650, 721), "samples": [650, 653, 656]},
    "gen7": {"name": "Generation 7", "region": "Alola", "numbers": (722, 809), "samples": [722, 725, 728]},
    "gen8": {"name": "Generation 8", "region": "Galar", "numbers": (810, 905), "samples": [810, 813, 816]},
    "gen9": {"name": "Generation 9", "region": "Paldea", "numbers": (906, 1025), "samples": [906, 909, 912]},
    "tandor": {"name": "Tandor", "introduced": "Pokémon Uranium", "samples": [1, 4, 7]},
    "torren": {"name": "Torren", "introduced": "Pokémon Insurgence", "samples": []},
}


def generation(dex):
    """The group an official Pokémon is filed in, by its species' national dex number: 25 is gen1."""
    for group, about in GROUPS.items():
        if "numbers" in about and about["numbers"][0] <= dex <= about["numbers"][1]:
            return group
    return None


def stem(sprite_id):
    """A sprite's file name without its group: an id from before the groups (black2-white2/0025-pikachu,
    in an answer to a batch asked about then) names the same sprite as gen1/0025-pikachu."""
    return sprite_id.split("/")[-1]


PLAIN = re.compile(r"^[a-z0-9][a-z0-9._-]{0,63}$")


def species():
    """Which species each form belongs to, from the sources' names: `Unown (B)` is a form of `Unown`, number 201."""
    listed = json.loads((ROOT / "sources" / "index.json").read_text())["sprites"]
    numbered = {(s["id"].split("/")[0], s["name"]): number(s["id"]) for s in listed}
    forms = {}
    for s in listed:
        named = re.match(r"(.+) \(.+\)$", s["name"])
        base = numbered.get((s["id"].split("/")[0], named.group(1))) if named else None
        if base is not None and number(s["id"]) is not None and base < number(s["id"]):
            forms[s["id"]] = base
    return forms


def number(sprite_id, forms=None):
    """The number a sprite is filed under: `gen1/0025-pikachu` is 25.

    A form the game keeps in a file of its own (`0685-unown-b`, `0712-castform-sunny`) is filed under
    its species' number, so it sits beside it on the shelf.
    """
    if forms and sprite_id in forms:
        return forms[sprite_id]
    digits = re.match(r"\d+", sprite_id.split("/")[-1])
    return int(digits.group()) if digits else None


def catalog(index):
    """Give the library's index its shelves: each sprite's number, and each group with its pictures.

    The sources the library does not have yet are shelved too (Smeargle shows them beside the
    library's own): a group is there when either has a sprite in it. `count` is the library's."""
    known = species()
    sources = json.loads((ROOT / "sources" / "index.json").read_text())["sprites"]
    for entry in index["sprites"]:
        entry.pop("game", None)
        if number(entry["id"], known) is not None:
            entry["number"] = number(entry["id"], known)
    order = list(GROUPS)
    place = lambda s: order.index(s["id"].split("/")[0]) if s["id"].split("/")[0] in order else len(order)
    # group by group, in each by number, a species before its forms
    index["sprites"].sort(key=lambda s: (place(s), s.get("number", 10 ** 6), s["id"]))
    collections = []
    for cid, about in GROUPS.items():
        inside = [s for s in index["sprites"] if s["id"].split("/")[0] == cid]
        have = {s["id"] for s in inside}
        rest = [dict(s, number=number(s["id"], known) or -1) for s in sources
                if s["id"].split("/")[0] == cid and s["id"] not in have]
        if not inside and not rest:
            continue
        by_number = {}
        for s in inside + rest:
            by_number.setdefault(s.get("number"), s["id"])
        ids = [by_number[n] for n in about["samples"] if n in by_number]
        samples = (ids + [s["id"] for s in inside + rest if s["id"] not in ids])[:3]
        collections.append({"id": cid, "name": about["name"],
                            **{k: about[k] for k in ("region", "introduced") if k in about},
                            "count": len(inside), "samples": samples, "sections": []})
    index["collections"] = collections
    return index


def fail(why):
    sys.exit(f"batch: {why}")


def run(*command, **more):
    return subprocess.run(command, cwd=ROOT, check=True, text=True, capture_output=True, **more).stdout.strip()


def git(*words):
    return run("git", *words)


def spu_command(given):
    found = given or os.environ.get("SPU") or shutil.which("spu")
    beside = ROOT.parent.parent / "sprite-format" / "target" / "release" / "spu"
    if not found and beside.exists():
        found = str(beside)
    return found


def folder(name):
    if not PLAIN.match(name):
        fail(f'"{name}" is not a batch name: lowercase letters, digits, - . _')
    return BATCHES / name


def read(name):
    file = folder(name) / "batch.json"
    if not file.exists():
        fail(f'there is no batch "{name}" (add a sprite to start one)')
    return json.loads(file.read_text())


def write(name, batch):
    file = folder(name) / "batch.json"
    file.parent.mkdir(parents=True, exist_ok=True)
    file.write_text(json.dumps(batch, indent=2, ensure_ascii=False) + "\n")


def known_names():
    """What each sprite is called: in the sources, and in the library as it stands."""
    names = {}
    for index in (ROOT / "sources" / "index.json", ROOT / "index.json"):
        if index.exists():
            names.update({s["id"]: s["name"] for s in json.loads(index.read_text())["sprites"]})
    return names


def read_png(path):
    """The pixels of an 8-bit RGBA picture (what `spu render` writes), row by row; None for any other kind."""
    data = Path(path).read_bytes()
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    at, packed, head = 8, [], None
    while at < len(data):
        length, kind = struct.unpack(">I4s", data[at:at + 8])
        body = data[at + 8:at + 8 + length]
        at += 12 + length
        if kind == b"IHDR":
            head = struct.unpack(">IIBBBBB", body)
        elif kind == b"IDAT":
            packed.append(body)
    if not head or head[2:5] != (8, 6, 0) or head[6] != 0:
        return None
    width, height = head[0], head[1]
    raw, stride = zlib.decompress(b"".join(packed)), width * 4
    rows, above, at = [], bytearray(stride), 0
    for _ in range(height):
        how, line = raw[at], bytearray(raw[at + 1:at + 1 + stride])
        at += 1 + stride
        for x in range(stride):
            a = line[x - 4] if x >= 4 else 0
            b = above[x]
            c = above[x - 4] if x >= 4 else 0
            if how == 1:
                line[x] = (line[x] + a) & 255
            elif how == 2:
                line[x] = (line[x] + b) & 255
            elif how == 3:
                line[x] = (line[x] + (a + b) // 2) & 255
            elif how == 4:
                p = a + b - c
                pa, pb, pc = abs(p - a), abs(p - b), abs(p - c)
                line[x] = (line[x] + (a if pa <= pb and pa <= pc else b if pb <= pc else c)) & 255
        rows.append(line)
        above = line
    return width, height, rows


# A Gen 5 sprite at rest is never larger than this either way (its cell is 96 pixels; the largest is 111).
LARGEST = 112


def seen(spu, source, view):
    """What a view's plain picture at rest shows: the drawn part's size, how many pixels are drawn,
    whether every pixel is doubled (art kept at twice its real size, as some games store it), and
    whether the drawing runs off the bottom of its canvas along a wide edge (only part of the body
    is drawn). None if it cannot be told."""
    with tempfile.TemporaryDirectory() as folder:
        picture = Path(folder) / "rest.png"
        if subprocess.run([spu, "render", str(source), str(picture), "--view", view], capture_output=True).returncode:
            return None
        read = read_png(picture)
    if not read:
        return None
    width, height, rows = read
    pixel = lambda x, y: bytes(rows[y][x * 4:x * 4 + 4]) if rows[y][x * 4 + 3] else None
    across = [sum(1 for x in range(width) if rows[y][x * 4 + 3]) for y in range(height)]
    drawn_rows = [y for y in range(height) if across[y]]
    if not drawn_rows:
        return {"width": 0, "height": 0, "pixels": 0, "doubled": False, "cut": False}
    y0, y1 = drawn_rows[0], drawn_rows[-1]
    columns = [x for x in range(width) if any(rows[y][x * 4 + 3] for y in range(y0, y1 + 1))]
    x0, w, h = columns[0], columns[-1] - columns[0] + 1, y1 - y0 + 1
    doubled = w % 2 == 0 and h % 2 == 0 and w >= 8 and h >= 8 and all(
        pixel(x, y) == pixel(x0 + (x - x0) // 2 * 2, y0 + (y - y0) // 2 * 2)
        for y in range(y0, y1 + 1) for x in range(x0, x0 + w))
    # Feet and tails come to a point or two; a body that runs off the canvas leaves a wide straight edge.
    cut = y1 == height - 1 and across[y1] >= 0.45 * max(across)
    return {"width": w, "height": h, "pixels": sum(across), "doubled": doubled, "cut": cut}


def laid_out(spu, source):
    """Where a sprite's battle views are not laid out as Gen 5's are, which is what every sprite here
    is held to (see the README): drawn at its real size, a whole back, front and back at the same
    scale. A list of (code, plain sentence); empty when it is."""
    listed = subprocess.run([spu, "info", str(source)], capture_output=True, text=True).stdout
    names = dict(re.findall(r"^view (\S+) \((.*?)\):", listed, re.M))
    if not any(view.startswith("battle-") for view in names):
        return []      # a stub with no battle views yet: the layout is the battle views', and there is nothing to lay out
    if "battle-front" not in names:
        return [("layout:unseen", "It has no battle-front view to check the layout of.")]
    looked = [(names[view], seen(spu, source, view)) for view in ("battle-front", "battle-back") if view in names]
    if any(v is None for _, v in looked):
        return [("layout:unseen", "It could not be drawn to check its layout.")]
    said = []
    for name, v in looked:
        if v["doubled"]:
            said.append(("layout:doubled", f'Every pixel of the {name.lower()} is doubled: it is drawn at twice its real size '
                                           f'({v["width"]}×{v["height"]}, really {v["width"] // 2}×{v["height"] // 2}).'))
        elif max(v["width"], v["height"]) > LARGEST:
            said.append(("layout:large", f'The {name.lower()} is {v["width"]}×{v["height"]}: larger than a Gen 5 sprite.'))
    front = looked[0][1]
    if not front["pixels"]:
        return said
    back = looked[1][1] if len(looked) > 1 else None
    if not back or not back["pixels"]:
        return said + [("layout:no-back", "It has no back.")]
    if back["cut"]:
        said.append(("layout:cut", "The back is cut off at the bottom: only part of the body is drawn."))
    scale = (back["pixels"] / front["pixels"]) ** 0.5
    if scale > 1.3:
        said.append(("layout:scale", f"The back is drawn about {scale:.1f} times as large as the front. In Gen 5 they are the same scale."))
    elif scale < 0.75:
        said.append(("layout:scale", f"The back is drawn smaller than the front (about {scale:.1f} times). In Gen 5 they are the same scale."))
    return said


def layout(spu, source):
    """Where a sprite is not laid out as Gen 5's are, in plain sentences; empty when it is."""
    return [sentence for _, sentence in laid_out(spu, source)]


def schema_file():
    """A copy of the library's schema on this computer, if there is one; without it the spu command
    fetches the schema from the address the sprite names."""
    beside = ROOT.parent / "smeargle" / "editor" / "public" / "schemas" / "pku" / "1.json"
    return os.environ.get("PKU_SCHEMA") or (str(beside) if beside.exists() else None)


def gaps(spu, files):
    """What each of these sprite files lacks, as codes, in the files' order: what the library's
    schema asks and the sprite does not have, then where it is not laid out as Gen 5's are."""
    files, schema, reports = [str(f) for f in files], schema_file(), []
    for at in range(0, len(files), 200):
        checked = subprocess.run([spu, "check", "--json", *(["--schema", schema] if schema else []), *files[at:at + 200]],
                                 capture_output=True, text=True)
        if checked.returncode:
            fail(f"`{spu} check` could not check the sprites. If that spu command is from before schemas "
                 f"(it lists no `check`), bring the format's checkout up to date and build it again.\n{checked.stderr}")
        reports += json.loads(checked.stdout)
    workers = min(8, max(1, int(os.environ.get("SPU_JOBS", "8"))))
    with concurrent.futures.ThreadPoolExecutor(workers) as pool:
        laid = list(pool.map(lambda file: laid_out(spu, file), files))
    found = []
    for report, wrong in zip(reports, laid):
        codes = [gap["code"] for gap in report["missing"]]
        found.append(codes + [code for code in dict(wrong) if code not in codes])
    return found


def told(index):
    """What an index says each of its sprites lacks: {id: codes}."""
    lists = index.get("gaps", [])
    return {s["id"]: lists[s["gaps"]] for s in index["sprites"] if isinstance(s.get("gaps"), int) and s["gaps"] < len(lists)}


def tell(index, found):
    """Write what each sprite lacks into an index (`found`: codes per sprite, in the sprites' order;
    None for one not checked). Every different list is written once, and a sprite names its list."""
    lists = []
    for sprite, codes in zip(index["sprites"], found):
        if codes is None:
            sprite.pop("gaps", None)
            continue
        if codes not in lists:
            lists.append(codes)
        sprite["gaps"] = lists.index(codes)
    index["gaps"] = lists
    return index


def waiting(spu):
    """Rewrite batches/index.json: every sprite waiting in a batch, with a thumbnail.

    Smeargle's front page shows these beside the library's own, marked as in review, so what is
    being made can be seen before it is looked over. Nothing else reads it: the library is index.json.
    """
    sprites, files = [], []
    for file in sorted(BATCHES.glob("*/batch.json")):
        there, listed = file.parent, set()
        for sprite in json.loads(file.read_text())["sprites"]:
            source = there / sprite["file"]
            if not source.is_file():
                continue
            thumb = there / "thumbs" / f'{sprite["id"]}.png'
            if spu and not thumb.exists():
                thumb.parent.mkdir(parents=True, exist_ok=True)
                run(spu, "render", str(source), str(thumb))
            entry = {"id": sprite["id"], "name": sprite["name"],
                     "batch": there.name, "file": f'{there.name}/{sprite["file"]}'}
            if thumb.exists():
                entry["thumb"] = str(thumb.relative_to(BATCHES))
                listed.add(thumb)
            sprites.append(entry)
            files.append(source)
        # A sprite that left the batch (filed, or taken out) leaves no thumbnail behind.
        for old in (there / "thumbs").rglob("*.png"):
            if old not in listed:
                old.unlink()
        for empty in sorted((p for p in (there / "thumbs").rglob("*") if p.is_dir()), reverse=True):
            if not any(empty.iterdir()):
                empty.rmdir()
        if (there / "thumbs").is_dir() and not any((there / "thumbs").iterdir()):
            (there / "thumbs").rmdir()
    BATCHES.mkdir(exist_ok=True)
    index = {"format": "spu-waiting", "version": 1, "sprites": sprites}
    if spu:
        tell(index, gaps(spu, files))
    (BATCHES / "index.json").write_text(json.dumps(index, indent=1, ensure_ascii=False) + "\n")


def add(args, *, refresh=True):
    group, _, name = args.id.partition("/")
    if group not in GROUPS or not PLAIN.match(name):
        fail(f'"{args.id}" is not a library id: <group>/<file name>, group one of {", ".join(GROUPS)}')
    source = Path(args.file).expanduser()
    if not source.is_file():
        fail(f"{source} is not a file")
    if source.read_bytes()[:8] != MAGIC:
        fail(f"{source} is not an SPU file")
    spu = spu_command(args.spu)
    if spu:
        checked = subprocess.run([spu, "validate", str(source)], text=True, capture_output=True)
        if checked.returncode:
            fail(f"{source} does not pass `spu validate`:\n{checked.stdout}{checked.stderr}")
        wrong = layout(spu, source)
        if wrong and not args.as_is:
            fail(f"{source} is not laid out like a Gen 5 sprite:\n  " + "\n  ".join(wrong)
                 + "\nRedo it in that layout first (see the README), or pass --as-is to have it looked at anyway.")
    else:
        print("batch: no spu command found, so the file was not checked (--spu)", file=sys.stderr)

    there = folder(args.batch)
    batch = json.loads((there / "batch.json").read_text()) if (there / "batch.json").exists() else {
        "format": "spu-batch", "version": 1, "name": args.batch, "sprites": []}
    if args.title:
        batch["name"] = args.title
    if args.about:
        batch["note"] = args.about
    target = there / f"{args.id}.spu"
    target.parent.mkdir(parents=True, exist_ok=True)
    data = source.read_bytes()
    _, _, events = provenance.read_data(data)
    # Record the public contributor, not the account committing the batch.
    attribution = events[-1].get("attribution", {}) if events else {}
    by = args.by or attribution.get("contributor")
    if not by:
        fail("name the contributor with --by or include attribution.contributor in the last Smeargle edit")
    origin = args.origin or attribution.get("source")
    if not origin and events:
        revision = next((e["input_sha256"] for e in reversed(events) if e.get("input_sha256")), None)
        if revision:
            origin = "Smeargle input " + revision
        elif events[0]["tool"] == "new_sprite":
            origin = "Created in Smeargle"
    if not origin:
        fail("name the source or prior revision with --origin")
    change = provenance.prepare(target, data, operation="submit", by=by, origin=origin, review=args.review)
    if change:
        # Copy exactly the reviewed version, even if a live editor saves again.
        with tempfile.TemporaryDirectory(dir=target.parent) as tmp:
            staged = Path(tmp) / target.name
            shutil.copyfile(source, staged)
            if staged.read_bytes() != data:
                fail("the sprite changed during submission. Try again with the saved version")
            staged.replace(target)
        provenance.append(*change)

    entry = {"id": args.id, "name": args.name or known_names().get(args.id) or name.replace("-", " ").title(), "file": f"{args.id}.spu"}
    if args.note:
        entry["note"] = args.note
    if args.as_is:
        # Looked at as it is; `land` files it whatever its layout.
        entry["as_is"] = True
    before = f"anim/{args.id}.png"
    if (ROOT / before).exists():
        entry["before"] = before
    batch["sprites"] = [s for s in batch["sprites"] if s["id"] != args.id] + [entry]
    write(args.batch, batch)
    # Its thumbnail is drawn again from the file just put there.
    (there / "thumbs" / f"{args.id}.png").unlink(missing_ok=True)
    if refresh:
        waiting(spu)
    print(f'{entry["name"]} is in batch {args.batch} ({len(batch["sprites"])} so far)')


def queue_read(address, wait=False):
    """A question as the queue has it; None if its record is gone. With `wait`, the read is held
    until it is answered or withdrawn (a minute at a time, as the queue offers: never a sleep)."""
    while True:
        got = subprocess.run(["switchboard", "GET", address] + (["--wait", "60"] if wait else []), text=True, capture_output=True)
        if got.returncode:
            try:
                gone = json.loads(got.stderr).get("status") == 404
            except ValueError:
                gone = False
            if gone:
                return None
            fail(f"the queue could not be read:\n{got.stderr or got.stdout}")
        item = json.loads(got.stdout)
        if not wait or item["state"] != "open":
            return item


def earlier_question(name):
    """The question this batch was last asked with, as the queue has it now; None if it never was."""
    file = folder(name) / "question.json"
    return queue_read(json.loads(file.read_text())["address"]) if file.exists() else None


def send(args):
    batch = read(args.batch)
    provenance.check()
    there = folder(args.batch).relative_to(ROOT)
    # A batch asked about before is asked about again as the next round of that question. The
    # queue closes a round still waiting when the next is asked, so nothing is withdrawn here.
    follows = args.follows
    earlier = earlier_question(args.batch)
    if earlier:
        if earlier["state"] == "open" and not args.again:
            fail("this batch is in the queue, waiting to be looked at (see `answer`). `send --again` asks the next "
                 "round, about the sprites as they now are.")
        follows = follows or earlier["id"]
    for sprite in batch["sprites"]:
        if not (folder(args.batch) / sprite["file"]).is_file():
            fail(f'{sprite["file"]} is listed but is not in the batch')
    count = len(batch["sprites"])
    waiting(spu_command(args.spu))
    listing = str((BATCHES / "index.json").relative_to(ROOT))
    paths = [str(there), listing, *provenance.batch_logs(args.batch)]
    git("add", "-A", "--", *paths)
    if git("status", "--porcelain", "--", *paths):
        git("commit", "-q", "-m", f'Batch {args.batch}: {count} sprite{"" if count == 1 else "s"} to look at', "--", *paths)
    git("push", "-q", "origin", "HEAD")
    at = git("rev-parse", "HEAD")

    page = PAGE.format(name=args.batch, at=at)
    # A card is read cold, by someone who knows nothing of how the sprites were made: what this
    # is, the sprites themselves (Smeargle's review page, which hands back the answer), and the
    # one question.
    what = (f'{count} Pokémon battle sprite{" was" if count == 1 else "s were"} remade for your sprite library '
            f'(batch "{batch["name"]}") and wait for you to look at them before they are filed. The page shows '
            f'each one lit and moving; mark it Good or Redo, with a note on what is wrong.')
    note = batch.get("note", "").strip()
    if note:
        what += f" What to look at: {note}"
    if len(what) > 2000:
        what = what[:1999].rstrip() + "…"
    question = {
        "kind": "page",
        "what": what,
        "thing": {"page": page},
        "question": f"Which of these {count} sprite{'' if count == 1 else 's'} are good enough to file in the library?"
                    if count > 1 else "Is this sprite good enough to file in the library?",
    }
    if follows:
        question["follows"] = follows
    asked = subprocess.run(["switchboard", "POST", "/queue/items", "-"], input=json.dumps(question), text=True, capture_output=True)
    if asked.returncode:
        fail(f"the queue did not take the question:\n{asked.stderr or asked.stdout}")
    answer = json.loads(asked.stdout)
    if (answer.get("thing") or {}).get("page") != page:
        # A queue that does not know about pages would show a question with nothing to look at.
        subprocess.run(["switchboard", "DELETE", answer["address"]], capture_output=True)
        fail("the queue took the question without its page, so it was withdrawn")
    (folder(args.batch) / "question.json").write_text(json.dumps(
        {"id": answer["id"], "address": answer["address"], "thread": answer.get("thread"), "round": answer.get("round"),
         "page": page, "at": at, "asked": datetime.now(timezone.utc).isoformat(timespec="seconds")}, indent=2) + "\n")
    git("add", "--", str(there))
    git("commit", "-q", "-m", f"Batch {args.batch}: asked in the queue", "--", str(there))
    git("push", "-q", "origin", "HEAD")
    again = f' (round {answer["round"]})' if (answer.get("round") or 1) > 1 else ""
    print(f'Asked{again}: https://console.prof64.net/queue?card={answer["id"]}')
    print(f'The page: {page}')


def asked_answer(name, wait=False):
    if not (folder(name) / "question.json").exists():
        fail("this batch has not been sent yet (`send`)")
    question = json.loads((folder(name) / "question.json").read_text())
    item = queue_read(question["address"], wait)
    if not item:
        fail("the queue no longer has this batch's question; `send` asks again")
    return item


def answer(args):
    item = asked_answer(args.batch, args.wait)
    if item["state"] != "answered":
        print(f'Not answered yet ({item["state"]}): https://console.prof64.net/queue?card={item["id"]}')
        return
    print(json.dumps(item["answer"], indent=2, ensure_ascii=False))


def existing_entry(sprite, data, indexes):
    """An approved edit must start from the unique current, indexed version."""
    sid = sprite["id"]
    matched = provenance.ID.fullmatch(sprite["file"])
    if not matched or matched[1] != sid:
        fail(f"{sid}: invalid batch filename")
    _, _, events = provenance.read_data(data)
    revision = next((e["input_sha256"] for e in reversed(events) if "input_sha256" in e), None)
    if not revision:
        fail(f"{sid}: missing Smeargle input hash")
    found = []
    for base, index in indexes.items():
        target = base / sprite["file"]
        thumb = base / "thumbs" / f"{sid}.png"
        rows = [r for r in index["sprites"] if r["id"] == sid]
        if not rows and not target.exists():
            continue
        if (len(rows) != 1 or not target.is_file() or target.resolve() != target or thumb.resolve() != thumb
                or ROOT / rows[0]["file"] != target or ROOT / rows[0].get("thumb", "") != thumb):
            fail(f"{sid}: ambiguous or missing entry in {base}")
        found.append((base, rows[0], provenance.digest(target.read_bytes())))
    # A published sprite supersedes its starting point, even if the source
    # still matches an edit made before publication.
    if not found or found[0][2] != revision or sum(d == revision for _, _, d in found) != 1:
        fail(f"{sid}: unknown, stale or ambiguous Smeargle input")
    return found[0][:2]


def land(args):
    batch = read(args.batch)
    provenance.check()
    reviewer = getattr(args, "reviewer", None)
    if reviewer is not None and (not args.said_good or not reviewer.strip() or not reviewer.isprintable()):
        fail("--reviewer needs a public reviewer name and an explicit --said-good selection")
    if args.said_good:
        # Only the IDs approved outside the queue are filed. A named delegate
        # is recorded separately so their review isn't attributed to the owner.
        unknown = [i for i in args.said_good if stem(i) not in {stem(s["id"]) for s in batch["sprites"]}]
        if unknown:
            fail(f'not in batch {args.batch}: {", ".join(unknown)}')
        said = {"good": args.said_good}
    else:
        item = asked_answer(args.batch)
        if item["state"] != "answered":
            fail(f'the batch is not answered yet ({item["state"]})')
        said = item["answer"]
    # An answer may name sprites by the ids they had when the batch was asked about (before the groups).
    here = {stem(s["id"]): s["id"] for s in batch["sprites"]}
    now = lambda sprite_id: sprite_id if args.in_place else here.get(stem(sprite_id), sprite_id)
    good, redo = {now(i) for i in said.get("good", [])}, {now(i) for i in said.get("redo", [])}
    if args.in_place:
        ids = collections.Counter(s["id"] for s in batch["sprites"])
        if good & redo or any(ids[i] != 1 for i in good | redo):
            fail("in-place approvals must name unique, unambiguous batch IDs")
    notes = {now(i): note for i, note in said.get("notes", {}).items()}
    spu = spu_command(args.spu)
    if not spu:
        fail("landing draws thumbnails, which needs the spu command (--spu)")

    index_file = LIBRARY / "index.json"
    index = json.loads(index_file.read_text()) if index_file.exists() else {"format": "spu-library", "sprites": []}
    indexes, changed = {LIBRARY: index}, set()
    if args.in_place:
        indexes[ROOT / "sources"] = json.loads((ROOT / "sources/index.json").read_text())
    kept, landed, lacks = [], [], told(index)
    ready = []
    for sprite in batch["sprites"]:
        if sprite["id"] not in good:
            # Kept in the batch, with what was said, for whoever redoes it. (One that was
            # not marked either way is kept as it is, to be asked about again.)
            if sprite["id"] in redo:
                sprite["redo"] = notes.get(sprite["id"], "")
            kept.append(sprite)
            continue
        source = folder(args.batch) / sprite["file"]
        data = source.read_bytes()
        base, existing = existing_entry(sprite, data, indexes) if args.in_place else (LIBRARY, None)
        # Good to look at is not enough to join the library: it has to be laid out like the rest.
        wrong = [] if sprite.get("as_is") else layout(spu, source)
        if wrong:
            sprite["redo"] = "Not laid out like a Gen 5 sprite. " + " ".join(wrong)
            kept.append(sprite)
            continue
        target = base / sprite["file"]
        change = provenance.prepare(target, data, operation="approve",
                                    origin=source.relative_to(ROOT).as_posix(), by=reviewer or "tools/batch.py",
                                    basis=source, review=args.review)
        codes = gaps(spu, [source])[0]
        if existing is not None:
            # Retain the catalogue order, metadata and existing gap references.
            table = indexes[base].setdefault("gaps", [])
            old = existing.get("gaps")
            if not isinstance(old, int) or not 0 <= old < len(table) or set(table[old]) != set(codes):
                if codes not in table:
                    table.append(codes)
                existing["gaps"] = table.index(codes)
                changed.add(base)
        else:
            lacks[sprite["id"]] = codes
        ready.append((sprite, source, base, change))
    # Complete credit and lineage checks for the whole selection before moving any file.
    paths = {BATCHES / "index.json"}
    for sprite, source, base, change in ready:
        target = base / sprite["file"]
        thumb = base / "thumbs" / f'{sprite["id"]}.png'
        paths.update((target, thumb))
        target.parent.mkdir(parents=True, exist_ok=True)
        thumb.parent.mkdir(parents=True, exist_ok=True)
        provenance.append(*change)
        provenance.retire(source, "filed", "tools/batch.py")
        shutil.move(source, target)
        run(spu, "render", str(target), str(thumb))
        if not args.in_place:
            entry = {"id": sprite["id"], "name": sprite["name"], "file": sprite["file"],
                     "thumb": f'thumbs/{sprite["id"]}.png'}
            index["sprites"] = [s for s in index["sprites"] if s["id"] != sprite["id"]] + [entry]
        landed.append(sprite["name"])
    if not args.in_place:
        catalog(index)
        tell(index, [lacks.get(s["id"]) for s in index["sprites"]])
        changed.add(LIBRARY)
    for base in changed:
        index_file = base / "index.json"
        index_file.write_text(json.dumps(indexes[base], indent=1, ensure_ascii=False) + "\n")
        paths.add(index_file)

    if kept:
        batch["sprites"] = kept
        if said.get("note"):
            batch["said"] = said["note"]
        write(args.batch, batch)
        waiting(spu)
        # question.json stays: the next `send` asks about what is left, as the next round of it.
        for empty in sorted((p for p in folder(args.batch).rglob("*") if p.is_dir()), reverse=True):
            if not any(empty.iterdir()):
                empty.rmdir()
    else:
        shutil.rmtree(folder(args.batch))
        waiting(spu)
    provenance.check()
    there = folder(args.batch)
    if kept or git("ls-files", "--", str(there.relative_to(ROOT))):
        paths.add(there)
    # Include the receipts of withdrawn candidates as well as those just filed.
    paths.update(ROOT / log for log in provenance.batch_logs(args.batch))
    files = sorted(str(p.relative_to(ROOT)) for p in paths)
    git("add", "-A", "--", *files)
    how = " (called good outside the queue)" if args.said_good else ""
    if reviewer:
        how = f" (reviewed by {reviewer})"
    action = "updated in place" if args.in_place else "in the library"
    git("commit", "-q", "-m", f'Batch {args.batch}: {len(landed)} {action}{how}, {len(kept)} still in the batch',
        "--", *files)
    git("push", "-q", "origin", "HEAD")
    print(f'{action.capitalize()}: {", ".join(landed) or "none"}')
    for sprite in kept:
        if "redo" in sprite:
            print(f'To redo: {sprite["name"]}' + (f': {sprite["redo"]}' if sprite["redo"] else ""))
        elif not args.said_good:
            print(f'Not marked: {sprite["name"]}')


def remove(args):
    batch = read(args.batch)
    kept = [s for s in batch["sprites"] if s["id"] != args.id]
    if len(kept) == len(batch["sprites"]):
        fail(f'{args.id} is not in batch {args.batch}')
    source = folder(args.batch) / f"{args.id}.spu"
    provenance.retire(source, "remove", "tools/batch.py")
    source.unlink()
    batch["sprites"] = kept
    write(args.batch, batch)
    waiting(spu_command(args.spu))
    print(f'{args.id} is out of batch {args.batch} ({len(kept)} left); `send --again` asks about the rest')


def drop(args):
    batch = read(args.batch)
    provenance.check()
    earlier = earlier_question(args.batch)
    # Only a question still waiting is withdrawn: the same call on a closed one removes its record.
    if earlier and earlier["state"] == "open":
        subprocess.run(["switchboard", "DELETE", earlier["address"]], capture_output=True)
        print("Its question was withdrawn.")
    there = str(folder(args.batch).relative_to(ROOT))
    for sprite in batch["sprites"]:
        provenance.retire(ROOT / there / sprite["file"], "drop", "tools/batch.py")
    shutil.rmtree(folder(args.batch))
    waiting(spu_command(args.spu))
    listing = str((BATCHES / "index.json").relative_to(ROOT))
    if git("ls-files", "--", there):
        paths = [there, listing, *provenance.batch_logs(args.batch)]
        git("add", "-A", "--", *paths)
        git("commit", "-q", "-m", f"Batch {args.batch}: given up", "--", *paths)
        git("push", "-q", "origin", "HEAD")
    print(f"Batch {args.batch} is gone")


def shelve(args):
    index_file = LIBRARY / "index.json"
    index = catalog(json.loads(index_file.read_text()))
    index_file.write_text(json.dumps(index, indent=1, ensure_ascii=False) + "\n")
    for c in index["collections"]:
        print(c["name"], c.get("region") or c.get("introduced"), c["count"])


def survey(args):
    """Check every sprite again and write what each lacks into the three indexes; draw a thumbnail
    for each source that has none."""
    spu = spu_command(args.spu)
    if not spu:
        fail("checking sprites needs the spu command (--spu)")
    forms, counted = species(), []
    for index_file, sources in ((LIBRARY / "index.json", False), (ROOT / "sources" / "index.json", True)):
        index = json.loads(index_file.read_text())
        for sprite in index["sprites"] if sources else []:
            # Shelved as the library shelves it: a form under its species' number.
            if number(sprite["id"], forms) is not None:
                sprite["number"] = number(sprite["id"], forms)
            thumb = ROOT / "sources" / "thumbs" / f'{sprite["id"]}.png'
            if not thumb.exists():
                thumb.parent.mkdir(parents=True, exist_ok=True)
                run(spu, "render", str(ROOT / sprite["file"]), str(thumb))
            sprite["thumb"] = str(thumb.relative_to(ROOT))
        found = gaps(spu, [ROOT / s["file"] for s in index["sprites"]])
        tell(index, found)
        index_file.write_text(json.dumps(index, indent=1, ensure_ascii=False) + "\n")
        counted.append((index_file.relative_to(ROOT), found))
    waiting(spu)
    for name, found in counted:
        lacking = collections.Counter(code for codes in found for code in codes)
        print(f'{name}: {len(found)} sprites, {sum(not codes for codes in found)} with nothing missing')
        for code, n in lacking.most_common():
            print(f"  {n:5} {code}")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--spu", help="path to the spu command")
    commands = parser.add_subparsers(dest="command", required=True)
    adding = commands.add_parser("add", help="put a rebuilt sprite in a batch")
    adding.add_argument("batch")
    adding.add_argument("id", help="its library id, e.g. gen1/0001-bulbasaur")
    adding.add_argument("file", help="the .spu file")
    adding.add_argument("--by", help="public name of the contributor, if not signed in Smeargle")
    adding.add_argument("--origin", help="source and revision if not recorded in Smeargle")
    adding.add_argument("--review", help="public reason for changing existing credits or replacing a prior version")
    adding.add_argument("--name", help="what it is called, when the library does not have it yet")
    adding.add_argument("--note", help="what to look at: shown beside the sprite")
    adding.add_argument("--title", help="what the batch is called")
    adding.add_argument("--about", help="a line about the whole batch")
    adding.add_argument("--as-is", action="store_true", help="take it although it is not laid out like a Gen 5 sprite")
    adding.set_defaults(act=add)
    sending = commands.add_parser("send", help="commit, push, and ask in the queue")
    sending.add_argument("batch")
    sending.add_argument("--again", action="store_true", help="ask the next round although the last is still waiting")
    sending.add_argument("--follows", help="the earlier question this is the next round of (its id or address), "
                                           "when the batch is a redo of one sent under another name")
    sending.set_defaults(act=send)
    answering = commands.add_parser("answer", help="what was answered")
    answering.add_argument("batch")
    answering.add_argument("--wait", action="store_true", help="hold until it is answered or withdrawn")
    answering.set_defaults(act=answer)
    landing = commands.add_parser("land", help="file the good ones in the library, keep the rest to redo")
    landing.add_argument("batch")
    landing.add_argument("--in-place", action="store_true", help="update each exact Smeargle input in the library or sources, without promoting a source")
    landing.add_argument("--review", help="public reason to approve a change to released credits")
    landing.add_argument("--said-good", nargs="+", metavar="ID",
                         help="file only these IDs approved outside the queue and leave the rest waiting")
    landing.add_argument("--reviewer", help="public reviewer for --said-good when the owner delegated review")
    landing.set_defaults(act=land)
    removing = commands.add_parser("remove", help="take one sprite back out of a batch")
    removing.add_argument("batch")
    removing.add_argument("id")
    removing.set_defaults(act=remove)
    dropping = commands.add_parser("drop", help="withdraw the batch's question and delete the batch")
    dropping.add_argument("batch")
    dropping.set_defaults(act=drop)
    shelving = commands.add_parser("shelve", help="rewrite the library's groups in its index (land does it too)")
    shelving.set_defaults(act=shelve)
    surveying = commands.add_parser("gaps", help="check every sprite against the schema again, and say in the indexes what each lacks")
    surveying.set_defaults(act=survey)
    args = parser.parse_args()
    try:
        args.act(args)
    except ValueError as error:
        fail(str(error))


if __name__ == "__main__":
    main()
