year = int(input("Введите год: "))
if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):
    print("Год високосный")
else:
    print("Год не високосный")

score = int(input("Введите балл от 0 до 100: "))
if not 0 <= score <= 100:
    print("Неверный балл")
elif score >= 80:
    print("A")
elif score >= 40:
    print("B")
else:
    print("C")
