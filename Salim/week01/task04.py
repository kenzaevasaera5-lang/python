numbers = int(input("Введите трехзначное число: "))
hundreds = numbers // 100
tenths = numbers // 10 % 10
decimals = numbers % 10

print(f"{numbers} > {hundreds + tenths + decimals}")