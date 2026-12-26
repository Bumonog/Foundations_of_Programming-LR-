"""Поиск общих слов в двух текстах."""

import re


def get_words(text: str) -> set[str]:
    """Возвращает множество слов из текста в нижнем регистре."""
    return set(re.findall(r"[^\W_]+", text.lower()))


def main() -> None:
    """Запрашивает тексты и выводит их общие слова."""
    first_text = input("Введите первый текст: ")
    second_text = input("Введите второй текст: ")

    # находим все уникальные слова и числа, состоящие из букв
    # и цифр, игнорируя знаки препинания, пробелы и подчёркивания.
    first_words = get_words(first_text)
    second_words = get_words(second_text)

    # находим пересечение(общие слова)
    common = first_words & second_words

    if common:
        print("Общие слова:")
        for word in sorted(common):
            print(word)
    else:
        print("Общих слов нет.")


if __name__ == "__main__":
    main()
