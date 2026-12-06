"""The names motion and lighting files call a sprite's two battle views by.

A library sprite's views are named as the library's schema names them: `battle-front` and
`battle-back`, then `map-down` and the other map directions, and `portrait`. The motion files
(tools/motion) and lighting files (tools/lighting), written for the two battle views, say `front`
and `back`. `short_names` makes a Smeargle client that speaks those two names: what a tool sends
is turned into the sprite's own names, and what Smeargle answers is turned back. Every other view
keeps its name.
"""

SHORT = {"battle-front": "front", "battle-back": "back"}
BATTLE = tuple(SHORT.values())
# Where a tool's input or answer names views: the text under "view" and "from_view", the names (or
# the views themselves, by their id) listed under "views", and the keys of what is kept per view.
ONE_VIEW = ("view", "from_view")
PER_VIEW = ("views", "pictures")


def renamed(value, names, under=None):
    if isinstance(value, dict):
        per_view = under in PER_VIEW
        return {(names.get(k, k) if per_view else k): renamed(v, names, k) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        if under == "views":
            return [names.get(v, v) if isinstance(v, str)
                    else {**renamed(v, names), "id": names.get(v["id"], v["id"])} if isinstance(v, dict) and "id" in v
                    else renamed(v, names) for v in value]
        return [renamed(v, names, under) for v in value]
    if isinstance(value, str) and under in ONE_VIEW:
        return names.get(value, value)
    return value


def short_names(Sprite):
    """A Smeargle client (the `Sprite` of `smeargle python`) that calls the battle views front and back."""
    long = {short: view for view, short in SHORT.items()}

    class Short(Sprite):
        def call(self, tool, png=None, **input):
            return renamed(super().call(tool, png=png, **renamed(input, long)), SHORT)

    return Short
