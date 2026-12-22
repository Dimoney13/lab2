"""Абстрактный базовый класс функции одной переменной."""

import math
from abc import ABC, abstractmethod


class Function(ABC):
    """Функция одной переменной вида y = k * g(x)."""

    def __init__(self, coefficient=1.0):
        # Сохранение через свойство, чтобы сработала проверка
        self.coefficient = coefficient

    @property
    def coefficient(self):
        """Числовой множитель k перед функцией."""
        return self.__coefficient

    @coefficient.setter
    def coefficient(self, value):
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise TypeError("Коэффициент должен быть числом")
        if not math.isfinite(value) or value == 0:
            raise ValueError("Коэффициент должен быть конечным и не равным 0")
        self.__coefficient = float(value)

    def in_domain(self, x):
        """Входит ли x в область определения: [-1; 1]."""
        return -1 <= x <= 1

    def domain(self):
        """Область определения в виде строки."""
        return "[-1; 1]"

    def check_argument(self, x):
        """Исключение, если x не входит в область определения."""
        if not self.in_domain(x):
            raise ValueError(
                f"x = {x:g} не входит в область определения {self.domain()}")

    @abstractmethod
    def value(self, x):
        """Значение функции в точке x."""

    @abstractmethod
    def derivative(self):
        """Новый объект, представляющий производную текущего."""

    def __str__(self):
        return "Функция с коэффициентом k = {:g}, D = {}".format(
            self.coefficient, self.domain())
