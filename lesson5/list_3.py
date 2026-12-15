'''
Дан произвольный список из 5 элементов. 
     - Поменять местами 1ый и последний элемент
     - удалить и вывести на печать третий элемент
'''
service_list = [1, 2, 3, 4, 5]
first_elem = service_list[0]
service_list[0] = service_list[-1] 
service_list[-1] = first_elem
removed = service_list.pop(2)
print(service_list, f'{removed} was removed')