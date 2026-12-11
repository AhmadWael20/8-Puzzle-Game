import unittest
from puzzle.state import GOAL, is_goal, get_neighbors, is_solvable, random_state


class TestState(unittest.TestCase):
    def test_goal(self):
        self.assertTrue(is_goal(GOAL))

    def test_neighbors_corner_and_center(self):
        self.assertEqual(len(get_neighbors((0, 1, 2, 3, 4, 5, 6, 7, 8))), 2)
        self.assertEqual(len(get_neighbors((1, 2, 3, 4, 0, 5, 6, 7, 8))), 4)

    def test_solvable(self):
        self.assertTrue(is_solvable(GOAL))
        self.assertFalse(is_solvable((1, 2, 3, 4, 5, 6, 8, 7, 0)))

    def test_random_is_solvable(self):
        for seed in range(50):
            self.assertTrue(is_solvable(random_state(seed=seed)))


if __name__ == "__main__":
    unittest.main()
