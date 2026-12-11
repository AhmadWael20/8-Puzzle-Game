"""
BFS - بحث بالعرض (Breadth-First Search)

بيفحص الحالات مستوى مستوى باستخدام queue (FIFO)، فأول مرة بنوصل فيها للهدف
بيبقى ده أقصر حل (optimal) لأن كل حركة تكلفتها 1.
العيب: بيخزن كل الحالات اللي على نفس المستوى فبيستهلك ذاكرة كبيرة.
"""
import time
from collections import deque

from puzzle.state import State, get_neighbors, is_goal
from puzzle.result import SolveResult


def _build_path(parent, goal):
    """بيمشي من الهدف للبداية عن طريق parent، وبعدين بيعكس المسار."""
    path, moves = [], []
    node = goal
    while node is not None:
        path.append(node)
        link = parent[node]
        if link is None:
            break
        moves.append(link[1])
        node = link[0]
    path.reverse()
    moves.reverse()
    return path, moves


def solve(initial: State) -> SolveResult:
    start = time.perf_counter()
    frontier = deque([initial])
    parent = {initial: None}        # state -> (الحالة السابقة, الحركة) ، وكمان بيعمل دور visited
    nodes_expanded = 0
    max_frontier = 1

    while frontier:
        current = frontier.popleft()
        nodes_expanded += 1

        if is_goal(current):
            path, moves = _build_path(parent, current)
            return SolveResult("BFS", True, path, moves, nodes_expanded,
                               max_frontier, time.perf_counter() - start)

        for move, nxt in get_neighbors(current):
            if nxt not in parent:
                parent[nxt] = (current, move)
                frontier.append(nxt)
        max_frontier = max(max_frontier, len(frontier))

    return SolveResult("BFS", False, nodes_expanded=nodes_expanded,
                       max_frontier=max_frontier,
                       time_sec=time.perf_counter() - start)
