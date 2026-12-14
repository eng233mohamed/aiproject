# الحاجات المشتركة بين أنواع السيرش
import heapq


def make_result(path, cost, explored_count, explored_nodes):
    return {
        "path": path,
        "cost": round(cost, 1),
        "steps": len(path) - 1,
        "explored": explored_count,
        "explored_nodes": explored_nodes,
        "found": True,
    }


def best_first_search(problem, priority, update_cheaper=False):
    """
    اللوب الأساسي لـ BFS و DFS و UCS و Greedy و A*
    الفرق بينهم بس في الـ priority: الأقل رقم بيطلع الأول
    update_cheaper: لو لقينا طريق أرخص لنفس المكان ندخله تاني
    """
    start = problem.initial_state
    frontier = [(0, 0, start, [start])]     # (priority, cost, state, path)
    reached = {start: 0}
    explored = []
    order = 0                               # ترتيب دخول النود للـ frontier

    while frontier:
        _, g, state, path = heapq.heappop(frontier)
        if state not in explored:
            explored.append(state)

        if problem.is_goal(state):
            return make_result(path, g, len(explored), explored)

        for _, nxt in problem.actions(state):
            new_g = g + problem.action_cost(state, nxt)
            cheaper = update_cheaper and nxt in reached and new_g < reached[nxt]
            if nxt not in reached or cheaper:
                reached[nxt] = new_g
                order += 1
                item = (priority(order, new_g, nxt), new_g, nxt, path + [nxt])
                heapq.heappush(frontier, item)

    return None                             # مفيش طريق
