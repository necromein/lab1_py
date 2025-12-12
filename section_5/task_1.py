def task_3_1():
    sum = 0
    n = 0
    while n != -1:
        n = int(input("введите число (для завершения введите -1): "))
        if n != -1:
            sum += n
    return sum

total = task_3_1()
print("сумма =", total)
