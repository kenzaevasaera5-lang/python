# Таблица умножения для n; потом вся таблица 9×9 вложенным циклом.

n = int(input("Введите число: "))

for i in range(1, 10):
    print(f"{n}x{i}={n*i:<2}", end="  ")

print()

for i in range(1, 10):
    for j in range(1, 10):
        print(f"{i}x{j}={i*j:<2}", end="\t")
    print()