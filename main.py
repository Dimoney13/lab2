"""Лабораторная работа №2, вариант 24: точка входа."""

from tabulate import tabulate  # внешний пакет

from lab_python_oop import Arccosine, Arcsine

VARIANT = 24


def read_float(prompt, check=None):
    """Ввод действительного числа с повтором при ошибке."""
    while True:
        try:
            number = float(input(prompt))
            if check:
                check(number)
            return number
        except (ValueError, TypeError) as error:
            print("Ошибка:", error)


def read_function(cls):
    """Создание объекта выбранного класса с проверкой коэффициента."""
    while True:
        try:
            return cls(read_float("Введите коэффициент k: "))
        except ValueError as error:
            print("Ошибка:", error)


def show_table(function):
    """Таблица значений функции и двух её производных."""
    first = function.derivative()
    second = first.derivative()
    rows = [(x, function.value(x), first.value(x), second.value(x))
            for x in (-0.9, -0.5, 0.0, 0.5, 0.9)]
    print(tabulate(rows, headers=("x", "f(x)", "f'(x)", "f''(x)"),
                   tablefmt="grid", floatfmt=".4f"))


def demonstrate(function):
    """Демонстрация всех методов выбранного объекта."""
    print(function)
    x = read_float("Введите x из интервала (-1; 1): ",
                   function.derivative().check_argument)
    print(f"f(x) = {function.value(x):.4f} рад")
    print(f"f(x) = {function.value(x, degrees=True):.4f} град")
    first = function.derivative()
    second = first.derivative()
    print("Первая производная:", first)
    print(f"f'(x) = {first.value(x):.4f}")
    print("Вторая производная:", second)
    print(f"f''(x) = {second.value(x):.4f}")
    show_table(function)


def main():
    """Создание объектов и меню выбора типа объекта."""
    print(f"Вариант {VARIANT}. Созданные объекты:")
    for function in (Arcsine(VARIANT), Arccosine(VARIANT)):
        print(function)
        print("  производная:", function.derivative())

    classes = {"1": Arcsine, "2": Arccosine}
    while True:
        print("\n1 - арксинус, 2 - арккосинус, 0 - выход")
        choice = input("Ваш выбор: ").strip()
        if choice == "0":
            break
        if choice in classes:
            demonstrate(read_function(classes[choice]))
        else:
            print("Нет такого пункта меню")


if __name__ == "__main__":
    main()
