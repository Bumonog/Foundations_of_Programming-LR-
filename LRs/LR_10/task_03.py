import csv
from collections import defaultdict
from decimal import Decimal, InvalidOperation
 
 
def analyze_sales(filename: str) -> None:
    """Вычисляет выручку и товар с максимальным количеством продаж."""
    revenue = Decimal("0")
    quantities = defaultdict(int)
    try:
        with open(filename, encoding="utf-8", newline="") as file:
            reader = csv.DictReader(file)
            if not {"Товар", "Цена", "Количество"}.issubset(reader.fieldnames or []):
                raise ValueError("Нужны столбцы Товар, Цена, Количество")
            for row in reader:
                try:
                    name = row["Товар"].strip()
                    price = Decimal(row["Цена"])
                    count = int(row["Количество"])
                    if not name or not price.is_finite() or price < 0 or count < 0:
                        raise ValueError
                except (ValueError, InvalidOperation, TypeError):
                    print(f"Некорректная запись: строка {reader.line_num}")
                    continue
                revenue += price * count
                quantities[name] += count
        print(f"Общая выручка: {revenue:.2f} руб.")
        if quantities:
            maximum = max(quantities.values())
            for name in sorted(quantities):
                if quantities[name] == maximum:
                    print(f"Самый продаваемый товар: {name} ({maximum} шт.)")
        else:
            print("Продажи не найдены.")
    except (OSError, UnicodeError, csv.Error, ValueError) as error:
        print(f"Ошибка: {error}")
 
 
if __name__ == "__main__":
    analyze_sales("LRs/LR_10/data/sales.csv")
