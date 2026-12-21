"""Функции возведения в степень и сравнения скорости их работы."""

import timeit


def recursive_power(base, exp):
    """Возводит число в целую степень с помощью рекурсии."""
    if not isinstance(exp, int):
        raise ValueError("Показатель степени должен быть целым числом.")

    if base == 0 and exp < 0:
        raise ValueError("Ноль нельзя возвести в отрицательную степень.")

    if exp == 0:
        return 1

    if exp < 0:
        return 1 / recursive_power(base, -exp)

    return base * recursive_power(base, exp - 1)


def iterative_power(base, exp):
    """Возводит число в целую степень с помощью цикла."""
    if not isinstance(exp, int):
        raise ValueError("Показатель степени должен быть целым числом.")

    if base == 0 and exp < 0:
        raise ValueError("Ноль нельзя возвести в отрицательную степень.")

    result = 1

    for _ in range(abs(exp)):
        result *= base

    if exp < 0:
        return 1 / result

    return result


def compare_power_speed(base, exp, repetitions=1000):
    """Измеряет время работы трёх способов возведения в степень."""
    if repetitions <= 0:
        raise ValueError("Количество повторений должно быть положительным.")

    # Проверяем входные данные до начала измерений.
    recursive_power(base, exp)

    recursive_time = timeit.timeit(
        lambda: recursive_power(base, exp),
        number=repetitions,
    )

    iterative_time = timeit.timeit(
        lambda: iterative_power(base, exp),
        number=repetitions,
    )

    builtin_time = timeit.timeit(
        lambda: base**exp,
        number=repetitions,
    )

    return recursive_time*1_000, iterative_time*1_000, builtin_time*1_000