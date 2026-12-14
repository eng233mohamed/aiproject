# ملف التشغيل: python main.py
import copy
import random
import sys

import pygame

import drawing
from car import create_car_surface
from config import *
from problem import ParkingProblem
from search import run_search
from sound import load_sounds

SPEED = 0.05            # سرعة العربية
DRIFT_FRAMES = 175
PARKED_COLORS = [(190, 45, 45), (140, 145, 150), (210, 160, 30), (60, 65, 75), (150, 50, 120)]


class App:
    def __init__(self):
        pygame.init()
        self.driving_sound, self.drift_sound = load_sounds()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Smart Parking Routing - Full AI Suite")
        self.clock = pygame.time.Clock()
        drawing.load_fonts()
        self.car = create_car_surface(TILE, (28, 32, 38), is_mercedes=True)

        labels = ALGORITHMS + ["Compare All", "Random Traffic", "Reset"]
        x = GRID_W + (PANEL_W - 230) // 2
        self.buttons = [(lbl, pygame.Rect(x, HEADER_H + 10 + i * 36, 230, 31))
                        for i, lbl in enumerate(labels)]
        self.load_map(copy.deepcopy(BASE_MAP))

    # ---------- الحالة ----------
    def load_map(self, grid):
        self.grid = grid
        cells = [(r, c) for r in range(ROWS) for c in range(COLS) if grid[r][c] == 'X']
        self.parked_cars = {cell: create_car_surface(TILE, PARKED_COLORS[i % len(PARKED_COLORS)])
                            for i, cell in enumerate(cells)}
        self.results = {}
        self.clear_run()

    def clear_run(self):
        pygame.mixer.stop()
        self.active = None
        self.result = None
        self.path = []
        self.explored = set()
        self.step = 0               # إحنا في أنهي خطوة في الطريق
        self.progress = 0.0         # وصلنا لفين بين الخطوتين (0 لـ 1)
        self.pos = START
        self.angle = 0
        self.drift_timer = 0
        self.smoke = []

    def problem(self):
        return ParkingProblem(self.grid, START, MALL_GATE)

    def show_result(self, name, result):
        self.active = name
        self.result = result
        self.path = result["path"]
        self.explored = set(result["explored_nodes"])

    # ---------- الزراير ----------
    def run_algorithm(self, name):
        pygame.mixer.stop()
        result = run_search(self.problem(), name)
        if not result:
            return
        self.clear_run()
        self.results[name] = result
        self.show_result(name, result)
        self.intro(name)
        if result["found"] and len(self.path) > 1 and self.driving_sound:
            self.driving_sound.play(loops=-1)

    def intro(self, name):
        # ثانية ونص بنعرض فيهم اسم الخوارزمية
        start = pygame.time.get_ticks()
        while pygame.time.get_ticks() - start < 1500:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
            self.screen.fill((25, 28, 34))
            drawing.text(self.screen, name, "intro", drawing.BLUE, center=(WIDTH // 2, HEIGHT // 2))
            pygame.display.flip()
            self.clock.tick(60)

    def compare_all(self):
        pygame.mixer.stop()
        for name in ALGORITHMS:
            result = run_search(self.problem(), name)
            if result:
                self.results[name] = result
        if "A*" in self.results:
            self.show_result("A* (Compare)", self.results["A*"])
            self.step = len(self.path) - 1
            self.pos = self.path[-1]
            self.angle = 0

    def random_traffic(self):
        grid = [['.' if cell == '~' else cell for cell in row] for row in BASE_MAP]
        cells = [(r, c) for r in range(ROWS) for c in range(COLS)]

        lanes = [(r, c) for r, c in cells
                 if grid[r][c] == '.' and (r, c) not in (START, MALL_GATE)]
        for r, c in random.sample(lanes, min(6, len(lanes))):
            grid[r][c] = '~'

        bays = [(r, c) for r, c in cells if grid[r][c] in ('P', 'X')]
        free = set(random.sample(bays, 5))
        for r, c in bays:
            grid[r][c] = 'P' if (r, c) in free else 'X'
        self.load_map(grid)

    def click(self, point):
        for label, rect in self.buttons:
            if not rect.collidepoint(point):
                continue
            if label in ALGORITHMS:
                self.run_algorithm(label)
            elif label == "Compare All":
                self.compare_all()
            elif label == "Random Traffic":
                self.random_traffic()
            else:
                self.load_map(copy.deepcopy(BASE_MAP))

    # ---------- الحركة ----------
    def update_car(self):
        if not self.result or not self.result["found"]:
            return

        if self.step < len(self.path) - 1:
            r1, c1 = self.path[self.step]
            r2, c2 = self.path[self.step + 1]
            # زاوية العربية حسب الاتجاه
            if r2 != r1:
                self.angle = 0 if r2 < r1 else 180
            else:
                self.angle = -90 if c2 > c1 else 90
            self.pos = (r1 + (r2 - r1) * self.progress, c1 + (c2 - c1) * self.progress)
            self.progress += SPEED
            if self.progress >= 1.0:
                self.progress = 0.0
                self.step += 1
            return

        # وصلنا: نعمل دريفت
        self.pos = self.path[-1]
        if self.active == "A* (Compare)" or self.drift_timer >= DRIFT_FRAMES:
            self.angle = 0
            return
        if self.drift_timer == 0:
            pygame.mixer.stop()
            if self.drift_sound:
                self.drift_sound.play()
        self.drift_timer += 1
        self.angle = (self.drift_timer * 15) % 360
        cx, cy = drawing.cell_center(*self.pos)
        for _ in range(3):
            # [x, y, سرعة x, سرعة y, الحجم, الشفافية]
            self.smoke.append([cx + random.uniform(-16, 16), cy + random.uniform(-16, 16),
                               random.uniform(-1.2, 1.2), random.uniform(-1.2, 1.2),
                               random.randint(10, 18), 210])

    def draw_smoke(self):
        for p in self.smoke[:]:
            p[0] += p[2]
            p[1] += p[3]
            p[4] += 0.35
            p[5] -= 4
            if p[5] <= 0:
                self.smoke.remove(p)
                continue
            size = int(p[4])
            surf = pygame.Surface((size * 2, size * 2), pygame.SRCALPHA)
            pygame.draw.circle(surf, (235, 235, 240, int(p[5])), (size, size), size)
            self.screen.blit(surf, (p[0] - p[4], p[1] - p[4]))

    def draw(self):
        self.screen.fill((24, 27, 33))
        drawing.draw_header(self.screen, self.active, self.result)
        drawing.draw_grid(self.screen, self.grid, self.explored, self.parked_cars)
        drawing.draw_path(self.screen, self.path[self.step:])
        self.update_car()
        self.draw_smoke()
        car = pygame.transform.rotate(self.car, self.angle)
        self.screen.blit(car, car.get_rect(center=drawing.cell_center(*self.pos)))
        drawing.draw_panel(self.screen, self.buttons, self.active, self.results)
        pygame.display.flip()

    def run(self):
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    self.click(event.pos)
            self.draw()
            self.clock.tick(60)
        pygame.quit()


if __name__ == "__main__":
    App().run()
