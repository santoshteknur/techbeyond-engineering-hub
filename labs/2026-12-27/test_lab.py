import unittest
from lab import dispatch

class TestLab(unittest.TestCase):
    def test_case_0(self):
        self.assertEqual(dispatch({'a': [1, 2], 'b': [3]}), [('a', 1), ('b', 3), ('a', 2)])
    def test_case_1(self):
        self.assertEqual(dispatch({'a': [], 'b': [1]}), [('b', 1)])
    def test_case_2(self):
        self.assertEqual(dispatch({}), [])
    def test_case_3(self):
        self.assertEqual(dispatch({'a': [1, 2]}), [('a', 1), ('a', 2)])
