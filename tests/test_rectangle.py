import unittest
import rectangle

class RectangleTestCase(unittest.TestCase):
    def test_area(self):
        res = rectangle.area(5, 3)
        self.assertEqual(res, 15)

    def test_perimeter(self):
        res = rectangle.perimeter(5, 3)
        self.assertEqual(res, 16)

    def test_area_string_output(self):
        res = str(rectangle.area(5, 3))
        self.assertEqual(res, "15")
        self.assertIsInstance(res, str)

    def test_perimeter_string_output(self):
        res = str(rectangle.perimeter(5, 3))
        self.assertEqual(res, "16")
        self.assertIsInstance(res, str)
