# 1. Безопасное деление
def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Ошибка: деление на ноль!"
    except TypeError:
        return "Ошибка: нужны числа!"

print(safe_divide(10, 0))

# 2. Валидация ввода целого числа
def get_int():
    while True:
        try:
            return int(input("Введите целое число: "))
        except ValueError:
            print("Это не целое число, попробуйте снова.")

# 3. Безопасное чтение файла
def safe_read_file(filename):
    try:
        with open(filename, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        return f"Файл '{filename}' не найден."
    except PermissionError:
        return "Нет прав на чтение файла."

print(safe_read_file("test.txt"))
