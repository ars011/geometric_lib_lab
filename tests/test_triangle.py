import unittest
import triangle

class TriangleTestCase(unittest.TestCase):

    def test_area(self):
        res = triangle.area(6, 3)
        self.assertEqual(res, 9)

    def test_perimeter(self):
        res = triangle.perimeter(3, 4, 5)
        self.assertEqual(res, 12)

    def test_zero_base(self):
        self.assertEqual(triangle.area(0, 5), 0)

    def test_zero_height(self):
        self.assertEqual(triangle.area(5, 0), 0)

    def test_negative_base(self):
        self.assertEqual(triangle.area(-5, 3), -7.5)

    def test_negative_height(self):
        self.assertEqual(triangle.area(5, -3), -7.5)

    def test_negative_side_perimeter(self):
        self.assertEqual(triangle.perimeter(-3, 4, 5), 6)

    def test_string_base(self):
        with self.assertRaises((TypeError, ValueError)):
            triangle.area("abc", 3)

    def test_empty_string_base(self):
        with self.assertRaises((TypeError, ValueError)):
            triangle.area("", 3)