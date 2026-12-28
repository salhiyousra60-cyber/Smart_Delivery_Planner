import unittest
from module_E.assignment import assignment_branch_and_bound


class TestAssignment(unittest.TestCase):
    def test_basic(self):
        result = assignment_branch_and_bound([[9, 2, 7], [6, 4, 3], [5, 8, 1]])
        self.assertEqual(result["cost"], 9)

    def test_empty(self):
        self.assertEqual(assignment_branch_and_bound([])["cost"], 0)

    def test_one_row(self):
        self.assertEqual(assignment_branch_and_bound([[5]])["assignment"], [0])

    def test_forbidden(self):
        result = assignment_branch_and_bound([[1, None], [None, 2]])
        self.assertEqual(result["cost"], 3)

    def test_infeasible(self):
        result = assignment_branch_and_bound([[None, 1], [None, 2]])
        self.assertEqual(result["assignment"], [])
