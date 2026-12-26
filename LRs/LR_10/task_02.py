try:
    with open("LRs/LR_10/data/numbers.txt", encoding="utf-8") as file:
        numbers = [float(line) for line in file if line.strip()]
    if numbers:
        print(f"Сумма: {sum(numbers):g}")
        print(f"Среднее: {sum(numbers) / len(numbers):g}")
        print(f"Максимум: {max(numbers):g}")
    else:
        print("Файл не содержит чисел.")
except ValueError:
    print("Ошибка: в файле есть некорректное число.")
except (OSError, UnicodeError) as error:
    print(f"Ошибка чтения файла: {error}")
