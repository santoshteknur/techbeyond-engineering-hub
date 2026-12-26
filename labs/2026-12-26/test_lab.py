import unittest
from lab import replay

class TestLab(unittest.TestCase):
    def test_case_0(self):
        self.assertEqual(replay(['a', 'b', 'a', 'c'], 2), (1, ['a', 'c']))
    def test_case_1(self):
        self.assertEqual(replay(['a', 'b', 'a'], 1), (0, ['a']))
    def test_case_2(self):
        self.assertEqual(replay(['a', 'a'], 0), (0, []))
    def test_case_3(self):
        self.assertEqual(replay([], 2), (0, []))
