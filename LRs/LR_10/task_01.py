try:
    with open("LRs/LR_10/data/app.log", encoding="utf-8") as file:
        for line in file:
            if "ERROR" in line:
                print(line.rstrip())
except (OSError, UnicodeError) as error:
    print(f"Ошибка чтения файла: {error}")
