'''
Написать функцию, которая вычисляет  факториал переданного в нее числа без рекурсии.

'''

def factorial(n: int):
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result

print(factorial(5))  # 120
print(factorial(0))  # 1
print(factorial(1))  # 1