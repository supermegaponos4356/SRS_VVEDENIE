# 1. Проверка простого числа
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

# 2. Расчёт налога
def calc_tax(income, rate=0.10):
    return income * rate

# 3. Максимум трёх чисел
def max_of_three(a, b, c):
    res = a
    if b > res:
        res = b
    if c > res:
        res = c
    return res

print("Простое ли 17:", is_prime(17))
print("Налог с 50000:", calc_tax(50000))
print("Максимум:", max_of_three(12, 45, 30))
