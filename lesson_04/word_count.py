# Задача 2
text = input("Введите строку: ")
words = text.lower().split()
word_count = {}

for word in words:
    word_count[word] = word_count.get(word, 0) + 1

for word in word_count:
    print(f"{word}: {word_count[word]}, ", end="")