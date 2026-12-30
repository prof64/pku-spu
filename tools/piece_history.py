"""Follow one SPU component through committed versions, including old filenames."""
import json
import struct
import subprocess
import zlib

if __package__:
    from .components import components
    from .spufile import Sprite
else:
    from components import components
    from spufile import Sprite


def _revisions(root, name):
    # Raw diffs supply the exact blob at each path, including on either side
    # of a rename. NUL separators keep old filenames and author names intact.
    log = subprocess.check_output([
        "git", "--literal-pathspecs", "log", "--follow", "--raw", "--no-abbrev", "-z",
        "--no-color", "--no-notes", "--no-show-signature",
        "--format=%H%x00%an%x00%aI%x00%cn%x00%cI", "--", name,
    ], cwd=root)
    fields = iter(log.decode(errors="replace").split("\0"))
    for commit in fields:
        if not commit:
            continue
        row = dict(commit=commit, git_author=next(fields), authored_at=next(fields),
                   git_committer=next(fields), committed_at=next(fields))
        _, _, _, blob, status = next(fields).split()
        if status[0] in ("R", "C"):
            row["previous_path"] = next(fields)
        row["path"] = next(fields)
        row["git_blob"] = None if status == "D" else blob
        yield row


def _snapshot(data, piece):
    # A legacy file we cannot decode tells us nothing about presence or absence.
    try:
        sprite = Sprite.parse(data)
        pieces = components(sprite)
        credits = json.loads(sprite.extra("credits.json") or "{}").get("credits", [])
        stored = piece
        fields = piece.split("/")
        if piece not in pieces and len(fields) >= 2 and fields[0] in ("view", "layer", "drawing", "lighting", "animation"):
            # Before PKU's schema, the same battle views were called front and back.
            if fields[1] in ("battle-front", "battle-back") and sprite.find(sprite.views, fields[1]) is None:
                fields[1] = fields[1].removeprefix("battle-")
                stored = "/".join(fields)
        item = pieces.get(stored)
        if not item:
            return {"present": False}
        section = item["section"]
        scoped = [r for r in credits if r.get("part", "all") in ("all", section)]
        row = dict(present=True, sha256=item["sha256"], section=section, section_credits=scoped)
        if stored != piece:
            row["stored_as"] = stored
        if "pixels_sha256" in item:
            row["pixels_sha256"] = item["pixels_sha256"]
        return row
    except (ValueError, KeyError, IndexError, TypeError, AttributeError, struct.error, zlib.error) as error:
        return {"present": None, "unknown": str(error)}


def history(root, name, piece):
    """Oldest first. Git identities describe commits. Credits describe a section
    of the sprite and do not establish who made a particular drawing or key."""
    result, cache = [], {None: {"present": False}}
    previous = None
    for revision in reversed(list(_revisions(root, name))):
        blob = revision["git_blob"]
        if blob not in cache:
            data = subprocess.check_output(["git", "cat-file", "blob", blob], cwd=root)
            cache[blob] = _snapshot(data, piece)
        state = cache[blob]
        if state != previous or "previous_path" in revision:
            result.append({**revision, **state})
        previous = state
    return result
