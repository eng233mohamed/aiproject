# A*: f(n) = g(n) + h(n)
# بيجمع بين UCS و Greedy، وبيجيب أقل تكلفة لأن h مش بتزود عن الحقيقة
from .common import best_first_search


def search(problem):
    return best_first_search(problem,
                             lambda order, g, state: g + problem.heuristic(state),
                             update_cheaper=True)
