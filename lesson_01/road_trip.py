# Задача 3
distance = float(input("Расстояние в км: "))
consumption = float(input("Расход топлива: "))
price = float(input("Цена топлива за литр: "))
cost = distance / 100 * consumption * price
print(f"Стоимость поездки: {cost:.2f} руб.")