"""
Запросить фразу 
    - вывести на экран количество уникальных символов
    - вывести на экран количество уникальных слов
    -* вывести символ который встречался чаще всего

"""

unique_chars = []

code = input('Введите фразу: ').split(' ')
for row in code:
    for alf in row:
        unique_chars.append(alf)
print('Уникальных слов: ', len(set(code)))
print('Уникальных символов: ', len(set(unique_chars)))

