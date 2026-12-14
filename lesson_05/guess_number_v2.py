# Задача 3
from pluralize import pluralize

secret = 42
attempts = 0

if __name__ == "__main__":
    while True:
        attempts += 1
        n = int(input("Введите число: "))

        if n > secret:
            print("Меньше")
        elif n < secret:
            print("Больше")
        else:
            word = pluralize(attempts, "попытку", "попытки", "попыток")
            print(f"Угадал за {attempts} {word}!")
            break