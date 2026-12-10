# Задача 2
num_1 = float(input("Первое число: "))
sign = input("Знак операции: ")
num_2 = float(input("Второе число: "))

if sign == "+":
    print(f"Ответ: {num_1 + num_2:.2f}")
elif sign == "-":
    print(f"Ответ: {num_1 - num_2:.2f}")
elif sign == "*":
    print(f"Ответ: {num_1 * num_2:.2f}")
elif sign == "/":
    if num_2 != 0:
        print(f"Ответ: {num_1 / num_2:.2f}")
    else:
        print("Ошибка: деление на ноль")
else:
    print("Неизвестная операция")