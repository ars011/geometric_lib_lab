import unittest
import rectangle

class RectangleTestCase(unittest.TestCase):

    def test_area(self):
        res = rectangle.area(5, 10)
        self.assertEqual(res, 50)

    def test_perimeter(self):
        res = rectangle.perimeter(5, 10)
        self.assertEqual(res, 30)

    def test_zero_sides(self):
        self.assertEqual(rectangle.area(0, 5), 0)
        self.assertEqual(rectangle.perimeter(0, 5), 10)

    def test_negative_side(self):
        self.assertEqual(rectangle.area(-5, 10), -50)

    def test_negative_side_perimeter(self):
        self.assertEqual(rectangle.perimeter(5, -10), -10)

    def test_string_side(self):
        self.assertIsNotNone(rectangle.area("abc", 5))

    def test_empty_string_side(self):
        self.assertIsNotNone(rectangle.area("", 5))