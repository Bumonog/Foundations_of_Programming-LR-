def read_notes() -> None:
    """Выводит сохранённые записи."""
    try:
        with open("SRs/SR_10/results/notes.txt", encoding="utf-8") as file:
            print("Записи:")
            print(file.read(), end="")
    except FileNotFoundError:
        print("Файл записей ещё не создан.")
    except (OSError, UnicodeError) as error:
        print(f"Ошибка чтения: {error}")
 
 
def main() -> None:
    """Добавляет введённые строки до пустой строки и читает файл."""
    try:
        with open("SRs/SR_10/results/notes.txt", "a", encoding="utf-8") as file:
            while True:
                text = input("Запись (пустая строка — конец): ")
                if not text:
                    break
                file.write(text + "\n")
        read_notes()
    except OSError as error:
        print(f"Ошибка записи: {error}")
 
 
if __name__ == "__main__":
    main()
