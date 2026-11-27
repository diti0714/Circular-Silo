"""Relic Collection: what the collection screen shows (no pygame, so it can be tested on its own).

The collection itself lives in game_state["relic_collection"] (names of restored relics, filled by
grant_relic_reward in level3_logic.py). Each relic has a story fragment and a Relic Wisdom hint.
"""
from level3_logic import RELIC_INFO

LOCKED_NAME = "???"
LOCKED_STORY = ("Not found yet. Sort it to Repair in Level 1, then restore it in Martha's workshop "
                "to add it to your collection.")
LOCKED_HINT = "Relic Wisdom: unknown until you restore it."


def collection_view(state):
    """One slot per relic, always in the same order. Slots for relics not restored yet are locked."""
    found = set(state.get("relic_collection", []))
    in_pouch = {h["relic"] for h in state.get("hint_pouch", [])}
    slots = []
    for name, info in RELIC_INFO.items():
        if name in found:
            slots.append({"name": name, "found": True, "label": name, "story": info["story"],
                          "hint": "Relic Wisdom: " + info["hint"], "in_pouch": name in in_pouch})
        else:
            slots.append({"name": name, "found": False, "label": LOCKED_NAME, "story": LOCKED_STORY,
                          "hint": LOCKED_HINT, "in_pouch": False})
    return slots


def counts(state):
    """(relics collected, relics in the game)."""
    found = sum(1 for n in RELIC_INFO if n in set(state.get("relic_collection", [])))
    return found, len(RELIC_INFO)


def move_selection(index, key, columns=4, total=8):
    """Arrow-key movement in the grid. `key` is "left", "right", "up" or "down". Stays on the grid."""
    row, col = divmod(index, columns)
    if key == "left":
        col = max(0, col - 1)
    elif key == "right":
        col = min(columns - 1, col + 1)
    elif key == "up":
        row = max(0, row - 1)
    elif key == "down":
        row = min((total - 1) // columns, row + 1)
    return min(total - 1, row * columns + col)