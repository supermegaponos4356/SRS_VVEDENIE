# 1. Проверка високосного года
year = int(input("Введите год: "))
if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print("Високосный год")
else:
    print("Обычный год")

# 2. Существование треугольника
a, b, c = map(float, input("Введите 3 стороны через пробел: ").split())
if a + b > c and a + c > b and b + c > a:
    print("Треугольник существует")
else:
    print("Треугольник не существует")

# 3. Расчёт итоговой оценки
score = int(input("Введите балл (0-100): "))
if score >= 85:
    print("Оценка: 5 (Отлично)")
elif score >= 70:
    print("Оценка: 4 (Хорошо)")
elif score >= 50:
    print("Оценка: 3 (Удовлетворительно)")
else:
    print("Оценка: 2 (Неудовлетворительно)")

# 4. Тариф доставки (пример по весу)
weight = float(input("Вес посылки (кг): "))
if weight <= 1:
    cost = 200
elif weight <= 5:
    cost = 400
else:
    cost = 400 + (weight - 5) * 50
print(f"Стоимость доставки: {cost} сом")
