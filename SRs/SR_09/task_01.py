"""Инвентарь товаров и их количества."""


def add_product(inventory: dict[str, int], name: str, quantity: int) -> None:
    """Добавляет новый товар в инвентарь."""
    if name in inventory:
        print("Такой товар уже есть. Используйте обновление количества.")
        return

    inventory[name] = quantity
    print("Товар добавлен.")


def remove_product(inventory: dict[str, int], name: str) -> None:
    """Удаляет товар из инвентаря."""
    if name in inventory:
        del inventory[name]
        print("Товар удалён.")
    else:
        print("Товар не найден.")


def update_quantity(inventory: dict[str, int], name: str, quantity: int) -> None:
    """Изменяет количество существующего товара."""
    if name in inventory:
        inventory[name] = quantity
        print("Количество обновлено.")
    else:
        print("Товар не найден.")


def show_inventory(inventory: dict[str, int]) -> None:
    """Выводит все товары и их количество."""
    if not inventory:
        print("Инвентарь пуст.")
        return

    for name, quantity in inventory.items():
        print(f"{name}: {quantity} шт.")


def main() -> None:
    """Запускает меню инвентаря."""
    inventory: dict[str, int] = {}

    while True:
        print("\nИНВЕНТАРЬ")
        print("1. Добавить товар")
        print("2. Удалить товар")
        print("3. Обновить количество")
        print("4. Показать инвентарь")
        print("0. Выход")

        choice = input("Выберите пункт: ").strip()

        if choice == "0":
            print("Программа завершена.")
            break

        if choice == "4":
            show_inventory(inventory)
            continue

        if choice not in ("1", "2", "3"):
            print("Такого пункта меню нет.")
            continue

        name = input("Введите название товара: ").strip()

        if not name:
            print("Название не должно быть пустым.")
            continue

        if choice == "2":
            remove_product(inventory, name)
            continue

        try:
            quantity = int(input("Введите количество: "))

            if quantity < 0:
                print("Количество не может быть отрицательным.")
                continue

            if choice == "1":
                add_product(inventory, name, quantity)
            else:
                update_quantity(inventory, name, quantity)

        except ValueError:
            print("Количество должно быть целым числом.")


if __name__ == "__main__":
    main()
