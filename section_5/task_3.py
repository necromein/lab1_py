def area_rectangle(length, width):
    return length * width

def area_circle(radius):
    return 3.14159 * radius * radius

def area_triangle(base, height):
    return base * height / 2

shape = input("какую фигуру вычислить (1 - прямоугольник, 2 - круг, 3 - треугольник)? ")

if shape == "1":
    l = float(input("введите длину: "))
    w = float(input("введите ширину: "))
    print("площадь =", area_rectangle(l, w))
elif shape == "2":
    r = float(input("введите радиус: "))
    print("площадь =", area_circle(r))
elif shape == "3":
    b = float(input("введите основание: "))
    h = float(input("введите высоту: "))
    print("площадь =", area_triangle(b, h))
else:
    print("неизвестная фигура")
