#!/usr/bin/env python3
"""Trace an SPU's sources, edits and surviving pieces without rewriting its art.

    python3 tools/provenance.py show gen1/0025-pikachu
    python3 tools/provenance.py show gen1/0025-pikachu --piece drawing/portrait/portrait
    python3 tools/provenance.py compare gen1/0025-pikachu candidate.spu
    python3 tools/provenance.py check
"""
import argparse
import json
import re
import subprocess
from collections import Counter
from datetime import datetime, timezone
from functools import lru_cache
from hashlib import sha256
from pathlib import Path

if __package__:
    from .components import components
    from .piece_history import history
    from .spufile import Sprite
else:
    from components import components
    from piece_history import history
    from spufile import Sprite

ROOT = Path(__file__).resolve().parents[1]
BASE = "741f7dc5c5938cdd3dc7ff52fa3a6a6486e5b2ae"
BASELINE = "provenance/baseline.json"
BASELINE_HASH = "18a7d1eaf8f961ad7cfcc38511ccdd505b593f0a0d05bce8b098b64e466badf4"
ID = re.compile(r"(?:sources/|batches/[a-z0-9][a-z0-9._-]*/)?((?:gen[1-9]|torren|tandor)/[a-z0-9][a-z0-9._-]*)\.spu")


def digest(data):
    return sha256(data).hexdigest()


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def relative(path):
    path = Path(path)
    if not path.is_absolute():
        path = ROOT / path
    name = path.relative_to(ROOT).as_posix()
    if not ID.fullmatch(name) or path.resolve() != path:
        raise ValueError(f"Invalid library path: {name}")
    return name


def log_path(name):
    return ROOT / "provenance" / (ID.fullmatch(name)[1] + ".jsonl")


@lru_cache(maxsize=1)
def baseline():
    return json.loads((ROOT / BASELINE).read_text())["files"]


def saved(path):
    return [json.loads(line) for line in path.read_text().splitlines()] if path.exists() else []


def current(name):
    for event in reversed(saved(log_path(name))):
        if event["path"] == name:
            return event["after"]
    return baseline().get(name)


def read_data(data):
    sprite = Sprite.parse(data)
    credits = json.loads(sprite.extra("credits.json") or "{}").get("credits", [])
    if not isinstance(credits, list) or any(not isinstance(row, dict) or not row.get("name", "").strip()
                                            or not row.get("part") or not row.get("role") for row in credits):
        raise ValueError("Incomplete credits")
    history = json.loads(sprite.extra("provenance.json") or '{"version":1,"events":[]}')
    if history.get("version") != 1 or not isinstance(history.get("events"), list):
        raise ValueError("Unsupported Smeargle provenance")
    events = history["events"]
    for event in events:
        if (event.get("actor", {}).get("kind") not in ("person", "agent")
                or not event.get("tool") or not isinstance(event.get("changes"), list)):
            raise ValueError("Incomplete Smeargle event")
    return sprite, credits, events


def evidence(sprite):
    """What the file actually records. Avoid guessing an artist from the operator."""
    imports, legacy = {}, []
    for key, value in sprite.extras:
        if key.startswith("import/") and key.endswith(".json"):
            meta = json.loads(value)
            imports[key] = {k: v for k, v in meta.items() if k not in ("drawings", "parts", "looks")}
        elif key.startswith(("source/", "source-projects/", "gen5/", "legacy/", "history/")) or key.endswith(
                ("-provenance.json", "-source.json", "-coverage.json")):
            legacy.append({"path": key, "sha256": digest(value)})
    return {"imports": imports, "embedded_sources": legacy}


def recipes(name):
    sid = ID.fullmatch(name)[1]
    paths = [ROOT / "tools" / area / (sid + ".py") for area in ("lighting", "motion")]
    group, slug = sid.split("/")
    poses = ROOT / "tools/motion" / group / "poses" / slug
    paths.extend(sorted(poses.glob("*")))
    return {p.relative_to(ROOT).as_posix(): digest(p.read_bytes()) for p in paths
            if p.is_file() and not p.is_symlink() and p.suffix in {".py", ".txt", ".png", ".json"}}


def verify_poses():
    """Grandfather legacy poses. Match new receipts to the final PNGs and prompts."""
    for receipt in (ROOT / "tools/motion").glob("*/poses/*/*.provenance.json"):
        prefix = receipt.name.removesuffix(".provenance.json")
        fields = json.loads(receipt.read_text())
        for suffix, key in ((".png", "output_sha256"), (".prompt.txt", "prompt_file_sha256")):
            if key == "prompt_file_sha256" and not fields.get(key):
                continue
            if fields.get(key) != digest(receipt.with_name(prefix + suffix).read_bytes()):
                raise ValueError(f"{receipt}: {suffix} does not match its record")


def pixel_overlap(left, right):
    """Count exact, visible index/opacity matches at the same local coordinates.

    Resized drawings have no reliable alignment. A changed palette is measured
    separately. These counts cannot establish who drew a pixel.
    """
    if left[0] != right[0]:
        return {"resized": True}
    a, b = left[1], right[1]
    return {"visible_before": sum(bool(x) for x in a[2::4]),
            "visible_after": sum(bool(x) for x in b[2::4]),
            "same_index_and_opacity": sum(1 for i in range(0, len(a), 4)
                                          if a[i+2] and a[i:i+4] == b[i:i+4])}


def compare(old, new):
    """Diff direct components, preserving unchanged reuse separately from dependency changes."""
    old_sprite, before, _ = read_data(old) if old else (None, [], [])
    new_sprite, after, _ = read_data(new)
    left, right = {}, {}
    a = components(old_sprite, pixels_by_key=left) if old_sprite else {}
    b = components(new_sprite, pixels_by_key=right)
    changes, surviving, moved = {}, Counter(), {}
    pixels = {}
    for key, item in a.items():
        if "pixels_sha256" in item:
            pixels.setdefault(item["pixels_sha256"], []).append(key)
    for key in sorted(a.keys() | b.keys()):
        x, y = a.get(key), b.get(key)
        if x == y:
            surviving[x["section"]] += 1
            continue
        changes[key] = {"before": x and x["sha256"], "after": y and y["sha256"]}
        if key in left and key in right:
            changes[key]["pixels"] = pixel_overlap(left[key], right[key])
        if x and y and x["sha256"] == y["sha256"]:
            changes[key]["links_changed"] = True
        if y and y.get("pixels_sha256") in pixels:
            moved[key] = pixels[y["pixels_sha256"]]
    return {"pieces": changes, "unchanged_by_section": dict(surviving), "matching_drawings": moved,
            "credits_removed_or_edited": [row for row in before if row not in after],
            "credits_added_or_edited": [row for row in after if row not in before]}


def validate_file(name, data):
    if current(name) != (digest(data) if data is not None else None):
        raise ValueError(f"{name}: unrecorded revision. Run tools/provenance.py record before continuing.")


def basis_for(name, events):
    """Use exact input if known. A comparison version alone is not a claim of ancestry."""
    sid = ID.fullmatch(name)[1] + ".spu"
    revision = next((e["input_sha256"] for e in reversed(events) if e.get("input_sha256")), None)
    if revision:
        for candidate in (name, sid, "sources/" + sid):
            if current(candidate) == revision:
                return ROOT / candidate
    return None


def append(name, event):
    journal = log_path(name)
    journal.parent.mkdir(parents=True, exist_ok=True)
    event.update(path=name, time=datetime.now(timezone.utc).isoformat(timespec="seconds"))
    with journal.open("a", encoding="utf-8") as file:
        file.write(json.dumps(event, ensure_ascii=False, separators=(",", ":"), sort_keys=True) + "\n")
    return journal


def prepare(path, data, *, operation, origin, by, review=None, basis=None, in_place=False):
    """Validate a proposed change without writing any part of it."""
    name = relative(path)
    target = ROOT / name
    old = target.read_bytes() if target.exists() else None
    if in_place:
        old = git("show", "HEAD:" + name) if current(name) else None
    validate_file(name, old)
    if old == data and operation != "approve":
        return
    sprite, credits, events = read_data(data)
    if not credits:
        raise ValueError(f"{name}: add source and author credits in Smeargle before recording")
    if not by.strip() or not origin.strip():
        raise ValueError("Name the contributor or tool and the source of the work")
    sid = ID.fullmatch(name)[1] + ".spu"
    comparison = old
    parent = basis
    if not parent and operation in ("submit", "record"):
        parent = basis_for(name, events)
    parent_data = None
    if parent is not None:
        parent_name = relative(parent)
        if ID.fullmatch(parent_name)[1] != ID.fullmatch(name)[1]:
            raise ValueError("Mismatched sprite IDs")
        parent_data = old if name == parent_name else (ROOT / parent_name).read_bytes()
        validate_file(parent_name, parent_data)
        if operation == "approve" and data != parent_data:
            raise ValueError(f"{name}: the reviewed file changed")
    # When promoting an unchanged batch file, measure against the released
    # version. Keep the exact input separately from this comparison.
    prior = [old] if old else []
    if name.startswith("batches/") or (not name.startswith("sources/") and old is None):
        for candidate in (sid, "sources/" + sid):
            if candidate != name and (ROOT / candidate).is_file():
                existing = (ROOT / candidate).read_bytes()
                validate_file(candidate, existing)
                prior.append(existing)
                if comparison is None:
                    comparison = existing
                break
    if parent_data is not None and parent_data not in prior:
        prior.append(parent_data)
    diff = compare(comparison, data)
    # A rebuild from an older source must account for the current library's credits too.
    for version in prior:
        _, inherited, previous = read_data(version)
        for row in inherited:
            if row not in credits and row not in diff["credits_removed_or_edited"]:
                diff["credits_removed_or_edited"].append(row)
        if events[:len(previous)] != previous and (version == parent_data or not (review or "").strip()):
            raise ValueError(f"{name}: earlier edit history lost. Preserve the journal or document an independent replacement.")
    if diff["credits_removed_or_edited"] and not (review or "").strip():
        raise ValueError(f"{name}: credits would change or disappear. Compare both versions and document "
                         "the attribution decision with --review. The size of an edit cannot decide this.")
    event = dict(before=digest(old) if old else None, after=digest(data), operation=operation, by=by,
                 origin=origin, credits=credits, editor_events=len(events), **evidence(sprite))
    if comparison:
        event["compared_to"] = digest(comparison)
    if parent is not None:
        event["basis"] = parent_name
        event["basis_sha256"] = digest(parent_data)
    if review:
        event["credit_review"] = review.strip()
    # A batch may be revised before the first push. Save the journal for
    # superseded work even if the next version started from another source.
    if old and name.startswith("batches/"):
        earlier = read_data(old)[2]
        if earlier and events[:len(earlier)] != earlier:
            event["superseded_editor_events"] = earlier
    if not name.startswith("sources/"):
        event["recipe_files"] = recipes(name)
    # Exact revisions are already stored in Git. Avoid copying every drawing's hash on first import.
    event["diff"] = diff if comparison else {"created": len(diff["pieces"])}
    return name, event


def record(path, data, **options):
    """Bind a revision before the caller writes/moves it. Never write an SPU here."""
    change = prepare(path, data, **options)
    if change:
        return append(*change)


def retire(path, operation, by):
    name = relative(path)
    data = (ROOT / name).read_bytes()
    validate_file(name, data)
    event = dict(before=digest(data), after=None, operation=operation, by=by, origin=name)
    if operation != "filed":
        event["withdrawn_editor_events"] = read_data(data)[2]
    return append(name, event)


def batch_logs(batch):
    # Include withdrawn candidates, which are no longer in batch.json.
    return sorted(str(p.relative_to(ROOT)) for p in (ROOT / "provenance").glob("*/*.jsonl")
                  if any(e["path"].startswith(f"batches/{batch}/") for e in saved(p)))


def show(path, piece=None, all_pieces=False):
    name = relative(path)
    data = path.read_bytes()
    validate_file(name, data)
    sprite, credits, edits = read_data(data)
    sid = ID.fullmatch(name)[1]
    out = {"path": name, "sha256": digest(data), "credits": credits,
           "editor_events": edits, "library_events": saved(log_path(name)), **evidence(sprite)}
    out["baseline"] = {"commit": BASE, "files": {k: v for k, v in baseline().items() if k.endswith(sid + ".spu")},
                       "limits": "Pre-existing authorship is only known to the extent recorded by source files and credits."}
    out["related_recipe_files"] = recipes(name)
    out["git_history"] = git("log", "--follow", "--format=%H %aI %an %s", "--", name).decode().splitlines()
    records = components(sprite)
    out["counts"] = dict(Counter(k.split("/")[0] for k in records))
    if piece:
        if piece not in records:
            raise ValueError(f"No component {piece}. List keys with --pieces.")
        found, pending = {}, [piece]
        while pending:
            key = pending.pop()
            if key in found:
                continue
            found[key] = records[key]
            pending.extend(found[key].get("dependencies", []))
            pending.extend(found[key].get("evidence", []))
        out["pieces"] = found
        out["piece_history"] = history(ROOT, name, piece)
    elif all_pieces:
        out["pieces"] = records
    return out


def check(against=None):
    """Replay the append-only ledger. Even uncatalogued files must have a receipt."""
    if digest((ROOT / BASELINE).read_bytes()) != BASELINE_HASH:
        raise ValueError("Frozen baseline changed")
    verify_poses()
    previous = set()
    if against:
        if not re.fullmatch(r"[0-9a-f]{40}", against):
            raise ValueError("Expected a full comparison commit")
        for file in git("diff", "--name-only", "--diff-filter=MDT", "--no-renames", against, "--",
                        "provenance").decode().splitlines():
            if not (ROOT / file).read_bytes().startswith(git("show", f"{against}:{file}")):
                raise ValueError(f"Earlier history changed: {file}")
        for file in git("diff", "--name-only", "--diff-filter=AM", "--no-renames", against,
                        "--", "tools/motion/*/poses/*/*.prompt.txt").decode().splitlines():
            prefix = file.removesuffix(".prompt.txt")
            if (ROOT / (prefix + ".png")).is_file() and not (ROOT / (prefix + ".provenance.json")).is_file():
                raise ValueError(f"{file}: keep the matching pose receipt with this prompt")
        previous = set(git("diff", "--name-only", "--diff-filter=M", "--no-renames", against,
                           "--", "*.spu").decode().splitlines())
    state = dict(baseline())
    latest = {}
    for log in (ROOT / "provenance").rglob("*.jsonl"):
        for event in saved(log):
            name = relative(event["path"])
            if log_path(name) != log or event["before"] != state.get(name):
                raise ValueError(f"{name}: broken history")
            if not all(isinstance(event.get(k), str) and event[k].strip()
                       for k in ("time", "by", "origin", "operation")):
                raise ValueError(f"{name}: incomplete record")
            if event["after"] is None:
                if not state.get(name) or event["operation"] not in ("remove", "drop", "filed"):
                    raise ValueError(f"{name}: unexplained deletion")
                del state[name]
                latest.pop(name, None)
                continue
            if not re.fullmatch("[0-9a-f]{64}", event["after"]) or not event["credits"]:
                raise ValueError(f"{name}: missing hash or credits")
            if event.get("basis") and state.get(event["basis"]) != event["basis_sha256"]:
                raise ValueError(f"{name}: wrong input")
            if not isinstance(event.get("diff"), dict):
                raise ValueError(f"{name}: missing change summary")
            if event["diff"].get("credits_removed_or_edited") and not event.get("credit_review", "").strip():
                raise ValueError(f"{name}: missing credit review")
            state[name] = event["after"]
            latest[name] = event
    actual = {relative(p) for p in ROOT.rglob("*.spu")}
    if actual != set(state):
        raise ValueError(f"Missing or unrecorded files: {sorted(actual ^ set(state))}")
    for name, expected in state.items():
        data = (ROOT / name).read_bytes()
        if digest(data) != expected:
            raise ValueError(f"{name}: file differs from the recorded revision")
        if name in latest:
            _, credits, events = read_data(data)
            if latest[name]["credits"] != credits or latest[name]["editor_events"] != len(events):
                raise ValueError(f"{name}: recorded credits or editor history do not match")
            if name in previous:
                old = git("show", f"{against}:{name}")
                _, prior, edits = read_data(old)
                removed = [row for row in prior if row not in credits]
                new_events = saved(log_path(name))
                # A review must relate to this change, never an earlier release.
                start = next((i for i, e in reversed(list(enumerate(new_events)))
                              if e["path"] == name and e["before"] == digest(old)), None)
                if start is None:
                    raise ValueError(f"{name}: missing revision from {against}")
                reviews = [e for e in new_events[start:] if e["path"] == name and e.get("credit_review", "").strip()]
                if any(not any(row in e.get("diff", {}).get("credits_removed_or_edited", [])
                               for e in reviews) for row in removed):
                    raise ValueError(f"{name}: removed credit without a matching review")
                if events[:len(edits)] != edits and not reviews:
                    raise ValueError(f"{name}: previous editor history lost without review")
    return len(state)


def resolve(value):
    path = Path(value)
    if not value.endswith(".spu"):
        path = Path(value + ".spu")
        if not (ROOT / path).is_file():
            path = Path("sources") / path
    return ROOT / relative(path)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="cmd", required=True)
    view = sub.add_parser("show", help="show a sprite's evidence and history")
    view.add_argument("sprite")
    view.add_argument("--piece", help="one component and the pieces it references")
    view.add_argument("--pieces", action="store_true", help="all components and their hashes")
    diff = sub.add_parser("compare", help="compare the actual contents of two versions")
    diff.add_argument("sprite")
    diff.add_argument("candidate")
    audit = sub.add_parser("check", help="verify all recorded files")
    audit.add_argument("--against", help="require the history at this commit to remain intact")
    edit = sub.add_parser("record", help="record an in-place Smeargle edit or a new credited source")
    edit.add_argument("file")
    edit.add_argument("--by", required=True, help="public contributor or tool name")
    edit.add_argument("--origin", required=True, help="public source and revision, or original work")
    edit.add_argument("--review", help="public explanation for a credit change or independent replacement")
    args = parser.parse_args()
    try:
        if args.cmd == "check":
            print(f"Verified {check(args.against)} sprite files.")
        elif args.cmd == "show":
            print(json.dumps(show(resolve(args.sprite), args.piece, args.pieces), indent=2, ensure_ascii=False))
        elif args.cmd == "compare":
            print(json.dumps(compare(resolve(args.sprite).read_bytes(), Path(args.candidate).read_bytes()),
                             indent=2, ensure_ascii=False))
        elif args.cmd == "record":
            path = ROOT / relative(args.file)
            journal = record(path, path.read_bytes(), operation="record", origin=args.origin,
                             by=args.by, review=args.review, in_place=True)
            if journal:
                print(f"Commit {path.relative_to(ROOT)} and {journal.relative_to(ROOT)} together.")
    except (ValueError, OSError, subprocess.CalledProcessError) as e:
        parser.error(str(e))


if __name__ == "__main__":
    main()
