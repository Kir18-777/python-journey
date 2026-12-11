# Задача 2
secret = 42
attempts = 0

while True:
    attempts += 1
    n = int(input("Введите число: "))

    if n > secret:
        print("Меньше")
    elif n < secret:
        print("Больше")
    else:
        print(f"Угадал! Попыток: {attempts}")
        break