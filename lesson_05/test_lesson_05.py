from calculator_v2 import calculate
from leap_year_v2 import is_leap
from pluralize import pluralize

assert calculate(2, "+", 3) == 5
assert calculate(10, "-", 4) == 6
assert calculate(3, "*", 2.5) == 7.5
assert calculate(7, "/", 2) == 3.5
assert calculate(10, "?", 2) is None

assert is_leap(2024) is True
assert is_leap(2000) is True
assert is_leap(1900) is False
assert is_leap(2023) is False

assert pluralize(1) == "Угадал за 1 попытку!"
assert pluralize(2) == "Угадал за 2 попытки!"
assert pluralize(5) == "Угадал за 5 попыток!"
assert pluralize(11) == "Угадал за 11 попыток!"
assert pluralize(21) == "Угадал за 21 попытку!"
assert pluralize(112) == "Угадал за 112 попыток!"

print("Все тесты прошли успешно")