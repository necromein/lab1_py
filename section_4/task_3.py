height = int(input("высота: "))
symbol = input("символ: ")

if height in (1, 2):
    print("тут пока только пенек")

for i in range(0, height-1):
    left_spaces = ' ' * (height-i-2)
    left_tree = symbol * i

    right_tree = symbol * i

    trunk = '||'

    line = left_spaces + left_tree + trunk + right_tree
    print(line)

print(' ' * (height - 2) + '||')