# Задание 3
phonebook = {}

while True:
    command = input("Введите команду (add, find, exit): ")

    if command == "add":
        name = input("Имя: ")
        phonebook[name] = input("Телефон: ")
    elif command == "find":
        name = input("Имя: ")
        print(phonebook.get(name, "Не найдено"))
    elif command == "exit":
        break
    else:
        print("Неизвестная команда")