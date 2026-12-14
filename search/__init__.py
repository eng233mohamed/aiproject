# نقطة الدخول: بنختار الخوارزمية بالاسم
import time

from . import astar, bfs, dfs, dls, greedy, ids, ucs

SEARCHES = {"BFS": bfs, "DFS": dfs, "DLS": dls, "IDS": ids,
            "UCS": ucs, "Greedy": greedy, "A*": astar}


def run_search(problem, name):
    start = time.perf_counter()
    result = SEARCHES[name].search(problem)
    if result:
        result["algorithm"] = name
        result["time_ms"] = round((time.perf_counter() - start) * 1000, 3)
    return result
