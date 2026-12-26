"""Бесконечный генератор простых чисел."""

from collections.abc import Iterator


def prime_generator() -> Iterator[int]:
    """Бесконечно выдаёт простые числа по возрастанию."""
    number = 2

    while True:
        is_prime = True
        divisor = 2

        while divisor * divisor <= number:
            if number % divisor == 0:
                is_prime = False
                break

            divisor += 1

        if is_prime:
            yield number

        number += 1


def main() -> None:
    """Выводит простые числа."""
    print("Нажмите Enter чтобы вывести простое число")
    print("Введите '0' чтобы завершить работу программы")

    primes_gen = prime_generator()

    while True:
        choice = input()

        if choice == '0':
            break

        # Получаем следующее значение генератора
        print(next(primes_gen))

if __name__ == "__main__":
    main()