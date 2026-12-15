'''
Дан список
['samsung', 'lg', 'xerox', 'bosch']
Удалить элемент с именем 'xerox'
Добавить элемент на 2 место 'indesit'

'''

test_list = ['samsung', 'lg', 'xerox', 'bosch']
index_of = test_list.index('xerox')
test_list.pop(index_of)
test_list.insert(1, 'indesit')
print(test_list)