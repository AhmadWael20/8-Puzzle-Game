from .bfs import solve as bfs_solve
from .dfs import solve as dfs_solve
from .astar import solve as astar_solve, solve_misplaced as astar_misplaced_solve

# كل الخوارزميات هنا. أي خوارزمية جديدة بتتسجل في القاموس ده.
ALGORITHMS = {
    "BFS": bfs_solve,
    "DFS": dfs_solve,
    "A*": astar_solve,                       # Manhattan
    "A* (Misplaced)": astar_misplaced_solve,
}
