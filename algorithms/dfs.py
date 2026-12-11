"""
DFS - بحث بالعمق (Depth-First Search) مع Depth Limit

بينزل في فرع واحد لحد الآخر قبل ما يجرب غيره باستخدام stack (LIFO).
- مستهلك ذاكرة أقل من BFS.
- مش بيضمن أقصر حل (ممكن يلاقي حل طويل الأول).
- من غير depth limit ممكن يدخل في فرع ملوش نهاية، عشان كده بنحط حد أقصى للعمق.
- بنفتكر أقل عمق وصلنا بيه لكل حالة، وبنسمح بإعادة زيارتها لو وصلنا ليها بعمق أقل.
"""
import time

from puzzle.state import State, get_neighbors, is_goal
from puzzle.result import SolveResult

DEFAULT_DEPTH_LIMIT = 30


def solve(initial: State, depth_limit: int = DEFAULT_DEPTH_LIMIT) -> SolveResult:
    start = time.perf_counter()
    # كل عنصر في الـ stack: (الحالة, الحركة اللي جابتها, العقدة الأب, العمق)
    stack = [(initial, None, None, 0)]
    best_depth = {initial: 0}
    nodes_expanded = 0
    max_frontier = 1

    while stack:
        node = stack.pop()
        state, _, _, depth = node
        nodes_expanded += 1

        if is_goal(state):
            path, moves = [], []
            cur = node
            while cur is not None:
                path.append(cur[0])
                if cur[1] is not None:
                    moves.append(cur[1])
                cur = cur[2]
            path.reverse()
            moves.reverse()
            return SolveResult("DFS", True, path, moves, nodes_expanded, max_frontier,
                               time.perf_counter() - start,
                               note=f"depth limit = {depth_limit}")

        if depth == depth_limit:
            continue

        for move, nxt in reversed(get_neighbors(state)):
            d = depth + 1
            if nxt not in best_depth or best_depth[nxt] > d:
                best_depth[nxt] = d
                stack.append((nxt, move, node, d))
        max_frontier = max(max_frontier, len(stack))

    return SolveResult("DFS", False, nodes_expanded=nodes_expanded,
                       max_frontier=max_frontier,
                       time_sec=time.perf_counter() - start,
                       note=f"depth limit = {depth_limit}")
