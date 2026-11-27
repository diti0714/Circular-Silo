"""The Relic Collection screen: every relic, its story and its Relic Wisdom. Opened from the main menu."""
import sys

import pygame

from level1 import (BAD, BG_YELLOW, DARK_OLIVE, FADED, GOLD, HEIGHT, LIGHT_GOLD, OLIVE_GREEN, PANEL, WIDTH,
                    draw_text, item_image, wrap_text)
from level3 import draw_fit
from relics_logic import collection_view, counts, move_selection
from settings import get_font

COLUMNS = 4
CARD_W, CARD_H = 250, 150
GAP_X, GAP_Y = 20, 15
GRID_X = (WIDTH - COLUMNS * CARD_W - (COLUMNS - 1) * GAP_X) // 2    # 70
GRID_Y = 105
DETAIL_BOX = pygame.Rect(GRID_X, 432, WIDTH - 2 * GRID_X, 140)


def card_rect(i):
    row, col = divmod(i, COLUMNS)
    return pygame.Rect(GRID_X + col * (CARD_W + GAP_X), GRID_Y + row * (CARD_H + GAP_Y), CARD_W, CARD_H)


def draw_slot(surface, fonts, rect, slot, selected):
    pygame.draw.rect(surface, PANEL, rect)
    if slot["found"]:
        pygame.draw.rect(surface, GOLD, rect, width=4)
    else:
        pygame.draw.rect(surface, FADED, rect, width=3)
    if selected:
        pygame.draw.rect(surface, DARK_OLIVE, rect.inflate(10, 10), width=3)

    color = DARK_OLIVE if slot["found"] else FADED
    draw_fit(surface, slot["label"], fonts, color, pygame.Rect(rect.x + 8, rect.y + 6, rect.w - 16, 32),
             keys=("mid", "small", "tiny"))
    center = (rect.centerx, rect.y + 92)
    picture = item_image(slot["name"]) if slot["found"] else None
    if picture:
        surface.blit(picture, picture.get_rect(center=center))
    elif slot["found"]:
        pygame.draw.circle(surface, GOLD, center, 30)
        draw_text(surface, slot["name"][0], fonts["big"], DARK_OLIVE, center, "center")
    else:
        draw_text(surface, "?", fonts["big"], FADED, center, "center")
    if slot["in_pouch"]:
        pygame.draw.circle(surface, LIGHT_GOLD, (rect.right - 20, rect.y + 20), 9)   # a hint from it is ready


def draw_detail(surface, fonts, slot):
    box = DETAIL_BOX
    pygame.draw.rect(surface, PANEL, box)
    pygame.draw.rect(surface, GOLD if slot["found"] else FADED, box, width=3)
    draw_text(surface, slot["label"], fonts["mid"], DARK_OLIVE if slot["found"] else FADED, (box.x + 16, box.y + 8))
    if slot["in_pouch"]:
        draw_text(surface, "HINT READY IN YOUR POUCH", fonts["tiny"], GOLD, (box.right - 16, box.y + 14), "topright")
    for i, line in enumerate(wrap_text(slot["story"], fonts["small"], box.w - 32)[:3]):
        draw_text(surface, line, fonts["small"], DARK_OLIVE, (box.x + 16, box.y + 42 + i * 24))
    draw_fit(surface, slot["hint"], fonts, GOLD if slot["found"] else FADED,
             pygame.Rect(box.x + 16, box.y + 112, box.w - 32, 24), keys=("small", "tiny"))


def run_relic_collection(window, state):
    """Show the collection until the player presses ESC. Always returns "menu"."""
    clock = pygame.time.Clock()
    fonts = {"big": get_font(64), "name": get_font(38), "mid": get_font(32), "small": get_font(24), "tiny": get_font(20)}
    selected = 0
    arrows = {pygame.K_LEFT: "left", pygame.K_RIGHT: "right", pygame.K_UP: "up", pygame.K_DOWN: "down"}
    number_keys = [pygame.K_1, pygame.K_2, pygame.K_3, pygame.K_4, pygame.K_5, pygame.K_6, pygame.K_7, pygame.K_8]

    while True:
        slots = collection_view(state)      # recomputed each frame, so it is always current
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_ESCAPE, pygame.K_BACKSPACE):
                    return "menu"
                if event.key in arrows:
                    selected = move_selection(selected, arrows[event.key], COLUMNS, len(slots))
                elif event.key in number_keys:
                    selected = number_keys.index(event.key)
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                for i in range(len(slots)):
                    if card_rect(i).collidepoint(event.pos):
                        selected = i

        window.fill(BG_YELLOW)
        found, total = counts(state)
        draw_text(window, "RELIC COLLECTION", fonts["big"], OLIVE_GREEN, (WIDTH // 2, 42), "center")
        draw_text(window, f"{found} of {total} restored", fonts["small"], GOLD, (WIDTH // 2, 86), "center")
        for i, slot in enumerate(slots):
            draw_slot(window, fonts, card_rect(i), slot, i == selected)
        draw_detail(window, fonts, slots[selected])
        draw_text(window, "Click a relic or use the arrow keys     ESC to go back", fonts["tiny"], OLIVE_GREEN,
                  (WIDTH // 2, 584), "center")
        pygame.display.flip()
        clock.tick(60)