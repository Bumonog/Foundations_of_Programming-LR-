"""Инверсия словаря с учётом повторяющихся значений."""


def invert_dictionary(data: dict[str, int]) -> dict[int, list[str]]:
    """Создаёт словарь, где каждому значению соответствуют прежние ключи."""
    return {
        value: [key for key, current in data.items() if current == value]
        for value in data.values()
    }


def main() -> None:
    """Показывает пример инверсии словаря."""
    data = {
        "яблоко": 10,
        "груша": 20,
        "банан": 10,
        "апельсин": 30,
    }

    inverted = invert_dictionary(data)

    print("Исходный словарь:")
    print(data)

    print("Инвертированный словарь:")
    print(inverted)


if __name__ == "__main__":
    main()
