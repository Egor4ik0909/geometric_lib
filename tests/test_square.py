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
