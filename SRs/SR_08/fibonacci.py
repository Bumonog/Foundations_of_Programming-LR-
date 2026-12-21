"""Рекурсивное вычисление чисел Фибоначчи с кэшированием."""

from functools import lru_cache


@lru_cache(maxsize=None)
def fibonacci(n):
    """Возвращает n-е число Фибоначчи."""
    if not isinstance(n, int) or n < 0:
        raise ValueError("Номер числа должен быть неотрицательным целым.")

    if n == 0:
        return 0

    if n == 1:
        return 1

    return fibonacci(n - 1) + fibonacci(n - 2)