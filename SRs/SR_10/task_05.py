import re
 
 
def log_statistics(source: str, destination: str) -> None:
    """Подсчитывает уровни журнала и сохраняет отчёт."""
    counts = {"ERROR": 0, "WARNING": 0, "INFO": 0}
    pattern = re.compile(r"\[(ERROR|WARNING|INFO)\]")
    try:
        with open(source, encoding="utf-8") as file:
            for line in file:
                # Уровень берём из метки в квадратных скобках.
                match = pattern.search(line)
                if match:
                    counts[match.group(1)] += 1
        report = "\n".join(f"{level}: {count}" for level, count in counts.items())
        with open(destination, "w", encoding="utf-8") as file:
            file.write(report + "\n")
        print(report)
    except (OSError, UnicodeError) as error:
        print(f"Ошибка работы с файлом: {error}")
 
 
if __name__ == "__main__":
    log_statistics("SRs/SR_10/data/app.log", "SRs/SR_10/results/report.txt")
