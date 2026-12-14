# Depth-First Search: اللي دخل الآخر يطلع الأول (LIFO)
# بيمشي في طريق لحد آخره، وممكن يجيب طريق طويل
from .common import best_first_search


def search(problem):
    return best_first_search(problem, lambda order, g, state: -order)
