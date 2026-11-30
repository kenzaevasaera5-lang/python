numbers = int(input("Введите трехзначное число: "))
hundreds = abs(numbers) // 100
tens = abs(numbers) // 10 % 10
ones = abs(numbers) % 10

print(f"{numbers} > {hundreds + tens + ones}")