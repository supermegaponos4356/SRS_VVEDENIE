import math

# 1. Конвертер валют (например, сомы в доллары)
som = float(input("Введите сумму в сомах: "))
rate = 87.5
print(f"В долларах: {som / rate:.2f}$")

# 2. Перевод секунд в формат ч:м:с
total_sec = int(input("Введите количество секунд: "))
hours = total_sec // 3600
minutes = (total_sec % 3600) // 60
seconds = total_sec % 60
print(f"Время: {hours}:{minutes:02d}:{seconds:02d}")

# 3. Расчёт гипотенузы и площади круга
a = float(input("Катет a: "))
b = float(input("Катет b: "))
hypotenuse = math.hypot(a, b)
print(f"Гипотенуза: {hypotenuse:.2f}")

r = float(input("Радиус круга: "))
area = math.pi * math.pow(r, 2)
print(f"Площадь круга: {area:.2f}")
