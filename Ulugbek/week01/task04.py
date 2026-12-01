number = int(input("Введите трёхзначное число: "))
hundreds = number // 100
tens = number // 10 % 10
ones = number % 10
print(hundreds)
print(tens)
print(ones)
print(hundreds + tens + ones)
