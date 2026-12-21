"""Функции для вычисления площадей геометрических фигур."""


def circle_area(radius, pi=3.14159):
    """Возвращает площадь круга с заданным радиусом."""
    if radius < 0:
        raise ValueError("Радиус не может быть отрицательным.")

    if pi <= 0:
        raise ValueError("Значение pi должно быть положительным.")

    return pi * radius**2


def rectangle_area(width, height):
    """Возвращает площадь прямоугольника."""
    if width < 0 or height < 0:
        raise ValueError("Стороны прямоугольника не могут быть отрицательными.")

    return width * height


def triangle_area(base, height):
    """Возвращает площадь треугольника по основанию и высоте."""
    if base < 0 or height < 0:
        raise ValueError("Основание и высота не могут быть отрицательными.")

    return base * height / 2