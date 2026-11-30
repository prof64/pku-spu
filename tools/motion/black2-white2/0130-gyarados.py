SPRITE = "black2-white2/0130-gyarados.spu"
# Gyarados: a floating sea serpent, head low in front and the body arching up behind it.
# It rears its head back and strikes with a bite, is knocked back along its whole length,
# and faints by roaring once and collapsing into a heap, head on the floor.
#
# The body is a chain from the tail end to the head: each piece follows the one behind it, so a
# small push on every joint adds up to a big move of the head and no joint ever opens far.
GROUPS = {
    "s5": dict(front=["karada05"], back=["body-2", "body"], pivot=dict(front=(48, -47), back=(-15, -53))),
    "tail": dict(front=["o"], back=["o"], pivot=dict(front=(45, -59), back=(-34, -34)), parent="s5"),
    "s4": dict(front=["karada04"], back=["body-3"], pivot=dict(front=(39, -42), back=(-16, -52)), parent="s5"),
    "s3": dict(front=["karada03"], back=["body-4", "body-5"], pivot=dict(front=(22, -55), back=(-10, -34)), parent="s4"),
    "s2": dict(front=["karada02"], back=["body-6"], pivot=dict(front=(10, -64), back=(8, -36)), parent="s3"),
    "s1": dict(front=["karada01"], back=["body-7"], pivot=dict(front=(0, -56), back=(9, -50)), parent="s2"),
    "head": dict(front=["atama", "mimi01", "mimi02", "ago"], back=["atama", "ago", "hire", "hige-r", "hige-l"],
                 pivot=dict(front=(-3, -42), back=(22, -58)), parent="s1"),
    "jaw": dict(front=["ago"], back=["ago"], pivot=dict(front=(1, -23), back=(21, -42)), parent="head"),
    "fin-near": dict(front=["mimi01"], back=["hire"], pivot=dict(front=(-13, -25), back=(27, -47)), parent="head"),
    "fin-far": dict(front=["mimi02"], back=[], pivot=dict(front=(11, -36)), parent="head"),
    "wr": dict(front=[], back=["hige-r"], pivot=dict(back=(25, -39)), parent="head"),
    "wl": dict(front=[], back=["hige-l"], pivot=dict(back=(17, -37)), parent="head"),
}
# the back view shows no eyes
SWAPS = {"eyes": dict(front=("atama-overlay", {"open": "atama-eyes-open", "closed": "atama-eyes-closed"}))}

CHAIN = ("s4", "s3", "s2", "s1", "head")
def body(*steps, turn=0, **more):
    """(f, d) for each joint from the tail end up to the head; `turn` tips the head."""
    steps = ((0, 0),) * (len(CHAIN) - len(steps)) + steps
    pose = {name: dict(f=f, d=d) for name, (f, d) in zip(CHAIN, steps) if f or d}
    if turn: pose.setdefault("head", {})["turn"] = turn
    pose.update(more); return pose
def jaw(d): return {"jaw": dict(d=d)}
def fins(a): return {"fin-near": dict(turn=a), "fin-far": dict(turn=a)}
def whisk(a): return {"wr": dict(turn=a), "wl": dict(turn=a)}
def tail(a): return {"tail": dict(turn=a)}
REST = {}
SHUT = {"eyes": "closed"}

# the heap it ends in, per view: how far each joint drops (the arch sinks behind the head, the head lies on
# the floor), the tail fin and the whiskers laid flat. `k` is how far along the fall it is.
def heap(k, head=0, jawd=-2, extra=None):
    F = dict(s5=dict(d=24), s4=dict(d=-2), s3=dict(d=10, f=-2), s2=dict(), s1=dict(d=-18), head=dict(d=-7 + head))
    B = dict(s5=dict(d=28), s4=dict(d=-10), s3=dict(d=-11), s2=dict(d=13), s1=dict(d=8), head=dict(d=-2 + head))
    scale = lambda v: {a: round(b * k) for a, b in v.items()}
    pose = {g: dict(front=scale(F[g]), back=scale(B[g])) for g in F}
    pose["tail"] = dict(front=dict(turn=round(-110 * k)), back=dict(turn=round(100 * k), d=round(-5 * k)))
    pose["wr"] = dict(turn=round(-70 * k)); pose["wl"] = dict(turn=round(60 * k))
    pose.update(SHUT); pose.update(jaw(jawd)); pose.update(fins(round(-25 * k)))
    if extra: pose.update(extra)
    return pose

MOVES = {
    "Attack": dict(length=52, what="rears its head back, strikes forward and bites, draws back", poses=[
        (0, REST),
        (3, body((-1, -1), (-1, -1), (-1, -1), **jaw(-1), **tail(6))),
        (7, body((-1, -1), (-1, -2), (-2, -2), (-2, -2), turn=-8, **jaw(-2), **tail(14), **fins(-12), **whisk(-10))),
        (13, body((-1, 0), (-1, -1), (-2, -2), (-3, -3), (-3, -2), turn=-10, **jaw(-2), **tail(18), **fins(-16), **whisk(-14))),
        (17, body((1, 0), (2, 0), (3, 0), **jaw(1), **tail(-8), **fins(10), **whisk(15))),
        (20, body((1, 0), (2, 0), (3, 0), (3, 1), (5, 1), turn=8, **jaw(3), **tail(-22), **fins(20), **whisk(30))),
        (23, body((1, 0), (2, 0), (3, 0), (3, 1), (5, 2), turn=5, **jaw(-3), **tail(-12), **fins(8), **whisk(12))),
        (29, body((1, 0), (2, 0), (3, 0), (3, 1), (4, 1), turn=3, **jaw(-3), **tail(-6), **whisk(-6))),
        (33, body((1, 0), (2, 0), (2, 0), **jaw(-1), **tail(6), **whisk(-12))),
        (38, body((1, 0), (1, 0), **tail(3), **whisk(-5))),
        (42, body((-1, -1), turn=-3)),
        (46, REST)]),
    "Hit": dict(length=30, what="head knocked back with its eyes shut, the shock running down its body", poses=[
        (0, REST),
        (2, body((-1, 0), (-1, 0), (-2, -1), (-3, -1), turn=-8, **SHUT, **jaw(-2), **tail(-14), **fins(18), **whisk(-25))),
        (5, body((-1, 0), (-2, 0), (-2, -1), (-3, -1), (-5, -2), turn=-12, **SHUT, **jaw(-3), **tail(-22), **fins(26), **whisk(-38))),
        (9, body((-1, 0), (-2, -1), (-3, -1), turn=-6, **SHUT, **jaw(-2), **tail(-8), **fins(10), **whisk(-15))),
        (13, body((-1, 0), (-2, 0), (-2, -1), (-3, -1), turn=-9, **SHUT, **jaw(-3), **tail(-14), **fins(16), **whisk(-24))),
        (18, body((-1, 0), (-2, 0), turn=-3, **SHUT, **jaw(-1), **tail(6), **whisk(8))),
        (22, body((-1, 0), **tail(2))),
        (26, REST)]),
    "Faint": dict(length=62, what="flinches, rears up with a last roar, then collapses in a heap with its head on the floor", poses=[
        (0, REST),
        (4, body((-1, 0), (-2, -1), (-2, -1), turn=-6, **SHUT, **jaw(-2), **tail(-10), **whisk(-15))),
        (9, body((0, -1), (-1, -2), (-1, -2), (-1, -3), turn=-10, **SHUT, **jaw(3), **tail(12), **fins(15), **whisk(-20))),
        (15, body((0, -1), (-1, -2), (-1, -3), (-2, -3), turn=-12, **SHUT, **jaw(3), **tail(16), **fins(20), **whisk(-25))),
        (20, heap(0.3, jawd=1)),
        (23, heap(0.7, jawd=0)),
        (26, heap(1.0, head=2, jawd=-3)),
        (30, heap(0.92, head=-2, jawd=0)),
        (34, heap(1.0)),
        (40, heap(1.0, extra=dict(tail=dict(front=dict(turn=-95), back=dict(turn=86, d=-5))))),
        (45, heap(1.0))]),
}
