#[x] Чётное или нечётное: 7 → нечётное

number = int(input("Введите число: "))

if number % 2 == 0:
    print(f"{number} > четная")
else:
    print(f"{number} > нечетная")