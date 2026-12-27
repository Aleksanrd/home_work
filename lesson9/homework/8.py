'''
Дан список содержащий в себе различные типы данных, отфильтровать таким
образом, чтобы 
 - остались только строки.
 - остался только логический тип.
 
'''
test = ["str", 1, {'we', 1}, True]

new_set_str = []
new_set_bool = []

for row in test:
    if isinstance(row, str):
        new_set_str.append(row)
    if isinstance(row, bool):
        new_set_bool.append(row)

print('new_set_str: ', new_set_str)
print('new_set_bool: ', new_set_bool)

