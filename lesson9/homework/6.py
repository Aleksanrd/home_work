"""
Дан словарь наблюдения за температурой 
{"day1":18, "day2":22, "day3":7, "day4":11, "day5":14}. 
Отсортировать словарь по температуре в порядке возрастания и обратно.

"""
temp = {"day1": 18, "day2": 22, "day3": 7, "day4": 11, "day5": 14}

# по возрастанию
ascending = dict(sorted(temp.items(), key=lambda item: item[1]))
print("По возрастанию:", ascending)

# по убыванию
descending = dict(sorted(temp.items(), key=lambda item: item[1], reverse=True))
print("По убыванию:", descending)