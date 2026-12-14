# Iterative Deepening: بنشغل DLS بعمق 0 وبعدين 1 وبعدين 2 لحد ما نلاقي الهدف
from .common import make_result
from .dls import depth_limited


def search(problem):
    total = 0                               # مجموع النودز في كل اللفات
    for limit in range(problem.rows * problem.cols):
        path, cost, cutoff, explored = depth_limited(problem, limit)
        total += len(explored)
        if path:
            return make_result(path, cost, total, explored)
        if not cutoff:                      # مفيش حاجة أعمق ندور فيها
            break
    return None
