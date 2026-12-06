#!/usr/bin/env python3
"""Give a library sprite more animations: write poses once, get both views, and check every tick.

    tools/animate.py rest   black2-white2/0025-pikachu.spu           every part at rest, per view (to plan from)
    tools/animate.py build  tools/motion/black2-white2/0025-pikachu.py out.spu
    tools/animate.py check  out.spu          every tick of every new animation: loose pieces, the frame's
                                             edge, the ground, and that a move ends where the Idle rests
    tools/animate.py sheet  out.spu Attack attack.png [--lit field]   front row and back row, 8 ticks

The animations every library sprite has, how a game picks one and how they connect, are in
docs/animations.md (Idle, Attack, Special, Hit, Faint, Sleep with Fall Asleep and Wake Up, and animations of a
sprite's own moves, named after the move).

Every change goes through Smeargle's tools (the `smeargle` command must be on PATH). A sprite's motion is
written down as a small Python file in tools/motion/<collection>/:

  SPRITE   the library sprite to start from, relative to this repository
  GROUPS   {name: dict(front=[parts], back=[parts], pivot=dict(front=(x, y), back=(x, y)), parent=name)}
           Parts that move as one rigid piece about a pivot (sprite coordinates at rest: x right, y down,
           the floor at y = 0). A group follows its parent. Every part in no group follows "all", whose
           pivot is the feet: (0, 0) unless PIVOT = dict(front=(x, y), back=(x, y)) says otherwise.
           The two views are different drawings with different part names: `rest` lists them.
  SWAPS    {name: dict(front=(part, {state: drawing}), back=(part, {state: drawing}))}, a view left out
           where it has no such part: eyes open and closed, a mouth open and shut.
  FOE      which way the foe is on screen, per view. Default dict(front=(-1, 0.4), back=(1, -0.4)).
  DRAWINGS new pictures a part can show, for a pose its art does not have (down on all fours, lying
           flat, eyes squeezed shut, a mouth wide open) or for a new part:
           {id: dict(front=dict(rows=[...], x=, y=), back=dict(copy=(drawing, view), mirror="horizontal",
           pixels=[[x, y, color], ...]))}. rows: color numbers, "." empty, top-left at (x, y) in the
           part's coordinates; copy: start from another drawing's picture, then pixels change single
           pixels (color None erases). Name a drawing after the one it stands in for plus what it is
           ("karada-fours", "atama-dizzy"), so the sprite's lighting rules for that drawing cover it.
           image="file.png" (in the sprite's palette colors) instead of rows: the picture, top-left at (x, y).
  PARTS    new parts, hidden unless a pose shows them (an effect: sparks, a splash, dust, an impact star;
           an extra limb): {id: dict(name=, z=dict(front=, back=), at=dict(front=(x, y), back=(x, y)))}.
           z: in front of (higher) or behind the sprite's own parts, whose z the `rest` command lists;
           at: where the part's origin sits at rest. Show one with a SWAPS state, move it with a group.
  LIGHTING additions to the sprite's lighting file (tools/lighting/...), for the new pixels:
           dict(MATERIALS=[...], RULES=[...], GLOW=[...], KEEP_TOP=[...]), in that file's own form. After
           drawing, the whole sprite is lit again from its lighting file plus these, so new drawings get
           materials and facing like the rest (an effect that gives off light: its own material and GLOW).
  POSES    whole-body drawings for poses the art cannot reach by moving its parts (on all fours, lying
           fainted), drawn by tools/pose.py from the sprite itself: {name: dict(front="poses/<sprite>/<name>-front.png",
           back=..., at=dict(front=(dx, dy), back=...), keep=dict(front=[parts], back=[parts]),
           looks={"female": dict(front=png, back=png)})}. A pose with "body": name shows that drawing on the
           part "pose" and hides every part of the art except `keep` (a flame that goes on flickering on its own
           part; move it with its group to where the drawing puts it). The drawing's bottom middle sits where the
           art's lowest point is at rest, moved by `at`. `looks`: the drawing to show instead in that look, when
           the look changes something the pose shows (Pikachu's female tail, closed eyes). PNG paths are relative
           to the motion file; the PNGs hold the sprite's own palette colors.
  MOVES    {"Attack": dict(length=54, loop=False, poses=[(tick, pose), ...]), ...}
           loop=(from, to): the ticks it repeats while held (docs/animations.md; the SPU spec's "Playing
           animations"); True: all of it; none: a one-shot. A faint holds on its last pose unless told otherwise.
           cues=[(tick, "strike")]: named moments a game times its logic by (strike, release, down).
           A move in parts: dict(way_in=dict(length, poses, cues), loop=dict(...), way_out=dict(...)): joined
           into one timeline whose loop is the middle part (Sleep: falling asleep, breathing, waking up).
  RETIRE   [animation ids] the sprite had and this file replaces: taken out when it is built.
  CUES     {animation id: [(tick, "strike"), ...]}: cues for animations this file keeps rather than builds
           (an approved Attack that is already in the sprite); a built move takes its cues from MOVES.
           Each pose is held from its tick to the next one (Gen 5 moves in held poses). A pose is
           {group or "all": dict(f=, d=, turn=, sx=, sy=, x=, y=, rot=), swap name: state}:
             f     pixels toward the foe            d     pixels down (negative: up)
             turn  degrees leaning toward the foe (negative: away). The same number in both views.
             sx, sy  squash and stretch about the pivot
             x, y, rot  screen pixels and screen degrees (clockwise), when one view needs its own
           and any of it per view: {"tail": dict(front=dict(rot=20), back=dict(rot=-35))}.
           {} is the rest pose: the Idle's first tick. Start every move on it, and end Attack and Hit on it.

Rotating a head or a body ruins its pixels: slide and squash those, and turn only what is thin (ears,
tails, arms, wings) or a whole body in one go (a fall). Keep feet planted unless the move lifts them.
Where a move needs a pose the art does not have, have it drawn (tools/pose.py, POSES) instead of forcing
the old one; hand-placed pixels (DRAWINGS) suit small changes only (eyes shut, a mouth opened).
"""
import sys, os, json, math, shutil, importlib.util, subprocess, types, collections

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def _client():
    out = subprocess.run([os.environ.get("SMEARGLE", "smeargle"), "python"], capture_output=True, text=True)
    if out.returncode != 0:
        sys.exit("The `smeargle` command is needed (Smeargle's engine): " + out.stderr.strip())
    mod = types.ModuleType("smeargle"); exec(out.stdout, mod.__dict__); return mod

import views
from views import BATTLE
_smeargle = _client()
# Motion and lighting files call the two battle views front and back (tools/views.py).
Sprite, SmeargleError = views.short_names(_smeargle.Sprite), _smeargle.SmeargleError
FOE = dict(front=(-1.0, 0.4), back=(1.0, -0.4))
BASE = dict(f=0, d=0, turn=0, sx=1.0, sy=1.0, x=0, y=0, rot=0)


STANDARD = ("attack", "special", "hit", "faint", "sleep")


def slug(name):
    """An animation's id from its name: lowercase, words joined by hyphens, other punctuation dropped, as
    PokeAPI names moves ("Roar of Time" -> roar-of-time, "King's Shield" -> kings-shield)."""
    s = "".join(c for c in name.lower().replace(" ", "-") if c.isalnum() or c == "-")
    return "-".join(w for w in s.split("-") if w)


def joined(name, move):
    """A move given in parts (way_in, loop, way_out: each with its length, poses and cues) as one timeline whose
    loop section is the middle part; any other move as it is."""
    if not any(k in move for k in ("way_in", "way_out")) or not isinstance(move.get("loop"), dict):
        return move
    out = {k: v for k, v in move.items() if k not in ("way_in", "loop", "way_out")}
    poses, cues, at, loop = [], [], 0, None
    for part in ("way_in", "loop", "way_out"):
        p = move.get(part)
        if not p: continue
        if part == "loop": loop = [at, at + p["length"]]
        poses += [(at + t, pose) for t, pose in p["poses"]]
        cues += [(at + t, c) for t, c in p.get("cues", [])]
        at += p["length"]
    if loop is None: sys.exit(f"{name}: a move in parts needs its loop part")
    out.update(length=at, poses=poses, loop=loop, cues=cues + list(move.get("cues", [])))
    return out


def load(path):
    spec = importlib.util.spec_from_file_location("motion", path)
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod); return mod


class Rig:
    """A sprite open in Smeargle, and where every part is at rest (the Idle's first tick)."""

    def __init__(self, file):
        self.file = file
        self.s = Sprite(file, agent=os.environ.get("SMEARGLE_AGENT", "Claude Code"))
        o = self.s.overview()
        self.views = [v["id"] for v in o["views"] if v["id"] in BATTLE]
        self.canvas = {v["id"]: v["canvas"] for v in o["views"]}
        idle = o["animations"][0]["id"]
        self.idle = idle
        self.rest = {}; self.flicker = {}
        for view, m in self.s.read_animation(animation=idle)["views"].items():
            self.rest[view] = collections.OrderedDict()
            for tr in m["tracks"]:
                r = dict(drawing=tr["drawings"][0][1] if tr.get("drawings") else None, z=tr["z"][0][1] if tr.get("z") else 0.0)
                if "x" in tr:
                    first = lambda k, d: tr[k][0][1] if tr.get(k) else d
                    r.update(x=first("x", 0.0), y=first("y", 0.0), rot=first("rotation", 0.0), sx=first("scaleX", 1.0), sy=first("scaleY", 1.0))
                self.rest[view][tr["part"]] = r
                # a flame, a light or a puff the Idle keeps flickering (its drawing swapped every few ticks,
                # its glow following): the new animations keep that going
                quick = [k for k in tr.get("drawings") or [] if k[0] < 60]
                if len(quick) >= 3 or tr.get("emission"):
                    self.flicker.setdefault(view, {})[tr["part"]] = dict(drawings=tr.get("drawings") if len(quick) >= 3 else None, emission=tr.get("emission"))

    def close(self):
        subprocess.run([os.environ.get("SMEARGLE", "smeargle"), "close", self.file], capture_output=True)

    # ---------------------------------------------------------------- poses to tracks
    def solve(self, spec, view, pose):
        """One pose in one view: {part: dict(x, y, rot, sx, sy, drawing)}."""
        groups = getattr(spec, "GROUPS", {})
        foe = getattr(spec, "FOE", FOE)[view]
        side = -1.0 if foe[0] < 0 else 1.0                        # leaning toward the foe: which way on screen
        root = getattr(spec, "PIVOT", {}).get(view, (0.0, 0.0))
        member = {}
        for name, g in groups.items():
            for part in g.get(view, []):
                if part not in self.rest[view]: sys.exit(f'{view}: group "{name}" names a part "{part}" the sprite does not have')
                member[part] = name

        def of(name):
            v = pose.get(name, {})
            if "front" in v or "back" in v: v = v.get(view, {})
            return dict(BASE, **v)

        def matrix(name):
            """(a, b, c, d, tx, ty, degrees, sx, sy): where a point at rest goes, through this group and its parents."""
            p = of(name)
            px, py = root if name == "all" else groups[name]["pivot"][view]
            th = side * p["turn"] + p["rot"]
            c, s = math.cos(math.radians(th)), math.sin(math.radians(th))
            a, b, cc, d = c * p["sx"], s * p["sx"], -s * p["sy"], c * p["sy"]
            tx = px - (a * px + cc * py) + foe[0] * p["f"] + p["x"]
            ty = py - (b * px + d * py) + foe[1] * p["f"] + p["d"] + p["y"]
            own = (a, b, cc, d, tx, ty, th, p["sx"], p["sy"])
            if name == "all": return own
            A = matrix(groups[name].get("parent") or "all")
            return (A[0] * a + A[2] * b, A[1] * a + A[3] * b, A[0] * cc + A[2] * d, A[1] * cc + A[3] * d,
                    A[0] * tx + A[2] * ty + A[4], A[1] * tx + A[3] * ty + A[5], A[6] + th, A[7] * p["sx"], A[8] * p["sy"])

        swaps = {}
        for name, per in getattr(spec, "SWAPS", {}).items():
            if view in per and name in pose:
                part, states = per[view]
                if pose[name] not in states: sys.exit(f'{name}: no state "{pose[name]}" (it has {", ".join(states)})')
                swaps[part] = states[pose[name]]
        # "body" names a drawn whole-body pose; an older motion file may have a group or a swap of that
        # name instead, which keeps working as one
        poses = getattr(spec, "POSES", {})
        body = pose.get("body") if isinstance(pose.get("body"), str) and pose.get("body") in poses else None
        if isinstance(pose.get("body"), str) and not body and "body" not in getattr(spec, "SWAPS", {}):
            sys.exit(f'"body": no pose "{pose.get("body")}" in POSES')
        keep = set()
        if body:
            keep = set(poses[body].get("keep", {}).get(view, []))
            swaps["pose"] = f"pose-{body}"
        out = {}
        for part, r in self.rest[view].items():
            if body and part != "pose" and part not in keep and not r.get("new"):
                swaps[part] = None
            if "x" not in r:
                out[part] = dict(drawing=swaps.get(part, r["drawing"])); continue
            if part == "whole-sprite" and part not in member:       # it already carries every part: it stays put
                out[part] = dict(x=r["x"], y=r["y"], rot=r["rot"], sx=r["sx"], sy=r["sy"], drawing=swaps.get(part, r["drawing"])); continue
            M = matrix(member.get(part, "all"))
            out[part] = dict(x=float(math.floor(M[0] * r["x"] + M[2] * r["y"] + M[4] + 0.5)), y=float(math.floor(M[1] * r["x"] + M[3] * r["y"] + M[5] + 0.5)),
                             rot=round(r["rot"] + M[6], 3), sx=round(r["sx"] * M[7], 3), sy=round(r["sy"] * M[8], 3),
                             drawing=swaps.get(part, r["drawing"]))
        return out

    def build(self, spec):
        have = {a["id"]: a for a in self.s.overview()["animations"]}
        for part, p in getattr(spec, "PARTS", {}).items():
            for view in self.views:
                if part not in self.rest[view]:
                    x, y = p.get("at", {}).get(view, (0, 0))
                    self.rest[view][part] = dict(drawing=None, z=float(p.get("z", {}).get(view, 0)), x=float(x), y=float(y),
                                                 rot=0.0, sx=1.0, sy=1.0, new=True)
        if getattr(spec, "POSES", None):
            for view in self.views:
                if "pose" not in self.rest[view]:
                    x, y = self.feet(view)
                    top = max([r["z"] for r in self.rest[view].values()] + [0.0])
                    self.rest[view]["pose"] = dict(drawing=None, z=float(top + 1), x=float(x), y=float(y), rot=0.0, sx=1.0, sy=1.0, new=True)
        # animations the motion file has replaced (RETIRE = [ids]) are taken out
        retire = [dict(tool="remove_animation", args=dict(animation=aid)) for aid in getattr(spec, "RETIRE", []) if aid in have]
        if retire: self.s.batch(intent="take out animations this sprite no longer has", calls=retire)
        for name, move in spec.MOVES.items():
            aid = slug(name)
            move = joined(name, move)
            poses = sorted(move["poses"], key=lambda p: p[0])
            if poses[0][0] != 0: sys.exit(f"{name}: the first pose must be at tick 0")
            # the loop section: as given; a faint holds on its last pose; otherwise none
            loop = move.get("loop")
            if loop is True: loop = [0, move["length"]]
            elif isinstance(loop, (tuple, list)): loop = [int(loop[0]), int(loop[1])]
            elif aid == "faint": loop = [move["length"] - 1, move["length"]]
            else: loop = False
            calls = []
            if aid in have: calls.append(dict(tool="remove_animation", args=dict(animation=aid)))
            calls.append(dict(tool="add_animation", args=dict(id=aid, name=name, length=move["length"], loop=loop)))
            cues = [[int(t), str(c)] for t, c in sorted(move.get("cues", []))]
            for view in self.views:
                solved = [(t, self.solve(spec, view, p)) for t, p in poses]
                for part, r in self.rest[view].items():
                    def keys(prop):
                        ks = []
                        for t, sp in solved:
                            if not ks or ks[-1][1] != sp[part][prop]: ks.append([t, sp[part][prop]])
                        return ks
                    args = dict(animation=aid, view=view, part=part, clear=True, ease="step", z=[[0, r["z"], "step"]])
                    if r["drawing"] is not None or r.get("new"): args["drawings"] = keys("drawing")
                    swapped = {per[view][0] for per in getattr(spec, "SWAPS", {}).values() if view in per}
                    alive = self.flicker.get(view, {}).get(part)
                    if alive and part not in swapped:
                        if alive["drawings"]:
                            # its own flicker, except while a whole-body pose hides it
                            hidden = [(t, sp[part]["drawing"] is None) for t, sp in solved]
                            def shown(t):
                                h = [v for s, v in hidden if s <= t]; return not (h and h[-1])
                            ks = sorted({k[0] for k in alive["drawings"] if k[0] < move["length"]} | {t for t, _ in hidden})
                            args["drawings"] = []
                            for t in ks:
                                own = [k[1] for k in alive["drawings"] if k[0] <= t]
                                v = (own[-1] if own else alive["drawings"][0][1]) if shown(t) else None
                                if not args["drawings"] or args["drawings"][-1][1] != v: args["drawings"].append([t, v])
                        if alive["emission"]: args["emission"] = [k for k in alive["emission"] if k[0] < move["length"]]
                    if "x" in r:
                        for prop, track in (("x", "x"), ("y", "y"), ("rot", "rotation"), ("sx", "scaleX"), ("sy", "scaleY")):
                            args[track] = [[t, v, "step"] for t, v in keys(prop)]
                    calls.append(dict(tool="set_track", args=args))
            if cues:
                for view in self.views:
                    calls.append(dict(tool="set_cues", args=dict(animation=aid, view=view, cues=cues)))
            self.s.batch(intent=f"{name}: {move.get('what', 'a new animation')}", calls=calls)
            print(f"  {name}: {move['length']} ticks, {len(poses)} poses")
        kept = [dict(tool="set_cues", args=dict(animation=aid, view=view, cues=[[int(t), str(c)] for t, c in sorted(cues)]))
                for aid, cues in getattr(spec, "CUES", {}).items() for view in self.views]
        if kept: self.s.batch(intent="cues on the animations this sprite keeps", calls=kept)
        return self

    def feet(self, view):
        """The middle of the art's lowest row at rest (the Idle's first tick), in the sprite's coordinates."""
        box = self.frame(view, self.idle, 0).getbbox()
        return (math.floor((box[0] + box[2]) / 2) + self.canvas[view]["x"], box[3] + self.canvas[view]["y"])

    # ---------------------------------------------------------------- looking and checking
    def frame(self, view, animation, tick, scale=1):
        from PIL import Image
        p = self.file + ".frame.png"
        self.s.render(view=view, animation=animation, tick=tick, scale=scale, background="none", png=p)
        im = Image.open(p).convert("RGBA").copy(); os.remove(p); return im

    def check(self, names=STANDARD):
        """Every tick where a pose changes, in the new animations: what is wrong, as lines of text."""
        wrong = []
        anims = [None] + [a for a in self.s.overview()["animations"] if a["name"].lower() in names]
        idle_tracks = self.s.read_animation(animation=self.idle)["views"]
        drawn = {}

        def drawing_pieces(view, d):
            """How many separate pieces a drawing is (an effect part's sparks may be several)."""
            if (view, d) not in drawn:
                rows = self.s.read_picture(drawing=d, view=view)["rows"]
                g = [[c != "." for c in r.split()] for r in rows]
                seen, n = set(), 0
                for y, r in enumerate(g):
                    for x, on in enumerate(r):
                        if on and (x, y) not in seen:
                            n += 1; stack = [(x, y)]; seen.add((x, y))
                            while stack:
                                cx, cy = stack.pop()
                                for dy in (-1, 0, 1):
                                    for dx in (-1, 0, 1):
                                        nx, ny = cx + dx, cy + dy
                                        if 0 <= ny < len(g) and 0 <= nx < len(g[ny]) and g[ny][nx] and (nx, ny) not in seen:
                                            seen.add((nx, ny)); stack.append((nx, ny))
                drawn[(view, d)] = n
            return drawn[(view, d)]
        for name in names:
            if not any(a and a["name"].lower() == name for a in anims): wrong.append(f"no animation named {name.title()}")
        for view in self.views:
            rest = self.frame(view, self.idle, 0)
            box0 = rest.getchannel("A").getbbox()
            # a flame or a puff of gas is drawn in pieces that come and go: as many as the Idle ever shows are fine
            long = self.s.overview()["animations"][0]["views"][view]["length"]
            pieces0 = max(pieces(self.frame(view, self.idle, round(i * (long - 1) / 7))) for i in range(8))
            solid = sum(1 for v in rest.getchannel("A").tobytes() if v)
            same = lambda im: im.size == rest.size and sum(1 for a, b in zip(im.tobytes()[3::4], rest.tobytes()[3::4]) if (a > 0) != (b > 0)) <= 0.1 * solid
            for a in anims[1:]:
                m = a["views"].get(view)
                if not m: wrong.append(f'{a["name"]}: no {view} view'); continue
                ticks = set()
                tracks = self.s.read_animation(animation=a["id"])["views"][view]["tracks"]
                own = {tr["part"] for tr in idle_tracks[view]["tracks"]}
                effects = [tr for tr in tracks if tr["part"] not in own and tr.get("drawings")]

                def allowance(t):
                    """New parts (effects) shown at tick t may float apart: as many pieces as they are drawn in."""
                    n = 0
                    for tr in effects:
                        now = [k[1] for k in tr["drawings"] if k[0] <= t]
                        if now and now[-1]: n += drawing_pieces(view, now[-1])
                    return n
                for tr in tracks:
                    for k, v in tr.items():
                        if isinstance(v, list): ticks.update(int(key[0]) for key in v)
                ticks = sorted(t for t in ticks if t < m["length"])
                last = None
                for t in ticks:
                    im = self.frame(view, a["id"], t); box = im.getchannel("A").getbbox(); last = im
                    if box is None: wrong.append(f'{a["name"]} {view} t{t}: nothing is drawn'); continue
                    if box[0] <= 0 or box[1] <= 0 or box[2] >= im.width or box[3] >= im.height:
                        wrong.append(f'{a["name"]} {view} t{t}: cut off at the edge of the frame')
                    # toward the foe is down the screen in the front view, so a lunge may dip; one that floats
                    # may fall to the floor. Sinking further than that is a fault.
                    floor = max(box0[3], -self.canvas[view]["y"])
                    if box[3] > floor + 12: wrong.append(f'{a["name"]} {view} t{t}: {box[3] - floor} px below the floor')
                    n = pieces(im)
                    if n > pieces0 + allowance(t): wrong.append(f'{a["name"]} {view} t{t}: {n} separate pieces (at rest {pieces0}): a part has come loose')
                # Every animation starts in the Idle's rest pose, and every one that ends finishes in it (a loop that
                # runs to the end, as a faint's hold, never ends), so moving between them never jumps.
                loop = m.get("loop")
                first = self.frame(view, a["id"], 0)
                if not same(first): wrong.append(f'{a["name"]} {view}: does not start on the Idle\'s rest pose')
                if (not loop or loop[1] < m["length"]) and last is not None:
                    end = self.frame(view, a["id"], m["length"] - 1)
                    if not same(end): wrong.append(f'{a["name"]} {view}: does not end on the Idle\'s rest pose')
        return wrong

    def sheet(self, name, out, lit=None, count=8, scale=3):
        """Front row and back row of one animation at evenly spaced ticks, cropped to what moves, the ground drawn."""
        from PIL import Image, ImageDraw
        a = next(x for x in self.s.overview()["animations"] if x["name"].lower() == name.lower() or x["id"] == name)
        rows = []
        for view in self.views:
            length = a["views"][view]["length"]; cells = []; ground = self.frame(view, self.idle, 0).getchannel("A").getbbox()[3]
            for i in range(count):
                t = min(length - 1, round(i * (length - 1) / (count - 1)))
                if lit:
                    p = out + ".t.png"; self.s.render_lit(view=view, animation=a["id"], tick=t, scale=1, place=lit, background=False, png=p)
                    im = Image.open(p).convert("RGBA").copy(); os.remove(p)
                else: im = self.frame(view, a["id"], t)
                cells.append((t, im))
            boxes = [im.getchannel("A").getbbox() or (0, 0, 1, 1) for _, im in cells]
            box = (max(0, min(b[0] for b in boxes) - 4), max(0, min(b[1] for b in boxes) - 10), max(b[2] for b in boxes) + 4, max(max(b[3] for b in boxes), ground) + 4)
            row = Image.new("RGB", (((box[2] - box[0]) * scale + 4) * count, (box[3] - box[1]) * scale), (20, 20, 26)); x = 0
            for t, im in cells:
                im = im.crop(box); im = im.resize((im.width * scale, im.height * scale), Image.NEAREST)
                cell = Image.new("RGB", im.size, (38, 38, 46)); cell.paste(im, (0, 0), im); d = ImageDraw.Draw(cell)
                if not lit: d.line((0, (ground - box[1]) * scale, cell.width, (ground - box[1]) * scale), fill=(90, 90, 110))
                d.text((3, 2), f"{view} t{t}", fill=(210, 210, 220)); row.paste(cell, (x, 0)); x += cell.width + 4
            rows.append(row)
        sheet = Image.new("RGB", (max(r.width for r in rows), sum(r.height + 4 for r in rows)), (20, 20, 26)); y = 0
        for r in rows: sheet.paste(r, (0, y)); y += r.height + 4
        sheet.save(out); return sheet.size


def draw(spec, out):
    """Add the motion file's new parts and drawings to the sprite at out, then light it again."""
    parts, drawings, poses = getattr(spec, "PARTS", {}), getattr(spec, "DRAWINGS", {}), getattr(spec, "POSES", {})
    if not parts and not drawings and not poses and not getattr(spec, "LIGHTING", None): return
    s = Sprite(out, agent=os.environ.get("SMEARGLE_AGENT", "Claude Code"))
    o = s.overview()
    views = [v["id"] for v in o["views"] if v["id"] in BATTLE]
    have_parts = {p["id"] for p in o["parts"]}
    pal = [c.lower() for c in next((p for p in o["palettes"] if p["id"] == "normal"), o["palettes"][0])["colors"]]
    here = os.path.dirname(os.path.abspath(spec.__file__))

    def rows_of(png):
        """A picture in the sprite's palette colors as rows of color numbers ("." where it is clear)."""
        from PIL import Image
        im = Image.open(os.path.join(here, png)).convert("RGBA")
        index = {}
        for i, c in enumerate(pal):
            index.setdefault(c, i) if i else None
        rows = []
        for y in range(im.height):
            row = []
            for x in range(im.width):
                r, g, b, a = im.getpixel((x, y))
                if a < 128: row.append("."); continue
                c = f"#{r:02x}{g:02x}{b:02x}"
                if c not in index: sys.exit(f"{png}: the color {c} at ({x}, {y}) is not one of the sprite's colors")
                row.append(str(index[c]))
            rows.append(" ".join(row))
        return rows, im.width, im.height

    if poses:
        if "pose" not in have_parts:
            s.add_part(id="pose", name="Whole-body pose", intent="a part that shows the drawn whole-body poses of the new moves")
        variants = {v["id"]: v for v in o["variants"]}
        replace = {vid: list(v["replace"]) for vid, v in variants.items()}
        for name, p in poses.items():
            for view in views:
                if view not in p: continue
                for look, png in [(None, p[view])] + [(l, per[view]) for l, per in p.get("looks", {}).items() if view in per]:
                    d = f"pose-{name}" + (f"-{look}" if look else "")
                    rows, w, h = rows_of(png)
                    dx, dy = p.get("at", {}).get(view, (0, 0))
                    if d not in {x["id"] for x in s.overview()["drawings"]}:
                        s.add_drawing(id=d, name=d, intent=f"the whole-body pose {name}" + (f", {look}" if look else ""))
                    s.set_picture(drawing=d, view=view, rows=rows, x=-(w // 2) + dx, y=-h + dy, intent=f"draw the pose {name}")
                    if look:
                        if look not in variants: sys.exit(f'{name}: the sprite has no look "{look}" (it has {", ".join(variants)})')
                        entry = {"from": f"pose-{name}", "to": d, "view": view}
                        if entry not in replace[look]: replace[look].append(entry)
        for vid, v in variants.items():
            if replace[vid] != v["replace"]:
                s.update_variant(variant=vid, replace=replace[vid], intent=f"{v['name']}: show its own version of the drawn poses")
            changed = {r["from"] for r in v["replace"]}
            for name, p in poses.items():
                if vid not in p.get("looks", {}) and changed and not vid.startswith("shiny"):
                    print(f'note: the look "{v["name"]}" changes {", ".join(sorted(changed))}; the pose "{name}" has no version '
                          f'for it (fine if the pose does not show what it changes)')
    for part, p in parts.items():
        if part in have_parts: continue
        s.add_part(id=part, name=p.get("name", part), views=[v for v in views if v in p.get("at", {v: 0 for v in views})],
                   intent=f"a new part for the new moves: {p.get('name', part)}")
    have = {d["id"] for d in s.overview()["drawings"]}
    for d, per in drawings.items():
        if d not in have: s.add_drawing(id=d, name=d, intent="a new drawing for the new moves")
        for view, pic in per.items():
            if "image" in pic:
                rows, w, h = rows_of(pic["image"])
                s.set_picture(drawing=d, view=view, rows=rows, x=pic.get("x", 0), y=pic.get("y", 0), intent=f"draw {d}")
                continue
            if "copy" in pic:
                src, src_view = pic["copy"]
                args = dict(drawing=d, view=view, intent=f"{d}: start from {src}")
                args["from"] = src; args["from_view"] = src_view
                if pic.get("mirror"): args["mirror"] = pic["mirror"]
                if "x" in pic: args["x"] = pic["x"]
                if "y" in pic: args["y"] = pic["y"]
                s.copy_picture(**args)
            if "rows" in pic:
                s.set_picture(drawing=d, view=view, rows=pic["rows"], x=pic.get("x", 0), y=pic.get("y", 0), intent=f"draw {d}")
            if pic.get("pixels"):
                s.draw_pixels(drawing=d, view=view, pixels=pic["pixels"], intent=f"draw {d}")
    subprocess.run([os.environ.get("SMEARGLE", "smeargle"), "close", out], capture_output=True)
    relight(spec, out)


def relight(spec, out):
    """Light the sprite at out again from its lighting file, with the motion file's LIGHTING added."""
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import light
    collection, stem = os.path.dirname(spec.SPRITE), os.path.basename(spec.SPRITE)[:-4]
    path = os.path.join(ROOT, "tools", "lighting", collection, stem + ".py")
    if not os.path.exists(path): sys.exit(f"new drawings need lighting, and {path} does not exist")
    ls = light.load(path); more = getattr(spec, "LIGHTING", {}) or {}
    ls.MATERIALS = list(ls.MATERIALS) + list(more.get("MATERIALS", []))
    for key in ("RULES", "GLOW", "KEEP_TOP", "AREAS"):
        if more.get(key): setattr(ls, key, list(getattr(ls, key, [])) + list(more[key]))
    held = out + ".before-light.spu"; shutil.copyfile(out, held); ls.SOURCE = held
    try: light.Job(ls, out).run()
    finally:
        subprocess.run([os.environ.get("SMEARGLE", "smeargle"), "close", out], capture_output=True)
        os.remove(held)
    if not light.check(out): sys.exit("the new drawings are not lit right: see light.py check above")


def pieces(im):
    """How many separate pieces a frame is drawn in (pixels touching, corners included)."""
    w, h = im.size; a = im.getchannel("A").tobytes(); seen = bytearray(w * h); n = 0
    for i in range(w * h):
        if a[i] and not seen[i]:
            size = 0; stack = [i]; seen[i] = 1
            while stack:
                j = stack.pop(); x, y = j % w, j // w; size += 1
                for dy in (-1, 0, 1):
                    for dx in (-1, 0, 1):
                        xx, yy = x + dx, y + dy
                        if 0 <= xx < w and 0 <= yy < h:
                            k = yy * w + xx
                            if a[k] and not seen[k]: seen[k] = 1; stack.append(k)
            if size >= 6: n += 1                                  # a spark of a few pixels is not a piece
    return n


def main(argv):
    if len(argv) < 2 or argv[0] not in ("rest", "build", "check", "sheet"): sys.exit(__doc__)
    if argv[0] == "rest":
        r = Rig(argv[1])
        for view in r.views:
            print(f"{view}  (frame {r.canvas[view]})")
            for part, p in r.rest[view].items():
                print(f"  {part:22} drawing {str(p['drawing']):22} " + (f"at ({p['x']:g}, {p['y']:g}) turned {p['rot']:g} z {p['z']:g}" if "x" in p else "(follows its part; swaps drawings only)"))
        r.close()
    elif argv[0] == "build":
        spec = load(argv[1]); out = argv[2]
        shutil.copyfile(os.path.join(ROOT, spec.SPRITE) if not os.path.isabs(spec.SPRITE) else spec.SPRITE, out)
        draw(spec, out)
        r = Rig(out).build(spec); wrong = r.check(tuple(n.lower() for n in spec.MOVES)); r.close()
        print("\n".join(wrong) if wrong else "ok")
    elif argv[0] == "check":
        r = Rig(argv[1]); wrong = r.check(); r.close(); print("\n".join(wrong) if wrong else "ok")
    else:
        lit = argv[argv.index("--lit") + 1] if "--lit" in argv else None
        # the lit renderer keeps a sprite it has seen under the same path: draw from a freshly named copy
        fresh = f"{argv[1][:-4]}.{os.getpid()}.{int(os.stat(argv[1]).st_mtime_ns)}.spu"
        shutil.copyfile(argv[1], fresh)
        try:
            r = Rig(fresh); print(r.sheet(argv[2], argv[3], lit=lit)); r.close()
        finally: os.remove(fresh)

if __name__ == "__main__":
    main(sys.argv[1:])
