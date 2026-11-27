import unittest
import triangle


class TriangleTestCase(unittest.TestCase):
    def test_area(self):
        res = triangle.area(6, 4)
        self.assertEqual(res, 12.0)

    def test_perimeter(self):
        res = triangle.perimeter(3, 4, 5)
        self.assertEqual(res, 12)

    def test_area_string_output(self):
        res = str(triangle.area(6, 4))
        self.assertEqual(res, "12.0")
        self.assertIsInstance(res, str)

    def test_perimeter_string_output(self):
        res = str(triangle.perimeter(3, 4, 5))
        self.assertEqual(res, "12")
        self.assertIsInstance(res, str)
