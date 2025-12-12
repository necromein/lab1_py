import random

unknown = random.randint(1, 10)
attempt = 1

while attempt <= 3:
    guess = int(input(f"попытка {attempt}. введите число: "))

    if guess == unknown:
        print("угадали!")
        break
    elif guess < unknown:
        print("загаданное число больше")
    else:
        print("загаданное число меньше")

    attempt += 1

    if attempt > 3 and guess != unknown:
        print("не угадали, загаданное число:", unknown)
