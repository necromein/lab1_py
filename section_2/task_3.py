scale = input("шкала (c или f): ")
temp = float(input("температура: "))

if scale == "c":
    f = temp * 9/5 + 32
    print("по фаренгейту:", f)
elif scale == "f":
    c = (temp - 32) * 5/9
    print("по цельсию:", c)
else:
    print("неизвестная шкала")