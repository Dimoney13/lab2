"""Модульные тесты классов."""

import math
import unittest

from lab_python_oop import Arccosine, Arcsine


class TestFunctions(unittest.TestCase):

    def test_values(self):
        self.assertAlmostEqual(Arcsine(2).value(1), math.pi)
        self.assertAlmostEqual(Arccosine().value(0, degrees=True), 90)

    def test_derivatives(self):
        h = 1e-5
        for function in (Arcsine(3), Arccosine(3)):
            for _ in range(3):
                derivative = function.derivative()
                numeric = (function.value(0.3 + h)
                           - function.value(0.3 - h)) / (2 * h)
                self.assertAlmostEqual(derivative.value(0.3), numeric, 4)
                function = derivative

    def test_restrictions(self):
        with self.assertRaises(ValueError):
            Arcsine(0)
        with self.assertRaises(ValueError):
            Arcsine().value(2)
        with self.assertRaises(ValueError):
            Arccosine().derivative().value(1)


if __name__ == "__main__":
    unittest.main()
