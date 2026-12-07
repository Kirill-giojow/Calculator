import unittest
from main import add, subtract, multiply, divide, average

class TestCalculator(unittest.TestCase):

    def test_add(self):
        self.assertEqual(add(10, 5), 15)

    def test_subtract(self):
        self.assertEqual(subtract(10, 5), 5)

    def test_multiply(self):
        self.assertEqual(multiply(10, 5), 50)

    def test_divide(self):
        self.assertEqual(divide(10, 5), 2)

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError):
            divide(10, 0)

    def test_average(self):
        self.assertEqual(average([10, 20, 30, 40, 50]), 30)

    def test_empty_list(self):
        with self.assertRaises(ValueError):
            average([])

if __name__ == "__main__":
    unittest.main()