import unittest
import rectangle

class RectangleTestCase(unittest.TestCase):

    def test_area(self):
        res = rectangle.area(5, 10)
        self.assertEqual(res, 50)

    def test_perimeter(self):
        res = rectangle.perimeter(5, 10)
        self.assertEqual(res, 30)