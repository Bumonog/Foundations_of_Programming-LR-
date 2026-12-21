"""Функции для работы со строками."""


def sort_strings(strings):
    """Сортирует строки сначала по длине, затем по алфавиту."""
    return sorted(strings, key=lambda string: (len(string), string))