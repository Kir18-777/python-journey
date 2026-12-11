# Задача 1
nums = []
amount = 0

while True:
    command = input("Enter a number: ")

    if command == "stop":
        break
    else:
        nums.append(float(command))
        amount += float(command)

if nums:
    maximum = nums[0]
    average = sum(nums) / len(nums)

    for num in nums:
        if num > maximum:
            maximum = num

    print(f"Колличество: {len(nums)}, сумма: {amount:.0f}, среднее: {average}, макс: {maximum:.0f}, мин: {min(nums):.0f}")
else:
    print("Нет данных")
