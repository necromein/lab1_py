rainfall = {
    "январь": 50,
    "февраль": 40,
    "март": 55,
    "апрель": 70,
    "май": 65,
    "июнь": 80,
    "июль": 90,
    "август": 85,
    "сентябрь": 60,
    "октябрь": 75,
    "ноябрь": 55,
    "декабрь": 45
}

sorted_months = sorted(rainfall.items(), key=lambda x: x[1])

for month, rain in sorted_months:
    print(month, "-", rain)
