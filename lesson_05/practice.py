def double(x):
    return x * 2
print(double(3) + double(4)) # 14

def greet(name):
    print(f"Привет, {name}") # Привет, Kirill
result = greet("Kirill")
print(result) # None

a = 5
def change(x):
    x = 100
change(a)
print(a) # 5