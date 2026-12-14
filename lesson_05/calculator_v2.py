# Задача 1
def calculate(a, sign, b):
    if sign == "+":
        return a + b
    elif sign == "-":
        return a - b
    elif sign == "*":
        return a * b
    elif sign == "/":
        return a / b
    else:
        return None

if __name__ == "__main__":
    num_1 = float(input("Первое число: "))
    sign = input("Знак операции: ")
    num_2 = float(input("Второе число: "))

    if sign == "/" and num_2 == 0:
        print("Ошибка: деление на ноль")
    else:
        res = calculate(num_1, sign, num_2)

        if res is not None:
            print(f"Результат: {res:.2f}")
        else:
            print("Неизвестная операция")