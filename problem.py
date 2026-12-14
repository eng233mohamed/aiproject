# تعريف المشكلة: الحالة، الهدف، الحركات، التكلفة، والـ heuristic


class ParkingProblem:
    def __init__(self, grid, start, mall_gate):
        self.grid = grid
        self.rows = len(grid)
        self.cols = len(grid[0])
        self.initial_state = start          # الحالة هي مكان العربية (صف، عمود)
        self.mall_gate = mall_gate
        self.free_spots = [(r, c) for r in range(self.rows)
                           for c in range(self.cols) if grid[r][c] == 'P']

    def is_goal(self, state):
        # وصلنا لو وقفنا في أي ركنة فاضية
        return state in self.free_spots

    def actions(self, state):
        r, c = state
        moves = [('Up', -1, 0), ('Down', 1, 0), ('Left', 0, -1), ('Right', 0, 1)]
        allowed = []
        for name, dr, dc in moves:
            nr, nc = r + dr, c + dc
            inside = 0 <= nr < self.rows and 0 <= nc < self.cols
            if inside and self.grid[nr][nc] in ['.', '~', 'P']:
                allowed.append((name, (nr, nc)))
        return allowed

    def action_cost(self, state, next_state):
        r, c = next_state
        if self.grid[r][c] == '~':
            return 4                        # الزحمة غالية
        if self.grid[r][c] == 'P':
            # كل ما الركنة أبعد عن باب المول تكلفتها تزيد
            dist = abs(r - self.mall_gate[0]) + abs(c - self.mall_gate[1])
            return 1 + dist * 0.5
        return 1

    def heuristic(self, state):
        # Manhattan distance لأقرب ركنة فاضية
        if not self.free_spots:
            return 0
        r, c = state
        return min(abs(r - pr) + abs(c - pc) for pr, pc in self.free_spots)
