year = int(input("Введите год: "))
# 2024

if year % 400 == 0:
    print(f"{year} > да")

elif year % 100 != 0:
    if year % 4 == 0:
        print(f"{year} > да")
else:
    print(f"{year} > нет")