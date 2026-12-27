"""
Напишите функцию yes_or_no, которая принимает список из целых чисел,
а возвращает список из Yes или No для каждого элемента, 
Yes - если число уже встречалось и No, если нет
[1,2,3,1,4] => [no, no, no, yes, no]

если в списке не все целые числа вернуть False.

"""

def yes_or_no(values):
    # проверяем, что все элементы — целые числа (и не bool)
    for item in values:
        if not isinstance(item, int) or isinstance(item, bool):
            return False

    seen = set()
    result = []
    for item in values:
        if item in seen:
            result.append("yes")
        else:
            result.append("no")
            seen.add(item)

    return result


print(yes_or_no([1, 2, 3, 1, 4]))
