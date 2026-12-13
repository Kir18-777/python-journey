# Задание 2
def is_leap(y):
    if y % 4 == 0 and y % 100 != 0 or y % 400 == 0:
        return True
    else:
        return False

if __name__ == "__main__":
    year = int(input("Год: "))
    print(is_leap(year))