"""
Написать функцию  которая принимает фамилию имя и отчество одной стройкой, 
а возвращает в виде краткого формата. 
Функция должна содержать необязательный параметр в виде логического значения 
и в зависимости от него возвращала ФИО в двух следующих форматах:
 -  Николаев И.С. 
 -  И.С.Николаев


"""

def name_convertor(name, is_reversed:bool = False):
    name_list = name.split()

    last_name = name_list[0]
    first_name = name_list[1]
    second_name = name_list[2]
    if is_reversed:
        return f'{first_name[0]}. {second_name[0]}. {last_name}'
    else:
        return f'{last_name} {first_name[0]}. {second_name[0]}.'

str = name_convertor('Колесникович Александр Николаевич', True)
print(str)