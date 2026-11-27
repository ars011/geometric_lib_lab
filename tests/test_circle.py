import unittest
import circle

class CircleTestCase(unittest.TestCase):

    def test_area(self):
        res = circle.area(5)
        self.assertAlmostEqual(res, 78.53981633974483)

    def test_perimeter(self):
        res = circle.perimeter(5)
        self.assertAlmostEqual(res, 31.41592653589793)

    def test_zero_radius(self):
        self.assertEqual(circle.area(0), 0)
        self.assertEqual(circle.perimeter(0), 0)

    def test_negative_radius(self):
        self.assertAlmostEqual(circle.area(-5), 78.53981633974483)

    def test_negative_radius_perimeter(self):
        self.assertAlmostEqual(circle.perimeter(-5), -31.41592653589793)

    def test_string_radius(self):
        with self.assertRaises((TypeError, ValueError)):
            circle.area("abc")

    def test_empty_string_radius(self):
        with self.assertRaises((TypeError, ValueError)):
            circle.area("")