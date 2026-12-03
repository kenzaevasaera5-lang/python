# Первые n чисел Фибоначчи: 7 → 0 1 1 2 3 5 8

# n = int(input("Введите число: "))
# n = abs(n)
# a = 0
# b = 1
# c = a + b
# all_numbers = []
# if n <= 0:
#     pass
# elif n == 1:
#     all_numbers.append(a)
# elif n == 2:
#     all_numbers.append(a)
#     all_numbers.append(b)
# else:
#     all_numbers.append(a)
#     all_numbers.append(b)
# while n > 2:
#     n -= 1
#     a = b
#     b = c
#     c = a + b
#     all_numbers.append(b)
# print(*all_numbers)

n = abs(int(input("Введите число: ")))

all_numbers = []
a, b = 0, 1

for _ in range(n):
    all_numbers.append(a)
    a, b = b, a + b

print(*all_numbers)