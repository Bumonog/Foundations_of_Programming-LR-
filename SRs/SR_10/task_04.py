def filter_errors(source: str, destination: str) -> None:
    """Сохраняет строки, содержащие ERROR, в отдельный файл."""
    try:
        with open(source, encoding="utf-8") as file:
            errors = [line for line in file if "ERROR" in line]
        with open(destination, "w", encoding="utf-8") as file:
            file.writelines(errors)
        print(f"Сохранено строк: {len(errors)}")
    except (OSError, UnicodeError) as error:
        print(f"Ошибка работы с файлом: {error}")
 
 
if __name__ == "__main__":
    filter_errors("SRs/SR_10/data/app.log", "SRs/SR_10/results/errors.txt")
