import csv
from collections import defaultdict
 
 
def average_grades(filename: str) -> None:
    """Читает оценки из CSV и выводит средний балл каждого студента."""
    grades = defaultdict(list)
    try:
        with open(filename, encoding="utf-8-sig", newline="") as file:
            reader = csv.DictReader(file)
            if not {"ФИО", "Предмет", "Оценка"}.issubset(reader.fieldnames or []):
                raise ValueError("Нужны столбцы ФИО, Предмет и Оценка")
            for row in reader:
                try:
                    name, subject = row["ФИО"].strip(), row["Предмет"].strip()
                    grade = int(row["Оценка"])
                    if not name or not subject or not 2 <= grade <= 5:
                        raise ValueError
                except (ValueError, TypeError, AttributeError):
                    print(f"Некорректная запись: строка {reader.line_num}")
                    continue
                grades[name].append(grade)
        if not grades:
            print("Корректные оценки не найдены.")
        for name, marks in sorted(grades.items()):
            print(f"{name}: {sum(marks) / len(marks):.2f}")
    except (OSError, UnicodeError, csv.Error, ValueError) as error:
        print(f"Ошибка: {error}")
 
 
if __name__ == "__main__":
    average_grades("SRs/SR_10/data/grades.csv")
