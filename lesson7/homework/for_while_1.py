"""
Запросить у учителя оценки ученика по одной до тех пор пока он не введет 0. 
Выдать средний бал ученика.

"""

grades = []
while True:
    grade = int(input('Введите оценку (0 — завершить): '))
    if grade == 0:
        break
    grades.append(grade)

if grades:
    average = sum(grades) / len(grades)
    print(f'Средний балл: {average:.2f}')
else:
    print('Оценки не введены')