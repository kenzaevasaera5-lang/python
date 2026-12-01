# Сумма 1..n циклом. Проверить формулой n*(n+1)//2

n = int(input("Введите число: "))

n_sum = 0

for i in range(1, n+1):
    n_sum += i

print("answer", n_sum)
print(f"correct answer (for checking): {n*(n+1)//2}")

