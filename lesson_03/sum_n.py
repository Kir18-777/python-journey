# Задача 1
n = int(input("Введите число: "))
total = 0
for i in range(1, n + 1):
    total += i

print(f"Ответ: {total}. Проверка по формуле n * (n + 1) // 2 = {n * (n + 1) // 2}")