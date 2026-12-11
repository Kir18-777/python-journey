# практика
for i in range(3):
    print(i) # 0\n1\n2

for i in range(2, 10, 4):
    print(i) # 2\n6

total = 0
for i in range(1, 5):
    total += i
print(total) # 10

for i in range(10):
    if i == 3:
        continue
    if i == 6:
        break
    print(i) # 0\n1\n2\n4\n5