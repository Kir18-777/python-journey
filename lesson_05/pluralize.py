# Задача 3
def pluralize(n):
    word = ""

    if n % 10 == 1 and n % 100 != 11:
        word = "попытку"
    elif n % 10 == 2 and n % 100 != 12 or n % 10 == 3 and n % 100 != 13 or n % 10 == 4 and n % 100 != 14:
        word = "попытки"
    else:
        word = "попыток"
    return f"Угадал за {n} {word}!"

if __name__ == "__main__":
    attempts = int(input("Кол-во попыток: "))
    print(pluralize(attempts))