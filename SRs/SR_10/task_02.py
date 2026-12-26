import random

def main() -> None:
    """Записывает случайные числа, читает их и сохраняет статистику."""
    try:
        with open("SRs/SR_10/data/numbers.txt", "w", encoding="utf-8") as file:
            for _ in range(10):
                file.write(f"{random.randint(1, 100)}\n")
        with open("SRs/SR_10/data/numbers.txt", encoding="utf-8") as file:
            numbers = [int(line) for line in file if line.strip()]
        if not numbers:
            print("В файле нет чисел.")
            return
        result = (f"Сумма: {sum(numbers)}\n"
                  f"Среднее: {sum(numbers) / len(numbers):.2f}\n")
        with open("SRs/SR_10/results/result.txt", "w", encoding="utf-8") as file:
            file.write(result)
        print("Числа:", *numbers)
        print(result, end="")
    except (OSError, UnicodeError, ValueError) as error:
        print(f"Ошибка: {error}")
 
 
if __name__ == "__main__":
    main()
