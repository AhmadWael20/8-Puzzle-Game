"""
A* Search + Heuristics

بنختار دايماً الحالة اللي أقل f = g + h
    g = عدد الحركات من البداية للحالة دي
    h = تقدير (heuristic) للحركات المتبقية للهدف
لو الـ heuristic مقبولة (admissible: عمرها ما بتبالغ) A* بيضمن أقصر حل
وبيفحص عقد أقل بكتير من BFS.

الـ heuristics:
  - Manhattan: مجموع مسافة كل مربع عن مكانه الصحيح (أدق وأفضل)
  - Misplaced: عدد المربعات اللي مش في مكانها (أبسط وأضعف)
"""
import heapq
import itertools
import time

from puzzle.state import State, GOAL, get_neighbors, is_goal
from puzzle.result import SolveResult


def misplaced(state: State) -> int:
    return sum(1 for s, g in zip(state, GOAL) if s != 0 and s != g)


def manhattan(state: State) -> int:
    total = 0
    for idx, tile in enumerate(state):
        if tile == 0:
            continue
        goal_idx = tile - 1
        total += abs(idx // 3 - goal_idx // 3) + abs(idx % 3 - goal_idx % 3)
    return total


def solve(initial: State, heuristic=manhattan) -> SolveResult:
    name = "A*" if heuristic is manhattan else "A* (Misplaced)"
    start = time.perf_counter()
    counter = itertools.count()          # لكسر التعادل بين الحالات اللي ليها نفس f
    open_heap = [(heuristic(initial), next(counter), 0, initial)]
    g_cost = {initial: 0}
    parent = {initial: None}
    closed = set()
    nodes_expanded = 0
    max_frontier = 1

    while open_heap:
        _, _, g, current = heapq.heappop(open_heap)
        if current in closed:
            continue
        closed.add(current)
        nodes_expanded += 1

        if is_goal(current):
            path, moves = [], []
            node = current
            while node is not None:
                path.append(node)
                link = parent[node]
                if link is None:
                    break
                moves.append(link[1])
                node = link[0]
            path.reverse()
            moves.reverse()
            return SolveResult(name, True, path, moves, nodes_expanded, max_frontier,
                               time.perf_counter() - start)

        for move, nxt in get_neighbors(current):
            new_g = g + 1
            if nxt not in g_cost or new_g < g_cost[nxt]:
                g_cost[nxt] = new_g
                parent[nxt] = (current, move)
                heapq.heappush(open_heap, (new_g + heuristic(nxt), next(counter), new_g, nxt))
        max_frontier = max(max_frontier, len(open_heap))

    return SolveResult(name, False, nodes_expanded=nodes_expanded,
                       max_frontier=max_frontier,
                       time_sec=time.perf_counter() - start)


def solve_misplaced(initial: State) -> SolveResult:
    return solve(initial, misplaced)
