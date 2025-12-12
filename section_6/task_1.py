import random

#numbers = [3, 7, 2, 5, 9]
numbers = [random.randint(0, 5) for _ in range(5)]
user_num = int(input("введите число: "))

if user_num in numbers:
    print("поздравляю, вы угадали число!")
else:
    print("нет такого числа!")
