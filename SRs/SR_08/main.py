"""Главное меню программы для лабораторной работы."""

from fibonacci import fibonacci
from geometry import circle_area, rectangle_area, triangle_area
from power import compare_power_speed, iterative_power, recursive_power
from string_utils import sort_strings


def print_menu():
    """Выводит главное меню."""
    print("\nМЕНЮ")
    print("1. Площадь круга")
    print("2. Площадь прямоугольника")
    print("3. Площадь треугольника")
    print("4. Возведение в степень")
    print("5. Сравнение скорости возведения в степень")
    print("6. Число Фибоначчи")
    print("7. Сортировка строк")
    print("0. Выход")


def main():
    """Обрабатывает выбор пользователя и вызывает нужные функции."""
    while True:
        print_menu()
        choice = input("Выберите пункт меню: ").strip()

        try:
            if choice == "1":
                radius = float(input("Введите радиус круга: "))

                pi_input = input(
                    "Введите значение pi или нажмите Enter для 3.14159: "
                ).strip()

                if pi_input:
                    result = circle_area(radius, float(pi_input))
                else:
                    result = circle_area(radius)

                print(f"Площадь круга: {result}")

            elif choice == "2":
                width = float(input("Введите ширину прямоугольника: "))
                height = float(input("Введите высоту прямоугольника: "))

                result = rectangle_area(width, height)
                print(f"Площадь прямоугольника: {result}")

            elif choice == "3":
                base = float(input("Введите основание треугольника: "))
                height = float(input("Введите высоту треугольника: "))

                result = triangle_area(base, height)
                print(f"Площадь треугольника: {result}")

            elif choice == "4":
                base = float(input("Введите основание степени: "))
                exp = int(input("Введите целый показатель степени: "))

                recursive_result = recursive_power(base, exp)
                iterative_result = iterative_power(base, exp)

                print(f"Рекурсивный результат: {recursive_result}")
                print(f"Итеративный результат: {iterative_result}")
                print(f"Результат оператора **: {base**exp}")

            elif choice == "5":
                base = float(input("Введите основание степени: "))
                exp = int(input("Введите целый показатель степени: "))
                repetitions = 1000

                recursive_time, iterative_time, builtin_time = (
                    compare_power_speed(base, exp, repetitions)
                )

                print(f"\nВремя за {repetitions} вычислений:")
                print(f"Рекурсия: {recursive_time:.6f} мс")
                print(f"Цикл:     {iterative_time:.6f} мс")
                print(f"Оператор **: {builtin_time:.6f} мс")

            elif choice == "6":
                n = int(input("Введите номер числа Фибоначчи: "))
                print(f"Число Фибоначчи: {fibonacci(n)}")

            elif choice == "7":
                text = input("Введите строки через запятую: ")
                strings = [item.strip() for item in text.split(",")]

                result = sort_strings(strings)

                print("Отсортированные строки:")
                for item in result:
                    print(item)

            elif choice == "0":
                print("Программа завершена.")
                break

            else:
                print("Такого пункта меню нет. Попробуйте ещё раз.")

        except ValueError as error:
            print(f"Ошибка ввода: {error}")

        except RecursionError:
            print(
                "Ошибка: превышена допустимая глубина рекурсии. "
                "Введите меньшее число."
            )

        except OverflowError:
            print("Ошибка: результат слишком велик для вычисления.")


if __name__ == "__main__":
    main()