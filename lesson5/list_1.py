'''
Дан произвольный список. Вывести на экран в обратном порядке. 
Задачу решить 2мя способами. 
'''

test = list(['1', '2', '3', '4', '5', '6'])
test_copy = test.copy()
test_copy.reverse()
print(test_copy)


print(list(reversed(test)))
