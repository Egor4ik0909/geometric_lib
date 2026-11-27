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

    def test_zero(self):
        self.assertEqual(triangle.area(6, 0), 0.0)
        self.assertEqual(triangle.perimeter(0, 0, 0), 0)

    def test_negative_numbers(self):
        self.assertEqual(triangle.area(6, -4), -12.0)
        self.assertEqual(triangle.perimeter(-3, 4, 5), 6)

    def test_large_numbers(self):
        value = 1_000_000
        self.assertEqual(triangle.area(value, value), 500_000_000_000.0)
        self.assertEqual(triangle.perimeter(value, value, value), 3_000_000)

    def test_none_input(self):
        with self.assertRaises(TypeError):
            triangle.area(None, 4)
        with self.assertRaises(TypeError):
            triangle.perimeter(None, 4, 5)
