# 1. Ввод чисел до нуля с подсчётом суммы
total_sum = 0
while True:
    num = float(input("Введите число (0 для выхода): "))
    if num == 0:
        break
    total_sum += num
print("Сумма введённых чисел:", total_sum)

# 2. Поиск первой цифры числа
number = abs(int(input("Введите целое число: ")))
while number >= 10:
    number //= 10
print("Первая цифра:", number)

# 3. Проверка пароля с ограничением попыток
correct_pass = "python123"
attempts = 3
while attempts > 0:
    pwd = input("Введите пароль: ")
    if pwd == correct_pass:
        print("Доступ разрешён!")
        break
    attempts -= 1
    print(f"Неверно. Осталось попыток: {attempts}")
else:
    print("Доступ заблокирован.")
