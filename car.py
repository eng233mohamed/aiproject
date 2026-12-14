# رسم العربية من مستطيلات ودوائر
import pygame


def create_car_surface(size, body_color, is_mercedes=False):
    surf = pygame.Surface((size, size), pygame.SRCALPHA)
    x, y = int(size * 0.21), int(size * 0.11)
    w, h = size - 2 * x, size - 2 * y

    # العجل
    ww, wh = int(size * 0.09), int(size * 0.19)
    for wx in (x - 4, x + w - ww + 4):
        for wy in (y + 7, y + h - 7 - wh):
            pygame.draw.rect(surf, (15, 15, 15), (wx, wy, ww, wh), border_radius=2)

    # الضل والجسم
    pygame.draw.rect(surf, (10, 10, 15, 140), (x + 3, y + 4, w, h), border_radius=12)
    pygame.draw.rect(surf, body_color, (x, y, w, h), border_radius=12)
    pygame.draw.rect(surf, (255, 255, 255, 80), (x, y, w, h), width=2, border_radius=12)

    # الإزاز والسقف
    glass = (20, 25, 32)
    roof = tuple(min(255, c + 22) for c in body_color)
    pygame.draw.rect(surf, glass, (x + 5, y + int(h * 0.22), w - 10, int(h * 0.18)), border_radius=5)
    pygame.draw.rect(surf, glass, (x + 6, y + int(h * 0.68), w - 12, int(h * 0.14)), border_radius=4)
    pygame.draw.rect(surf, roof, (x + 6, y + int(h * 0.42), w - 12, int(h * 0.24)), border_radius=4)

    # الفوانيس
    for lx in (x + 4, x + w - 13):
        pygame.draw.ellipse(surf, (220, 245, 255), (lx, y + 2, 9, 5))
        pygame.draw.rect(surf, (255, 20, 20), (lx, y + h - 4, 9, 3), border_radius=1)

    # إضافات عربيتنا
    if is_mercedes:
        pygame.draw.rect(surf, (15, 15, 18), (x - 2, y + h - 6, w + 4, 5), border_radius=2)
        for lx in (size // 2 - 3, size // 2 + 3):
            pygame.draw.line(surf, (0, 210, 255), (lx, y + 4), (lx, y + int(h * 0.20)), 2)

    return surf
