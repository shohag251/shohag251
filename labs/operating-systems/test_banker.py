import unittest
from banker import safety_sequence

class SafetyTests(unittest.TestCase):
    def test_safe(self):
        self.assertEqual(safety_sequence([[1], [1]], [[2], [3]], [1]), [0, 1])

    def test_unsafe(self):
        self.assertIsNone(safety_sequence([[1], [1]], [[3], [3]], [1]))

    def test_invalid(self):
        with self.assertRaises(ValueError):
            safety_sequence([[2]], [[1]], [0])

if __name__ == "__main__":
    unittest.main()
