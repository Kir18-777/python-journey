# Задача 2
secret = 42
attempts = 1
while True:
    n = int(input("Ввелите число: "))
    if n > secret:
        print("Меньше")
        attempts += 1
    elif n < secret:
        print("Больше")
        attempts += 1
    else:
        print(f"Угадал за {attempts} попыток!")
        break