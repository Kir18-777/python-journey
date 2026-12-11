# Задача 1
nums = []
amount = 0

while True:
    command = input("Enter a number: ")

    if command == "stop":
        break
    else:
        value = float(command)
        nums.append(value)
        amount += value

if nums:
    maximum = nums[0]
    average = amount / len(nums)

    for num in nums:
        if num > maximum:
            maximum = num

    print(f"Количество: {len(nums)}, сумма: {amount}, среднее: {average}, макс: {maximum}, мин: {min(nums)}")
else:
    print("Нет данных")
