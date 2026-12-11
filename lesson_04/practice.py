nums = [1, 2, 3]
nums.append(4)
print(nums[-1], len(nums)) #4, 4
print(nums[1:]) # [2, 3, 4]

d = {"a": 1}
d["b"] = 2
d["a"] = 10
print(d) # {"a": 10, "b": 2}
print(d.get("c", 0)) # 0

total = 0
for x in [5, 10, 15]:
    total += x
print(total) # 30