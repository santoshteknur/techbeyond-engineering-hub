import unittest
from lab import simulate

class TestLab(unittest.TestCase):
    def test_case_0(self):
        self.assertEqual(simulate([('a', 0), ('a', 1), ('a', 2)], 2, 10), [True, True, False])
    def test_case_1(self):
        self.assertEqual(simulate([('a', 0), ('a', 10)], 1, 10), [True, True])
    def test_case_2(self):
        self.assertEqual(simulate([('a', 0), ('b', 0)], 1, 10), [True, True])
    def test_case_3(self):
        self.assertEqual(simulate([], 1, 10), [])
