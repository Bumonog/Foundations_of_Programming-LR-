"""Анализ IP-адресов и успешных запросов из файла логов."""


def analyze_logs(filename: str) -> tuple[set[str], dict[str, int]]:
    """Возвращает уникальные IP и число запросов со статусом 200."""
    unique_ips: set[str] = set()
    successful_requests: dict[str, int] = {}

    with open(filename, encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):
            parts = line.split()

            if len(parts) != 2:
                print(f"Строка {line_number} пропущена: неверный формат.")
                continue

            # Допускаются записи как с квадратными скобками, так и без них.
            ip = parts[0].removeprefix("[").removesuffix("]")
            status = parts[1].removeprefix("[").removesuffix("]")

            if not ip or not status:
                print(f"Строка {line_number} пропущена: пустое поле.")
                continue

            unique_ips.add(ip)
            successful_requests.setdefault(ip, 0)

            if status == "200":
                successful_requests[ip] += 1

    return unique_ips, successful_requests


def main() -> None:
    """Запрашивает путь к файлу и выводит результаты анализа."""
    filename = input("Введите путь к файлу логов: ").strip().strip('"')

    try:
        unique_ips, successful_requests = analyze_logs(filename)

        if not unique_ips:
            print("Подходящие записи в файле не найдены.")
            return

        print("\nУникальные IP-адреса:")
        for ip in sorted(unique_ips):
            print(ip)

        print("\nКоличество запросов со статусом 200:")
        for ip in sorted(successful_requests):
            print(f"{ip}: {successful_requests[ip]}")

    except FileNotFoundError:
        print("Файл не найден.")

    except UnicodeDecodeError:
        print("Не удалось прочитать файл. Используйте кодировку UTF-8.")

    except OSError as error:
        print(f"Ошибка при работе с файлом: {error}")


if __name__ == "__main__":
    main()
