import unittest
import square

class SquareTestCase(unittest.TestCase):

    def test_area(self):
        res = square.area(5)
        self.assertEqual(res, 25)

    def test_perimeter(self):
        res = square.perimeter(5)
        self.assertEqual(res, 20)

    def test_zero_side(self):
        self.assertEqual(square.area(0), 0)
        self.assertEqual(square.perimeter(0), 0)

    def test_negative_side(self):
        self.assertEqual(square.area(-5), 25)

    def test_negative_side_perimeter(self):
        self.assertEqual(square.perimeter(-5), -20)

    def test_string_side(self):
        with self.assertRaises((TypeError, ValueError)):
            square.area("abc")

    def test_empty_string_side(self):
        with self.assertRaises((TypeError, ValueError)):
            square.area("")