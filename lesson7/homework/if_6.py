"""
Даны 4 переменные - a1, a2, a3, a4.
1 - вывести True если все они дробные числа
2 - вывести True если одна из них строка
3 - вывести True если  одна пара переменных является целочисленным типом. 
    Пары могут образовать только следующие переменные - a1-a3, a2-a4, a3-a4"
"""

a1 = 3.14
a2 = "hello"
a3 = 10
a4 = 2.5

# 1) все ли дробные числа
all_float = all(isinstance(x, float) for x in (a1, a2, a3, a4))
print(all_float)

# 2) есть ли хотя бы одна строка
has_str = any(isinstance(x, str) for x in (a1, a2, a3, a4))
print(has_str)

# 3) есть ли пара целочисленных переменных среди допустимых пар
int_pair = (
    (isinstance(a1, int) and isinstance(a3, int)) or
    (isinstance(a2, int) and isinstance(a4, int)) or
    (isinstance(a3, int) and isinstance(a4, int))
)
print(int_pair)