# Greedy: بيبص على h(n) بس (قربنا قد إيه من الهدف)
# سريع بس مش بيضمن أحسن طريق
from .common import best_first_search


def search(problem):
    return best_first_search(problem,
                             lambda order, g, state: problem.heuristic(state))
