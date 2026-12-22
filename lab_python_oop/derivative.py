"""Класс производной арксинуса и арккосинуса любого порядка.

Все такие производные имеют вид y = P(x) / (1 - x^2)^(m/2),
где P(x) - многочлен, m - нечётное натуральное число.
"""

import math

from .function import Function


class Derivative(Function):
    """Производная обратной тригонометрической функции."""

    def __init__(self, polynomial, power):
        # Общий множитель уже учтён в многочлене, поэтому k = 1
        super().__init__(1.0)
        self.polynomial = polynomial
        self.power = power

    @property
    def polynomial(self):
        """Коэффициенты P(x) по возрастанию степеней."""
        return self.__polynomial

    @polynomial.setter
    def polynomial(self, value):
        items = tuple(float(a) for a in value)
        if not items or not all(math.isfinite(a) for a in items):
            raise ValueError("Нужен непустой набор конечных коэффициентов")
        self.__polynomial = items

    @property
    def power(self):
        """Число m в знаменателе (1 - x^2)^(m/2)."""
        return self.__power

    @power.setter
    def power(self, value):
        if not isinstance(value, int) or value < 1 or value % 2 == 0:
            raise ValueError("m должно быть нечётным натуральным числом")
        self.__power = value

    # Переопределяются только здесь: в точках -1 и 1 производной нет
    def in_domain(self, x):
        return -1 < x < 1

    def domain(self):
        return "(-1; 1)"

    def value(self, x):
        self.check_argument(x)
        numerator = sum(a * x ** i for i, a in enumerate(self.polynomial))
        return self.coefficient * numerator / (1 - x * x) ** (self.power / 2)

    def derivative(self):
        # (P / (1-x^2)^(m/2))' = (P'(1-x^2) + m*x*P) / (1-x^2)^((m+2)/2)
        result = [0.0] * (len(self.polynomial) + 1)
        for i, a in enumerate(self.polynomial):
            if i > 0:
                result[i - 1] += i * a
                result[i + 1] -= i * a
            result[i + 1] += self.power * a
        # Удаление нулевых старших коэффициентов
        while len(result) > 1 and result[-1] == 0:
            result.pop()
        return Derivative(result, self.power + 2)

    def __polynomial_text(self):
        """Текстовая запись многочлена P(x)."""
        text = ""
        for i, a in enumerate(self.polynomial):
            if a == 0:
                continue
            x_part = "" if i == 0 else "x" if i == 1 else f"x^{i}"
            number = f"{abs(a):g}"
            if x_part and abs(a) == 1:
                number = ""
            sign = "-" if a < 0 else "+"
            if text:
                text += f" {sign} {number}{x_part}"
            else:
                text = ("-" if a < 0 else "") + number + x_part
        return text or "0"

    def __str__(self):
        return "y = ({}) / (1 - x^2)^({}/2), D = {}".format(
            self.__polynomial_text(), self.power, self.domain())
