sum = 0

while True:
    n = int(input("введите число (для завершения введите -1): "))
    if n == -1:
        break
    sum += n

print("сумма =", sum)
