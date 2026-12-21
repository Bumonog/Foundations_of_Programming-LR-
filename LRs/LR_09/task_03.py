def fibonacci():
    """Бесконечный генератор чисел Фибоначчи."""
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b

# Вывод первых 10 чисел Фибоначчи
for i, num in enumerate(fibonacci()):
    if i >= 10:
        break
    print(num)
