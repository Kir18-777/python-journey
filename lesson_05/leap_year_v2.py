# Задание 2
def is_leap(y):
    return (y % 4 == 0 and y % 100) != 0 or y % 400 == 0

if __name__ == "__main__":
    year = int(input("Год: "))
    print("Високосный" if is_leap(year) else "Обычный")