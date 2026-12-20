import unittest

from src.compute import score


class ScoreTest(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(score([]), 0)
