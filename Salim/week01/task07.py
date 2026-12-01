#[x] Високосный год (делится на 4, но не на 100, или делится на 400): 1900 → нет, 2000 → да

year = int(input("Введите год: "))
# 2024

if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:
    print(f"{year} > да")
else:
    print(f"{year} > нет")

# if year % 400 == 0:
#     print(f"{year} > да")

# elif year % 100 != 0:
#     if year % 4 == 0:
#         print(f"{year} > да")
#     else:
#         print(f"{year} > нет")
# else:
#     print(f"{year} > нет")

