a = int(input("первое число: "))
b = int(input("второе число: "))

buffer = a
a = b
b = buffer

print(a, b)