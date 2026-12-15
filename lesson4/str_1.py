'''
Программа должна запросить любую фразу и вывести на экран :
     - количество символов в данной фразе.
     - количество слов  в данной фразе. 
            Словом может считаться любой набор символов разделенный от 
            других пробелом и количеством символов больше или равных 1.
     -* количество гласных в данной фразе. Нельзя использовать if и for.

'''

user_input = input('enter some text: ')
splitted_input = user_input.split(' ')
word_count = 0

for word in splitted_input:
    if len(word) >=1:
        word_count+=1
print(f'len: {len(user_input)}')

print(f'count of words: {word_count}')