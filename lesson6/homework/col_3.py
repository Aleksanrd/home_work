"""
дан словарь
d = {'one':11, 'two':22, 'hello':'python', True:False}
запросить номер элемента и удалить его из словаря с помощью del.

"""

d = {'one': 11, 'two': 22, 'hello': 'python', True: False}

index = int(input('Введите номер элемента (0-3): '))
keys = list(d.keys())

del d[keys[index]]
print('Элемент удалён')
print(d)
