"""Класс функции y = k * arcsin(x)."""

import math

from .derivative import Derivative
from .function import Function


class Arcsine(Function):
    """Арксинус."""

    def __init__(self, coefficient=1.0):
        super().__init__(coefficient)

    def value(self, x, degrees=False):
        """Значение в точке x; при degrees=True угол берётся в градусах."""
        self.check_argument(x)
        angle = math.asin(x)
        if degrees:
            angle = math.degrees(angle)
        return self.coefficient * angle

    def derivative(self):
        # (k * arcsin x)' = k * (1 - x^2)^(-1/2)
        return Derivative((self.coefficient,), 1)

    def __str__(self):
        return "y = {:g}·arcsin(x), D = {}".format(
            self.coefficient, self.domain())
