"""
Дан список пользователей след. формата: 
[{"name":"some_name", "login":"some_login", "password":"some_password" },
 ...
]

Отфильтровать используя функцию filter() список на предмет паролей 
которые менее 5 символов.

*Отфильтровать используя функцию filter() список на предмет валидных логинов. 
Валидный логин должен содержать только латинские буквы, цифры и черту подчеркивания. 
Каждому пользователю с плохим логином вывести текст 
"Уважаемый user_name, ваш логин user_login не является корректным."

"""

test_user = [
    {"name":"some_name1", "login":"some_login", "password":"some" },
    {"name":"some_name2", "login":"some_login", "password":"some_password" },
    {"name":"some_name3", "login":"some_login", "password":"some5" },
    ]


short_passwords = list(filter(lambda user: len(user["password"]) < 5, test_user))
print(short_passwords)

new_set = []
for row in test_user:
    if len(row["password"]) < 5:
        new_set.append(row)
    else:
        continue

print(new_set)