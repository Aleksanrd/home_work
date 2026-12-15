'''
Программа должна запросить несколько цифр через пробел 
    - выдать их общую сумму
    - выдать максимальную цифру
    - выдать среднее арифметическое

'''


user_input = input('enter some number spliter by space: ')
converted_input = user_input.split(' ')
converted_input = list(map(int, converted_input))

print(f'summ: {sum(converted_input)}')
print(f'max: {max(converted_input)}')
print(f'avg: {sum(converted_input)/len(converted_input)}')