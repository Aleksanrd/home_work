"""
2. Создать структуру данных сотрудников фирмы с 
    тремя сотрудниками или более. каждый сотрудник должен иметь:
        ФИО, 
        должность, 
        год рождения, 
        список навыков, 
        список детей с их именем и годом рождения. 
    
    Запросить ФИО сотрудника и вывести по нему информацию.
    
    ** задать вопрос о желании добавить сотрудника,
        если ответ да - добавить сотрудника через несколько input
        (после добавления сотрудника вывести всю структуру консоль)

"""



employees = [
    {
        "fio": "Иванов Иван Иванович",
        "position": "Разработчик Python",
        "birth_year": 1990,
        "skills": ["Python", "Django", "PostgreSQL", "Git"],
        "children": [
            {"name": "Мария", "birth_year": 2015},
            {"name": "Алексей", "birth_year": 2018}
        ]
    },
    {
        "fio": "Петрова Анна Сергеевна",
        "position": "Менеджер проектов",
        "birth_year": 1985,
        "skills": ["Agile", "Scrum", "Jira", "Коммуникация"],
        "children": [
            {"name": "Дмитрий", "birth_year": 2010}
        ]
    },
    {
        "fio": "Сидоров Павел Олегович",
        "position": "Тестировщик QA",
        "birth_year": 1995,
        "skills": ["Selenium", "Postman", "Python", "SQL"],
        "children": []
    },
    {
        "fio": "Кузнецова Елена Викторовна",
        "position": "Дизайнер UX/UI",
        "birth_year": 1992,
        "skills": ["Figma", "Adobe XD", "HTML", "CSS"],
        "children": [
            {"name": "София", "birth_year": 2020},
            {"name": "Максим", "birth_year": 2022}
        ]
    }
]

name1 = input('ФИО сотрудника: ')

for item in employees:
    if item["fio"] == name1:
        print(item)

new_emp = {}
name2 = input('Желаете добавить сотрудника?(y - yes): ')
if name2 == 'y':
    child_dict = []
    new_emp_fio = input('ФИО: ')
    new_emp_position = input('должность: ')
    new_emp_years = int(input('год рождения: '))
    new_emp_skils = input('список навыков разделенных пробелом: ').split(' ')
    print('Введите список детей с их именем и годом рождения разделяя пробелом')
    print('если детей больше 1ого, в качестве разделителя используйте |')
    new_emp_childrens = input('список детей: ').split('|')

    for child in new_emp_childrens:
        if child:
            child_splited = child.split(' ')
            child_dict.append({"name": child_splited[0], "birth_year": int(child_splited[1])})
    new_emp =     {
        "fio": new_emp_fio,
        "position": new_emp_position,
        "birth_year": new_emp_years,
        "skills": new_emp_skils,
        "children": child_dict
    }
    print(new_emp)