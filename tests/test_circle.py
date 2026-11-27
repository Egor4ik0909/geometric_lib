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
