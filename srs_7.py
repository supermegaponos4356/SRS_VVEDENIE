# 1. Сумма чисел диапазона
start = int(input("Начало диапазона: "))
end = int(input("Конец диапазона: "))
total = 0
for i in range(start, end + 1):
    total += i
print("Сумма:", total)

# 2. Поиск делителей числа
n = int(input("Введите число: "))
divisors = [i for i in range(1, n + 1) if n % i == 0]
print("Делители:", divisors)

# 3. Таблица умножения
num = int(input("Число для таблицы умножения: "))
for i in range(1, 11):
    print(f"{num} x {i} = {num * i}")
