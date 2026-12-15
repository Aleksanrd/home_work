'''
Программа должна запросить слово и вывести его на экран наоборот.



'''

user_input = input('enter some word: ')
converted = list(user_input)
converted.reverse()
print(''.join(converted))