"""Unit tests for MyProgram.py."""
import unittest

from MyProgram import add, greet


class TestMyProgram(unittest.TestCase):
    def test_greet(self):
        self.assertEqual(greet("Walid"), "Hello, Walid!")

    def test_add(self):
        self.assertEqual(add(2, 3), 5)


if __name__ == "__main__":
    unittest.main()
