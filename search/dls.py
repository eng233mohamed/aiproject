# Depth-Limited Search: DFS بس بيقف عند عمق معين
from config import DLS_LIMIT
from .common import make_result


def depth_limited(problem, limit):
    """بترجع (path, cost, cutoff, explored)"""
    explored = []

    def recurse(state, path, g, depth):
        if state not in explored:
            explored.append(state)

        if problem.is_goal(state):
            return path, g, False
        if depth == 0:
            return None, None, True         # وصلنا للحد

        cutoff = False
        for _, nxt in problem.actions(state):
            if nxt not in path:             # عشان منلفش في دايرة
                cost = g + problem.action_cost(state, nxt)
                found, total, was_cut = recurse(nxt, path + [nxt], cost, depth - 1)
                if found is not None:
                    return found, total, False
                cutoff = cutoff or was_cut
        return None, None, cutoff

    start = problem.initial_state
    path, cost, cutoff = recurse(start, [start], 0, limit)
    return path, cost, cutoff, explored


def search(problem):
    path, cost, _, explored = depth_limited(problem, DLS_LIMIT)
    if path:
        return make_result(path, cost, len(explored), explored)

    return {"path": [problem.initial_state], "cost": "Cutoff", "steps": "-",
            "explored": len(explored), "explored_nodes": explored,
            "found": False}
