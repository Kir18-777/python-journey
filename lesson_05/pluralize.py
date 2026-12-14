# Задача 3
def pluralize(n, one, few, many):
    if n % 10 == 1 and n % 100 != 11:
        return one
    elif n % 10 in (2, 3, 4) and n % 100 not in (12, 13, 14):
        return few
    return many

if __name__ == "__main__":
    attempts = int(input("Кол-во попыток: "))
    print(pluralize(attempts, "попытку", "попытки", "попыток"))