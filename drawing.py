# كل الرسم اللي على الشاشة
import pygame

from config import *

BLUE = (0, 210, 255)
WHITE = (255, 255, 255)
BORDER = (70, 80, 95)
fonts = {}


def load_fonts():
    for key, size in [("intro", 56), ("title", 22), ("sub", 16),
                      ("spot", 18), ("mall", 13), ("btn", 15)]:
        fonts[key] = pygame.font.SysFont("segoeui", size, bold=True)
    fonts["table"] = pygame.font.SysFont("consolas", 14, bold=True)


def text(screen, value, font, color, pos=None, center=None):
    img = fonts[font].render(value, True, color)
    screen.blit(img, img.get_rect(center=center) if center else pos)


def cell_center(r, c):
    return (c * TILE + TILE // 2, r * TILE + HEADER_H + TILE // 2)


def draw_header(screen, algo, result):
    pygame.draw.rect(screen, (34, 39, 48), (0, 0, WIDTH, HEADER_H))
    pygame.draw.line(screen, BORDER, (0, HEADER_H), (WIDTH, HEADER_H), 2)
    text(screen, f"Smart Parking Routing | Active: {algo or 'Ready'}", "title", BLUE, (18, 10))

    if not result:
        stats = "Click an algorithm button on the right to start simulation or Compare All"
    elif not result["found"]:
        stats = f"Status: Depth Limit Cutoff (Limit = {DLS_LIMIT})   |   Visited Nodes: {result['explored']}"
    else:
        stats = (f"Steps: {result['steps']}   |   Total Cost: {result['cost']}"
                 f"   |   Visited Nodes: {result['explored']}")
    text(screen, stats, "sub", (225, 230, 235), (18, 43))


def draw_grid(screen, grid, explored, parked_cars):
    for r in range(ROWS):
        for c in range(COLS):
            x, y = c * TILE, r * TILE + HEADER_H
            cell = grid[r][c]
            bay = (x + 6, y + 4, TILE - 12, TILE - 8)

            # المربعات اللي السيرش زارها بتتلون أزرق
            visited = (r, c) in explored and cell in ['.', '~']
            pygame.draw.rect(screen, (58, 78, 102) if visited else (48, 52, 58), (x, y, TILE, TILE))
            pygame.draw.rect(screen, (62, 67, 75), (x, y, TILE, TILE), 1)

            if cell == '#':
                pygame.draw.rect(screen, (85, 92, 102), (x + 4, y + 4, TILE - 8, TILE - 8), border_radius=8)
                pygame.draw.rect(screen, (115, 122, 132), (x + 8, y + 8, TILE - 16, TILE - 16), 2, border_radius=6)
            elif cell == '~':
                overlay = pygame.Surface((TILE - 6, TILE - 6), pygame.SRCALPHA)
                overlay.fill((243, 156, 18, 110))
                screen.blit(overlay, (x + 3, y + 3))
                pygame.draw.rect(screen, (243, 156, 18), (x + 3, y + 3, TILE - 6, TILE - 6), 2, border_radius=4)
                text(screen, "TRAFFIC", "mall", (255, 220, 120), center=cell_center(r, c))
            elif cell == 'P':
                pygame.draw.rect(screen, (39, 174, 96), bay, border_radius=6)
                pygame.draw.rect(screen, (46, 204, 113), bay, 3, border_radius=6)
                text(screen, "P", "spot", WHITE, center=cell_center(r, c))
            elif cell == 'X':
                pygame.draw.rect(screen, (192, 57, 43), bay, 2, border_radius=6)
                screen.blit(parked_cars[(r, c)], (x, y))

    # باب المول
    r, c = MALL_GATE
    cx, cy = cell_center(r, c)
    gate = (c * TILE + 3, r * TILE + HEADER_H + 3, TILE - 6, TILE - 6)
    pygame.draw.rect(screen, (142, 68, 173), gate, border_radius=8)
    pygame.draw.rect(screen, (210, 140, 240), gate, 2, border_radius=8)
    text(screen, "MALL", "mall", WHITE, center=(cx, cy - 10))
    text(screen, "GATE", "mall", WHITE, center=(cx, cy + 10))


def draw_path(screen, path):
    points = [cell_center(r, c) for r, c in path]
    if len(points) > 1:
        pygame.draw.lines(screen, (255, 70, 70), False, points, 5)
        for pt in points:
            pygame.draw.circle(screen, (255, 200, 200), pt, 4)


def draw_panel(screen, buttons, active, results):
    pygame.draw.rect(screen, (30, 34, 42), (GRID_W, HEADER_H, PANEL_W, HEIGHT - HEADER_H))
    pygame.draw.line(screen, BORDER, (GRID_W, HEADER_H), (GRID_W, HEIGHT), 2)

    mouse = pygame.mouse.get_pos()
    for label, rect in buttons:
        if label == active:
            color = (0, 150, 200)
        elif rect.collidepoint(mouse):
            color = (68, 76, 92)
        else:
            color = (50, 56, 68)
        pygame.draw.rect(screen, color, rect, border_radius=6)
        pygame.draw.rect(screen, (110, 120, 138), rect, 1, border_radius=6)
        text(screen, label, "btn", WHITE, center=rect.center)

    # جدول المقارنة
    top = buttons[-1][1].bottom + 13
    box = pygame.Rect(GRID_W + 12, top, PANEL_W - 24, HEIGHT - top - 12)
    pygame.draw.rect(screen, (20, 23, 28), box, border_radius=6)
    pygame.draw.rect(screen, (80, 90, 105), box, 1, border_radius=6)
    text(screen, "Algo   | Steps | Cost   | Visited", "table", BLUE, (box.x + 8, box.y + 8))
    text(screen, "-------+-------+--------+--------", "table", (100, 110, 125), (box.x + 8, box.y + 25))

    for i, name in enumerate(ALGORITHMS):
        res = results.get(name)
        if not res:
            row, color = f"{name:<6} |   -   |   -    |   -", (120, 130, 145)
        else:
            row = f"{name:<6} | {res['steps']!s:<5} | {res['cost']!s:<6} | {res['explored']}"
            if not res["found"]:
                color = (231, 76, 60)
            else:
                color = (46, 204, 113) if name == "A*" else (230, 235, 240)
        text(screen, row, "table", color, (box.x + 8, box.y + 44 + i * 24))
