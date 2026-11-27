import math
import unittest

import circle


class CircleTestCase(unittest.TestCase):
    def test_area(self):
        res = circle.area(5)
        self.assertAlmostEqual(res, 78.53981633974483)

    def test_perimeter(self):
        res = circle.perimeter(5)
        self.assertAlmostEqual(res, 31.41592653589793)

    def test_area_string_output(self):
        res = str(circle.area(5))
        self.assertEqual(res, "78.53981633974483")
        self.assertIsInstance(res, str)

    def test_perimeter_string_output(self):
        res = str(circle.perimeter(5))
        self.assertEqual(res, "31.41592653589793")
        self.assertIsInstance(res, str)

    def test_zero(self):
        self.assertAlmostEqual(circle.area(0), 0)
        self.assertAlmostEqual(circle.perimeter(0), 0)

    def test_negative_numbers(self):
        self.assertAlmostEqual(circle.area(-5), 78.53981633974483)
        self.assertAlmostEqual(circle.perimeter(-5), -31.41592653589793)

    def test_large_numbers(self):
        r = 1_000_000
        self.assertAlmostEqual(circle.area(r), math.pi * r * r)
        self.assertAlmostEqual(circle.perimeter(r), 2 * math.pi * r)

    def test_none_input(self):
        with self.assertRaises(TypeError):
            circle.area(None)
        with self.assertRaises(TypeError):
            circle.perimeter(None)
