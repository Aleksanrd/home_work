"""
Запросить трижды ввод наименования товаров и их цену через пробел. 
"пример: 
>>>яблоко 10"
>>>груша 15
>>>малина 20
    
    - создать из введенных данных словарь где ключ это наименование, а цена значение
    - запросить имя товара, найти его в словаре, и вывести его цену, увеличенную на 15%. 
    - вывести сумму всех товаров

"""
some_dict = []
increase_percent = 15

#print('Введите наименования товаров и их цену через пробел')
#name1 = input('Товар1: ').split(' ')
#some_dict.append((name1[0], name1[1]))
#name2 = input('Товар2: ').split(' ')
#some_dict.append((name2[0], name1[1]))
#name3 = input('Товар3: ').split(' ')
#some_dict.append((name3[0], name1[1]))

some_dict = dict([('яблоко', '100'), ('груша', '20'), ('малина', '12')])

search_item = input('Введите наименование товара для поиска: ')

cost = float(some_dict.get(search_item))
print(cost*(100+increase_percent)/100)
total = sum(int(v) for v in some_dict.values())
print(f'Total cost: {total}')