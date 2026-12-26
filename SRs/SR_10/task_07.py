def safe_read(filename: str) -> list[str]:
    """Возвращает строки файла или пустой список при ошибке чтения."""
    try:
        with open(filename, encoding="utf-8") as file:
            return file.readlines()
    except FileNotFoundError:
        print("Извините, файл не найден.")
    except PermissionError:
        print("Извините, нет прав на чтение файла.")
    except (OSError, UnicodeError) as error:
        print(f"Не удалось прочитать файл: {error}")
    return []
 
 
if __name__ == "__main__":
    filename = input("Имя файла: ").strip()
    for line in safe_read(filename):
        print(line, end="")
