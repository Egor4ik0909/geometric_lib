import unittest
import rectangle


class RectangleTestCase(unittest.TestCase):
    def test_area(self):
        res = rectangle.area(5, 3)
        self.assertEqual(res, 15)

    def test_perimeter(self):
        res = rectangle.perimeter(5, 3)
        self.assertEqual(res, 16)
