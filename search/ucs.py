# Uniform Cost Search: بيختار أرخص تكلفة من البداية g(n)
# بيضمن أقل تكلفة
from .common import best_first_search


def search(problem):
    return best_first_search(problem, lambda order, g, state: g,
                             update_cheaper=True)
