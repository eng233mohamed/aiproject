# Breadth-First Search: اللي دخل الأول يطلع الأول (FIFO)
# بيدور مستوى مستوى، فبيجيب أقل عدد خطوات بس مش شرط أقل تكلفة
from .common import best_first_search


def search(problem):
    return best_first_search(problem, lambda order, g, state: order)
