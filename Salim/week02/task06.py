# Перевернуть число без строк: 1234 → 4321

input_number = int(input("Введите число: "))
n = abs(input_number)

new_number = 0
while n != 0:
    digit = n % 10
    new_number = new_number * 10 + digit
    n = n // 10

print(f"число {input_number} наоборот будет: {new_number} \nУчтите что если ваша задача имела нули под конец, например 2100, то нули обрубится из-за формулы, \nпо этому ответ не будет 0012, а 12, или типо того")