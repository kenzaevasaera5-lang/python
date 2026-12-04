# Количество цифр в числе через while и //10: 90210 → 5

initial_value = int(input("Введите число: "))

n = abs(initial_value)


counter = 0
while n != 0:
    n = n // 10
    counter += 1

if initial_value == 0:
    print("1 цифра")
else:
    print(f"Количество цифр в {initial_value} = {counter}")