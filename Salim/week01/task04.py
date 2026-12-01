# [x] Сумма цифр трёхзначного числа без строк, только // и %: 472 → 13
numbers = int(input("Введите трехзначное число: "))
if 100 <= abs(numbers) <= 999:
    hundreds = abs(numbers) // 100
    tens = abs(numbers) // 10 % 10
    ones = abs(numbers) % 10

    print(f"{numbers} > {hundreds + tens + ones}")
else:
    print("вы ввели не трехзначное число")