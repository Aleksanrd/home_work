'''
Запросить по очереди у пользователя 5 имен. Добавить все в список. 
Отсортировать. 
Вывести на экран.
Вывести True при наличии в списке имени 'Вася'
'''
service_list = []

name1 = input('enter some name1: ')
service_list.append(name1)
name2 = input('enter some name2: ')
service_list.append(name2)
name3 = input('enter some name3: ')
service_list.append(name3)
name4 = input('enter some name4: ')
service_list.append(name4)
name5 = input('enter some name5: ')
service_list.append(name5)

service_list.sort()
print(service_list)
if 'Вася' in service_list:
    print('Вася найден!')
else:
    print('Васю не нашли(')