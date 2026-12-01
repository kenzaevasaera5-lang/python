# Простое ли число: 17 → да, 21 → нет. Потом все простые до 100.

initial_number = int(input("Введите число: "))
counter = 0
n = abs(initial_number)
for i in range(1, n + 1):
    number = n / i
    print(f"{n} / {i} = {number}")
    if number % 1 == 0:
        counter += 1
        print(f"counter: {counter}")

if initial_number < 1:
    print(f"Число {initial_number} меньше 1, оно не может быть простым")
elif counter == 2:
        print(f"{initial_number} является простым")
else:
    print(f"{initial_number} не является простым")

for j in range(1, 100):
    for i in range(1, j + 1):
        number = j / i
        print(f"{j} / {i} = {number}")
        if number % 1 == 0:
            counter += 1
            print(f"counter: {counter}")
    print(i)
    #Доделай братан, нужно просто сделать так чтобы каждое простое число из 100 показывалось
    