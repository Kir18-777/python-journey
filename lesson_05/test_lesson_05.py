from calculator_v2 import calculate
from leap_year_v2 import is_leap
from pluralize import pluralize

assert calculate(2, "+", 3) == 5
assert calculate(10, "-", 4) == 6
assert calculate(3, "*", 2.5) == 7.5
assert calculate(7, "/", 2) == 3.5
assert calculate(10, "?", 2) is None
assert calculate(5, "-", 5) == 0
assert calculate(0, "*", 100) == 0

assert is_leap(2024) is True
assert is_leap(2000) is True
assert is_leap(1900) is False
assert is_leap(2023) is False

assert pluralize(1, "попытка", "попытки", "попыток") == "попытка"
assert pluralize(2, "попытка", "попытки", "попыток") == "попытки"
assert pluralize(5, "попытка", "попытки", "попыток") == "попыток"
assert pluralize(11, "попытка", "попытки", "попыток") == "попыток"
assert pluralize(21, "попытка", "попытки", "попыток") == "попытка"
assert pluralize(112, "попытка", "попытки", "попыток") == "попыток"

print("Все тесты прошли успешно")