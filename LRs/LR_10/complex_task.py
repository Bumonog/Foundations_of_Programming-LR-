import re
from collections import Counter
from ipaddress import IPv4Address
from datetime import datetime
 
PATTERN = re.compile(
    r"(?P<date>\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) "
    r"\[(?P<level>[A-Z]+)\] (?P<ip>\d{1,3}(?:\.\d{1,3}){3}) - "
    r"(?P<message>.+)"
)
 
 
def analyze_log(source: str, destination: str) -> None:
    """Анализирует корректные записи и сохраняет текстовый отчёт."""
    levels = Counter()
    error_ips = Counter()
    addresses = set()
    invalid = 0
    try:
        with open(source, encoding="utf-8") as file:
            for line in file:
                match = PATTERN.fullmatch(line.strip())
                if match is None:
                    invalid += 1
                    continue
                data = match.groupdict()
                try:
                    datetime.strptime(data["date"], "%Y-%m-%d %H:%M:%S")
                    IPv4Address(data["ip"])
                except ValueError:
                    invalid += 1
                    continue
                levels[data["level"]] += 1
                addresses.add(data["ip"])
                if data["level"] == "ERROR":
                    error_ips[data["ip"]] += 1
        lines = [f"Всего корректных записей: {sum(levels.values())}",
                 f"Некорректных строк: {invalid}", "Уровни:"]
        lines.extend(f"{key}: {value}" for key, value in sorted(levels.items()))
        lines.append(f"Уникальные IP ({len(addresses)}): " + ", ".join(sorted(addresses)))
        if error_ips:
            highest = max(error_ips.values())
            for ip in sorted(error_ips):
                if error_ips[ip] == highest:
                    lines.append(f"Проблемный IP: {ip} ({highest} ошибок)")
        else:
            lines.append("Ошибок ERROR нет.")
        report = "\n".join(lines) + "\n"
        with open(destination, "w", encoding="utf-8") as file:
            file.write(report)
        print(report, end="")
    except (OSError, UnicodeError) as error:
        print(f"Ошибка работы с файлом: {error}")
 
 
if __name__ == "__main__":
    analyze_log("LRs/LR_10/data/app.log", "LRs/LR_10/devops_report.txt")
