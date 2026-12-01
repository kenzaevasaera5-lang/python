# Факториал: 5 → 120

# 3! 1 * 2 * 3 = 6

factorial = int(input("введите число: "))

answer = 1

for i in range(1, factorial + 1):
    answer *= i

print(f"{factorial}! = {answer}")