import unittest

import square


class SquareTestCase(unittest.TestCase):
    def test_area(self):
        res = square.area(5)
        self.assertEqual(res, 25)

    def test_perimeter(self):
        res = square.perimeter(5)
        self.assertEqual(res, 20)

    def test_area_string_output(self):
        res = str(square.area(5))
        self.assertEqual(res, "25")
        self.assertIsInstance(res, str)

    def test_perimeter_string_output(self):
        res = str(square.perimeter(5))
        self.assertEqual(res, "20")
        self.assertIsInstance(res, str)

    def test_zero(self):
        self.assertEqual(square.area(0), 0)
        self.assertEqual(square.perimeter(0), 0)

    def test_negative_numbers(self):
        self.assertEqual(square.area(-5), 25)
        self.assertEqual(square.perimeter(-5), -20)

    def test_large_numbers(self):
        a = 1_000_000
        self.assertEqual(square.area(a), 1_000_000_000_000)
        self.assertEqual(square.perimeter(a), 4_000_000)

    def test_none_input(self):
        with self.assertRaises(TypeError):
            square.area(None)
        with self.assertRaises(TypeError):
            square.perimeter(None)
