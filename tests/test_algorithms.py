"""
اختبار تلقائي لأي خوارزمية: بيتأكد إن الحل صح (المسار سليم وبيوصل للهدف).
الخوارزمية اللي لسه متنفذتش بتتخطى (skip) ومش بتفشل.
شغله: python -m unittest discover -s tests -t .
"""
import unittest
from algorithms import ALGORITHMS
from puzzle.state import GOAL, get_neighbors, random_state

# ألغاز سهلة ومتوسطة (DFS ممكن يحتاج depth limit كبير للصعب)
CASES = [
    (1, 2, 3, 4, 5, 6, 7, 0, 8),            # حركة واحدة
    (1, 2, 3, 4, 0, 6, 7, 5, 8),            # حركتين
    (1, 2, 3, 0, 4, 6, 7, 5, 8),            # 3 حركات
    random_state(shuffle_moves=12, seed=1),
    random_state(shuffle_moves=12, seed=2),
]


class TestAlgorithms(unittest.TestCase):
    def check_valid(self, name, start, result):
        self.assertTrue(result.solved, f"{name} ملقاش حل لـ {start}")
        self.assertEqual(result.path[0], start)
        self.assertEqual(result.path[-1], GOAL)
        self.assertEqual(len(result.path), len(result.moves) + 1)
        for a, b in zip(result.path, result.path[1:]):
            self.assertIn(b, [s for _, s in get_neighbors(a)], "حركة غير صالحة في المسار")

    def test_all_algorithms(self):
        for name, solver in ALGORITHMS.items():
            for start in CASES:
                with self.subTest(algorithm=name, start=start):
                    try:
                        result = solver(start)
                    except NotImplementedError:
                        self.skipTest(f"{name} لسه متنفذش")
                    self.check_valid(name, start, result)

    def test_bfs_and_astar_are_optimal_and_equal(self):
        """BFS و A* (مع heuristic مقبولة) لازم يطلعوا نفس طول أقصر حل."""
        bfs, astar = ALGORITHMS["BFS"], ALGORITHMS["A*"]
        for start in CASES:
            try:
                a, b = bfs(start), astar(start)
            except NotImplementedError:
                self.skipTest("BFS أو A* لسه متنفذوش")
            self.assertEqual(a.cost, b.cost, f"طول الحل مختلف لـ {start}")


if __name__ == "__main__":
    unittest.main()
