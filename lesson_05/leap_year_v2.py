# Задание 2
year = int(input("Год: "))

def is_leap(y):
    if y % 4 == 0 and y % 100 != 0 or y % 400 == 0:
        return True
    else:
        return False

print(is_leap(year))