"""The Relic Wisdom screen: pick a hint from the Hint Pouch. Shared by Levels 1, 2, 4 and 5.

`level` must offer: state["hint_pouch"], hint_usable(hint_type) and use_hint(pouch_index, choice=None), which
returns {"ok": bool, "message": str}. Levels where the Data drive needs a choice (4 and 5) pass `choose`, a
function that shows the choice and returns the chosen hint type, or None to go back.
"""
import sys

import pygame

from level1 import BG_YELLOW, DARK_OLIVE, FADED, GOLD, HEIGHT, OLIVE_GREEN, WIDTH, draw_text, wrap_text

KEYS = [pygame.K_1, pygame.K_2, pygame.K_3]


def hint_screen(window, fonts, level, clock, choose=None, cant_help="this repair"):
    """Returns a notice dict {"text", "good"} for the level's message panel, or None if the player went back."""
    while True:
        pouch = level.state["hint_pouch"]
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_ESCAPE, pygame.K_t) or not pouch:
                    return None
                if event.key in KEYS and KEYS.index(event.key) < len(pouch):
                    index = KEYS.index(event.key)
                    choice = None
                    if choose and pouch[index]["type"] == "player_choice" and level.hint_usable("player_choice"):
                        choice = choose(window, fonts, level, clock)
                        if choice is None:
                            continue
                    res = level.use_hint(index, choice)
                    return {"text": res["message"], "good": res["ok"]}
        window.fill(BG_YELLOW)
        draw_text(window, "RELIC WISDOM", fonts["big"], GOLD, (WIDTH // 2, 70), "center")
        if not pouch:
            draw_text(window, "Your hint pouch is empty. Restore relics to earn hints.", fonts["small"], DARK_OLIVE,
                      (WIDTH // 2, 200), "center")
        y = 150
        for i, hint in enumerate(pouch):
            usable = level.hint_usable(hint["type"])
            color = DARK_OLIVE if usable else FADED
            draw_text(window, f"{i + 1}. {hint['relic']}", fonts["mid"], GOLD if usable else FADED, (100, y))
            for line in wrap_text(hint["text"] + ("" if usable else f"  (can't help with {cant_help})"),
                                  fonts["small"], 960)[:2]:
                y += 30
                draw_text(window, line, fonts["small"], color, (130, y))
            y += 46
        draw_text(window, "Press a number to use a hint (each can be used once), or ESC to go back", fonts["small"],
                  OLIVE_GREEN, (WIDTH // 2, HEIGHT - 60), "center")
        pygame.display.flip()
        clock.tick(60)