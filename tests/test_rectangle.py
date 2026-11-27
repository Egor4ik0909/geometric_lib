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

    def test_zero(self):
        self.assertEqual(rectangle.area(0, 0), 0)
        self.assertEqual(rectangle.perimeter(0, 0), 0)

    def test_negative_numbers(self):
        self.assertEqual(rectangle.area(-5, 3), -15)
        self.assertEqual(rectangle.perimeter(-5, 3), -4)

    def test_large_numbers(self):
        a = 1_000_000
        b = 1_000_000
        self.assertEqual(rectangle.area(a, b), 1_000_000_000_000)
        self.assertEqual(rectangle.perimeter(a, b), 4_000_000)

    def test_none_input(self):
        with self.assertRaises(TypeError):
            rectangle.area(None, 3)
        with self.assertRaises(TypeError):
            rectangle.perimeter(None, 3)
