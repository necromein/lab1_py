filename = "2-мз-4.txt"

with open(filename, "w", encoding="utf-8") as file:
    while True:
        surname = input("фамилия: ")
        email = input("почтовый адрес: ")
        file.write(f"{surname} - {email}\n")

        cont = input("ввести еще данные? (да/нет): ").lower()
        if cont != "да":
            break

print("\nсписок студентов из файла:")
with open(filename, "r", encoding="utf-8") as file:
    for line in file:
        print(line.strip())
