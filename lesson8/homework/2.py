'''
Написать функцию которая принимает 2 стороны прямоугольника 
и возвращает либо площадь либо периметр в зависимости от дополнительного параметра.

'''

def geometry_calc(length: float, width: float, return_area: bool = True) -> float:
    if return_area:
        return length * width
    return 2 * (length + width)

print(geometry_calc(5, 10))       
print(geometry_calc(5, 10, True)) 
print(geometry_calc(5, 10, False))