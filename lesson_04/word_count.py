# Задача 2
str = input("Введите строку: ")
words = str.lower().split()
word_count = {}

for word in words:
    word_count[word] = word_count.get(word, 0) + 1

for word in word_count:
    print(f"{word}: {word_count.get(word)}, ", end="")