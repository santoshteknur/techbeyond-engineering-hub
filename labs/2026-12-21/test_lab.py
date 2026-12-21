import unittest
from lab import consume

class TestLab(unittest.TestCase):
    def test_case_0(self):
        self.assertEqual(consume([('a', 'tea', 2), ('a', 'tea', 2)]), {'tea': 2})
    def test_case_1(self):
        self.assertEqual(consume([('a', 'tea', 2), ('b', 'tea', 3)]), {'tea': 5})
    def test_case_2(self):
        self.assertEqual(consume([]), {})
    def test_case_3(self):
        self.assertEqual(consume([('a', 'tea', 1), ('b', 'coffee', 4)]), {'tea': 1, 'coffee': 4})
