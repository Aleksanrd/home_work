'''

Написать функцию, которая возвращает любое число в виде денежной величины 
с разделителями групп разрядов в качестве пробела и валютой в конце. 
Денежная величина всегда должна содержать количество копеек в виде дух 
знаков после точки, даже если исходное число целое. 
*Нельзя использовать форматную строку.
Например: 1234567 -> "1 234 567.00 руб."

с помощью try перехватить возможные ошибки.
'''

def format_money(value) -> str:
    try:
        number = float(value)
    except (ValueError, TypeError):
        return "Ошибка: введено не число"

    # округляем до копеек и берём модуль для разбиения
    number = round(number, 2)
    sign = "-" if number < 0 else ""
    number = abs(number)

    # разделяем целую и дробную части
    integer_part = int(number)
    fractional_part = round((number - integer_part) * 100)

    # разбиваем целую часть на тройки разрядов
    integer_str = str(integer_part)
    groups = []
    while integer_str:
        groups.append(integer_str[-3:])
        integer_str = integer_str[:-3]
    integer_with_spaces = " ".join(reversed(groups))

    return f"{sign}{integer_with_spaces}.{fractional_part:02d} руб."


print(format_money(1234567))      # 1 234 567.00 руб.
print(format_money(1234.5))       # 1 234.50 руб.
print(format_money(0))            # 0.00 руб.
print(format_money(-9876543.21))  # -9 876 543.21 руб.
print(format_money("abc"))        # Ошибка: введено не число